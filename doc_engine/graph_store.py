"""Persistent SQLite-backed Knowledge Graph store (`.doc_engine_graph.db`)."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

import networkx as nx


def save_graph_to_sqlite(graph: nx.DiGraph, db_path: str | Path) -> dict[str, int]:
    """Persist a NetworkX Knowledge Graph into an indexed SQLite database."""
    target = Path(db_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(target))
    try:
        conn.execute("DROP TABLE IF EXISTS kg_nodes")
        conn.execute("DROP TABLE IF EXISTS kg_edges")
        conn.execute(
            "CREATE TABLE kg_nodes (id TEXT PRIMARY KEY, node_type TEXT, label TEXT, attrs_json TEXT)"
        )
        conn.execute(
            "CREATE TABLE kg_edges (source TEXT, target TEXT, edge_type TEXT, attrs_json TEXT)"
        )
        conn.execute("CREATE INDEX idx_kg_nodes_type ON kg_nodes(node_type)")
        conn.execute("CREATE INDEX idx_kg_edges_type ON kg_edges(edge_type)")
        conn.execute("CREATE INDEX idx_kg_edges_src ON kg_edges(source)")
        conn.execute("CREATE INDEX idx_kg_edges_dst ON kg_edges(target)")

        node_rows = [
            (
                str(nid),
                str(data.get("node_type", "")),
                str(data.get("label", nid)),
                json.dumps(data, default=str, separators=(",", ":")),
            )
            for nid, data in sorted(graph.nodes(data=True), key=lambda x: str(x[0]))
        ]
        edge_rows = [
            (
                str(u),
                str(v),
                str(data.get("edge_type", "")),
                json.dumps(data, default=str, separators=(",", ":")),
            )
            for u, v, data in sorted(
                graph.edges(data=True),
                key=lambda x: (str(x[0]), str(x[1]), str(x[2].get("edge_type", ""))),
            )
        ]
        conn.executemany("INSERT INTO kg_nodes VALUES (?, ?, ?, ?)", node_rows)
        conn.executemany("INSERT INTO kg_edges VALUES (?, ?, ?, ?)", edge_rows)
        conn.commit()
        return {"nodes": len(node_rows), "edges": len(edge_rows)}
    finally:
        conn.close()


def query_graph_sqlite(
    db_path: str | Path,
    node_type: str | None = None,
    limit: int = 100,
) -> list[dict[str, Any]]:
    """Query persisted Knowledge Graph nodes from SQLite without loading the whole graph."""
    conn = sqlite3.connect(str(db_path))
    try:
        if node_type:
            rows = conn.execute(
                "SELECT id, node_type, label, attrs_json FROM kg_nodes WHERE node_type = ? ORDER BY id LIMIT ?",
                (node_type, limit),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT id, node_type, label, attrs_json FROM kg_nodes ORDER BY id LIMIT ?",
                (limit,),
            ).fetchall()
        return [
            {"id": r[0], "node_type": r[1], "label": r[2], "attrs": json.loads(r[3])}
            for r in rows
        ]
    finally:
        conn.close()
