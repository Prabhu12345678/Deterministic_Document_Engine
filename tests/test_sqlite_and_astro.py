"""Tests for read-only SQLite (WAL mode) schema introspector and @astrojs/compiler importer."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import networkx as nx

from doc_engine.astro_importer import enrich_graph_with_astro_compiler
from doc_engine.cli import run_pipeline
from doc_engine.sqlite_introspector import enrich_graph_with_sqlite_schemas, introspect_sqlite_database


def test_sqlite_readonly_wal_introspection(tmp_path: Path) -> None:
    db_path = tmp_path / "data" / "app.db"
    db_path.parent.mkdir(parents=True)
    conn = sqlite3.connect(str(db_path))
    conn.execute("PRAGMA journal_mode = WAL")
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, email TEXT NOT NULL)")
    conn.execute(
        "CREATE TABLE orders ("
        "id INTEGER PRIMARY KEY, "
        "customer_id INTEGER NOT NULL, "
        "status TEXT, "
        "FOREIGN KEY (customer_id) REFERENCES customers(id))"
    )
    conn.execute("CREATE VIEW active_orders AS SELECT id FROM orders WHERE status = 'ACTIVE'")
    conn.execute("CREATE INDEX idx_orders_status ON orders(status)")
    # Insert row to confirm introspector never exposes row data
    conn.execute("INSERT INTO customers VALUES (1, 'private@example.com')")
    conn.commit()
    conn.close()

    info = introspect_sqlite_database(db_path, "data/app.db")
    assert info is not None
    assert info["journal_mode"] == "wal"
    ent_map = {e.name: e for e in info["entities"]}
    assert "customers" in ent_map and "orders" in ent_map and "active_orders" in ent_map and "idx_orders_status" in ent_map
    assert len(ent_map["orders"].foreign_keys) == 1
    assert ent_map["orders"].foreign_keys[0]["ref_table"] == "customers"
    assert "private@example.com" not in str(info)

    g = nx.DiGraph()
    stats = enrich_graph_with_sqlite_schemas(g, tmp_path)
    assert stats["databases"] == 1
    assert stats["tables"] == 2
    assert stats["views"] == 1
    assert stats["indexes"] == 1
    assert stats["foreign_keys"] == 1
    assert any(d.get("edge_type") == "FOREIGN_KEY_TO" and d.get("source") == "sqlite3" for _, _, d in g.edges(data=True))


def test_astro_compiler_json_enrichment(tmp_path: Path) -> None:
    (tmp_path / "astro_export.json").write_text(
        json.dumps(
            {
                "analyzer": "astro_compiler",
                "files": [
                    {
                        "relative_path": "src/pages/tours.astro",
                        "is_ssr": True,
                        "imports": ["../components/Hero.astro"],
                        "components": ["Hero", "TourGrid"],
                        "directives": ["TourGrid[client:load]"],
                        "script_count": 1,
                        "style_count": 1,
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    g = nx.DiGraph()
    stats = enrich_graph_with_astro_compiler(g, tmp_path)
    assert stats["files"] == 1
    assert stats["ssr_pages"] == 1
    assert stats["component_edges"] == 2
    assert stats["directives"] == 1
    assert g.nodes["file:src/pages/tours.astro"]["astro_ssr"] is True
    assert g.has_edge("file:src/pages/tours.astro", "astro:component:TourGrid")


def test_sqlite_and_astro_pipeline_integration(tmp_path: Path) -> None:
    repo = tmp_path / "astro_sqlite_repo"
    (repo / "data").mkdir(parents=True)
    conn = sqlite3.connect(str(repo / "data" / "site.db"))
    conn.execute("PRAGMA journal_mode = WAL")
    conn.execute("CREATE TABLE tours (id INTEGER PRIMARY KEY, title TEXT)")
    conn.commit()
    conn.close()
    (repo / "astro_export.json").write_text(
        json.dumps(
            {
                "analyzer": "astro_compiler",
                "files": [{"relative_path": "src/pages/index.astro", "is_ssr": True, "components": ["Hero"], "directives": []}],
            }
        ),
        encoding="utf-8",
    )
    out = tmp_path / "out"
    res = run_pipeline(repo, out, force_full=True)
    assert res["sqlite_stats"]["databases"] == 1
    assert res["sqlite_stats"]["tables"] == 1
    assert res["astro_stats"]["files"] == 1
    assert res["astro_stats"]["ssr_pages"] == 1
