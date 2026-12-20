"""Tests for SQLGlot SQL analyzer fallback and SCIP semantic Knowledge Graph enricher."""

from __future__ import annotations

import json
from pathlib import Path

import networkx as nx

from doc_engine.cli import run_pipeline
from doc_engine.scip_importer import enrich_graph_with_scip, parse_scip_file
from doc_engine.sql_analyzer import analyze_sql_with_sqlglot, is_sqlglot_available


def _pb_varint(n: int) -> bytes:
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b)
            break
    return bytes(out)


def _pb_bytes(field_num: int, data: bytes) -> bytes:
    return _pb_varint((field_num << 3) | 2) + _pb_varint(len(data)) + data


def _pb_int(field_num: int, value: int) -> bytes:
    return _pb_varint((field_num << 3) | 0) + _pb_varint(value)


def test_scip_protobuf_wire_decoder_and_graph_enrichment(tmp_path: Path) -> None:
    # Build minimal valid SCIP protobuf: Index -> Document(field 2)
    rel = _pb_bytes(1, b"scip-dotnet nuget . IPaymentService#") + _pb_int(3, 1)  # is_implementation=True
    sym_info = _pb_bytes(1, b"scip-dotnet nuget . PaymentService#") + _pb_bytes(3, b"Handles card charges") + _pb_bytes(4, rel)
    occ_def = _pb_bytes(2, b"scip-dotnet nuget . PaymentService#") + _pb_int(3, 1)  # Definition
    doc1 = _pb_bytes(1, b"src/PaymentService.cs") + _pb_bytes(4, b"csharp") + _pb_bytes(2, occ_def) + _pb_bytes(3, sym_info)

    occ_ref = _pb_bytes(2, b"scip-dotnet nuget . PaymentService#") + _pb_int(3, 0)  # Reference
    doc2 = _pb_bytes(1, b"src/OrderController.cs") + _pb_bytes(4, b"csharp") + _pb_bytes(2, occ_ref)

    index_bytes = _pb_bytes(2, doc1) + _pb_bytes(2, doc2)
    scip_path = tmp_path / "index.scip"
    scip_path.write_bytes(index_bytes)

    parsed_docs = parse_scip_file(scip_path)
    assert len(parsed_docs) == 2
    assert parsed_docs[0]["relative_path"] == "src/PaymentService.cs"

    g = nx.DiGraph()
    stats = enrich_graph_with_scip(g, tmp_path)
    assert stats["indexes_found"] == 1
    assert stats["documents"] == 2
    assert stats["definitions"] >= 1
    assert stats["references"] == 1
    assert stats["relationships"] == 1
    assert stats["cross_file_edges"] == 1

    edge_types = {d.get("edge_type") for _, _, d in g.edges(data=True)}
    assert {"SCIP_DEFINES", "SCIP_REFERENCES", "INHERITS_FROM", "IMPORTS"}.issubset(edge_types)
    assert g.has_edge("file:src/OrderController.cs", "file:src/PaymentService.cs")


def test_scip_json_pipeline_integration(tmp_path: Path) -> None:
    repo = tmp_path / "scip_repo"
    (repo / "src").mkdir(parents=True)
    (repo / "src" / "repo.py").write_text("class OrderRepo:\n    def save(self):\n        return True\n", encoding="utf-8")
    (repo / "src" / "service.py").write_text("def checkout():\n    return True\n", encoding="utf-8")
    (repo / "scip_index.json").write_text(
        json.dumps(
            {
                "documents": [
                    {
                        "relative_path": "src/repo.py",
                        "language": "python",
                        "symbols": [{"symbol": "scip-python . OrderRepo#", "documentation": ["Order persistence"]}],
                        "occurrences": [{"symbol": "scip-python . OrderRepo#", "symbol_roles": 1}],
                    },
                    {
                        "relative_path": "src/service.py",
                        "language": "python",
                        "occurrences": [{"symbol": "scip-python . OrderRepo#", "symbol_roles": 0}],
                    },
                ]
            }
        ),
        encoding="utf-8",
    )
    out = tmp_path / "out"
    res = run_pipeline(repo, out, force_full=True)
    assert res["scip_stats"]["indexes_found"] == 1
    assert res["scip_stats"]["cross_file_edges"] == 1
    assert res["graph"].has_edge("file:src/service.py", "file:src/repo.py")


def test_sqlglot_analyzer_graceful_behavior() -> None:
    sql = "CREATE TABLE users (id INT PRIMARY KEY, name TEXT); SELECT id FROM users;"
    res = analyze_sql_with_sqlglot(sql, "schema.sql")
    if is_sqlglot_available():
        assert res is not None
        entities, refs = res
        assert any(e.name == "users" and e.kind == "table" for e in entities)
        assert any(r.table_name == "users" and r.operation == "SELECT" for r in refs)
    else:
        assert res is None
