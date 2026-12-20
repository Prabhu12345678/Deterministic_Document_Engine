"""Zero-dependency read-only SQLite (.db / .sqlite / .sqlite3) schema introspector.

Opens database files strictly in read-only mode (with `immutable=1` fallback for
read-only Docker mounts using WAL mode), inspecting schema metadata ONLY
(`sqlite_master`, `PRAGMA table_info`, `PRAGMA foreign_key_list`, `PRAGMA journal_mode`).
Never reads table row data, ensuring zero PII/secret exposure.
"""

from __future__ import annotations

from pathlib import Path
import sqlite3
from typing import Any
from urllib.parse import quote

import networkx as nx

from doc_engine.models import DatabaseEntityInfo, ParameterInfo

_SQLITE_SUFFIXES = {".db", ".sqlite", ".sqlite3"}
_IGNORE_DIRS = {".git", "node_modules", ".venv", "venv", "dist", "build", "__pycache__", "fixtures", "testdata"}


def discover_sqlite_databases(repo_path: str | Path) -> list[Path]:
    root = Path(repo_path)
    if not root.is_dir():
        return []
    found: list[Path] = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        if p.suffix.lower() not in _SQLITE_SUFFIXES:
            continue
        if any(part.lower() in _IGNORE_DIRS for part in p.parts):
            continue
        found.append(p)
    return found


def _open_readonly(db_path: Path) -> sqlite3.Connection:
    """Open SQLite DB strictly read-only (safe on `/repo:ro` Docker mounts with WAL)."""
    encoded = quote(str(db_path.resolve()), safe="/:")
    try:
        conn = sqlite3.connect(f"file:{encoded}?mode=ro", uri=True, timeout=5)
        conn.execute("SELECT name FROM sqlite_master LIMIT 1").fetchall()
        return conn
    except sqlite3.Error:
        conn = sqlite3.connect(f"file:{encoded}?mode=ro&immutable=1", uri=True, timeout=5)
        conn.execute("SELECT name FROM sqlite_master LIMIT 1").fetchall()
        return conn


def introspect_sqlite_database(db_path: Path, rel_path: str) -> dict[str, Any] | None:
    """Extract schema-only metadata (tables, views, indexes, triggers, columns, FKs, journal_mode)."""
    conn: sqlite3.Connection | None = None
    try:
        conn = _open_readonly(db_path)
        jmode_row = conn.execute("PRAGMA journal_mode").fetchone()
        journal_mode = str(jmode_row[0]).lower() if jmode_row and jmode_row[0] else "unknown"

        objs = conn.execute(
            "SELECT type, name, tbl_name FROM sqlite_master "
            "WHERE name NOT LIKE 'sqlite_%' ORDER BY type, name"
        ).fetchall()

        entities: list[DatabaseEntityInfo] = []
        for obj_type, name, tbl_name in objs:
            kind = str(obj_type).lower()
            cols: list[ParameterInfo] = []
            fks: list[dict[str, str]] = []
            if kind in ("table", "view"):
                safe_name = str(name).replace('"', '""')
                for col in conn.execute(f'PRAGMA table_info("{safe_name}")').fetchall():
                    # col: (cid, name, type, notnull, dflt_value, pk)
                    col_name = str(col[1])
                    col_type = str(col[2] or "")
                    if col[5]:
                        col_type = f"{col_type} PK".strip()
                    cols.append(ParameterInfo(name=col_name, type_annotation=col_type))
                if kind == "table":
                    for fk in conn.execute(f'PRAGMA foreign_key_list("{safe_name}")').fetchall():
                        # fk: (id, seq, table, from, to, on_update, on_delete, match)
                        fks.append(
                            {
                                "column": str(fk[3] or ""),
                                "ref_table": str(fk[2] or ""),
                                "ref_column": str(fk[4] or "id"),
                            }
                        )
            entities.append(
                DatabaseEntityInfo(
                    name=str(name),
                    table_name=str(tbl_name or name),
                    kind=kind,
                    file_path=rel_path,
                    columns=cols[:60],
                    foreign_keys=fks,
                    framework=f"SQLite ({journal_mode.upper()})",
                )
            )
        return {"path": rel_path, "journal_mode": journal_mode, "entities": entities}
    except Exception:
        return None
    finally:
        if conn is not None:
            conn.close()


def enrich_graph_with_sqlite_schemas(graph: nx.DiGraph, repo_path: str | Path) -> dict[str, int]:
    """Discover `.db`/`.sqlite`/`.sqlite3` files and enrich the Knowledge Graph with exact schemas."""
    root = Path(repo_path).resolve()
    dbs = discover_sqlite_databases(root)
    stats = {"databases": 0, "tables": 0, "views": 0, "indexes": 0, "foreign_keys": 0}
    for db_path in dbs:
        rel = db_path.relative_to(root).as_posix()
        info = introspect_sqlite_database(db_path, rel)
        if info is None:
            continue
        stats["databases"] += 1
        db_file_id = f"sqlite:{rel}"
        graph.add_node(
            db_file_id,
            node_type="SQLiteDatabase",
            label=rel,
            journal_mode=info["journal_mode"],
            source="sqlite3",
        )
        for ent in info["entities"]:
            if ent.kind == "table":
                stats["tables"] += 1
            elif ent.kind == "view":
                stats["views"] += 1
            elif ent.kind == "index":
                stats["indexes"] += 1
            nid = f"db:{ent.name}"
            graph.add_node(
                nid,
                node_type="DatabaseEntity",
                label=ent.name,
                table_name=ent.table_name,
                kind=ent.kind,
                journal_mode=info["journal_mode"],
                column_count=len(ent.columns),
                source="sqlite3",
            )
            graph.add_edge(db_file_id, nid, edge_type="CONTAINS_DB_OBJECT", source="sqlite3")
            for fk in ent.foreign_keys:
                rt = fk.get("ref_table", "")
                if rt:
                    ref_id = f"db:{rt}"
                    if not graph.has_node(ref_id):
                        graph.add_node(ref_id, node_type="DatabaseEntity", label=rt, table_name=rt, kind="table", source="sqlite3")
                    graph.add_edge(
                        nid,
                        ref_id,
                        edge_type="FOREIGN_KEY_TO",
                        column=fk.get("column", ""),
                        ref_column=fk.get("ref_column", ""),
                        source="sqlite3",
                    )
                    stats["foreign_keys"] += 1
    return stats
