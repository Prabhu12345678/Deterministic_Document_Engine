"""Tests for v2 Milestones 2-5: AST cache, SQLite KG store, API specs, KG verifier, portal search."""

from __future__ import annotations

import json
from pathlib import Path

from doc_engine.api_spec_importer import enrich_graph_with_api_specs
from doc_engine.ast_cache import AstCache
from doc_engine.cli import run_pipeline
from doc_engine.graph_store import query_graph_sqlite
from doc_engine.llm_enhancer import verify_llm_output_against_kg
from doc_engine.parser_engine import _parse_code_file
import networkx as nx


def test_sqlite_ast_cache_roundtrip(tmp_path: Path) -> None:
    src = tmp_path / "svc.py"
    src.write_text("def greet(name: str) -> str:\n    return f'hi {name}'\n", encoding="utf-8")
    pf = _parse_code_file(src, "svc.py", "root", "python")

    cache = AstCache(tmp_path / ".doc_engine_cache.db")
    assert cache.get("svc.py", pf.sha256_hash) is None
    cache.put(pf)
    cache.commit()

    hit = cache.get("svc.py", pf.sha256_hash)
    assert hit is not None
    assert hit.relative_path == "svc.py"
    assert hit.functions[0].name == "greet"
    assert cache.get("svc.py", "stale_hash") is None
    cache.close()


def test_api_spec_importer_openapi_asyncapi_graphql_grpc(tmp_path: Path) -> None:
    (tmp_path / "openapi.json").write_text(
        json.dumps({"openapi": "3.0.3", "paths": {"/v1/payments": {"post": {}, "get": {}}}}),
        encoding="utf-8",
    )
    (tmp_path / "asyncapi.yaml").write_text(
        "asyncapi: 2.6.0\nchannels:\n  orders.created:\n    publish: {}\n",
        encoding="utf-8",
    )
    (tmp_path / "schema.graphql").write_text(
        "type Order { id: ID! }\ninput CreateOrderInput { amount: Int! }\n",
        encoding="utf-8",
    )
    (tmp_path / "orders.proto").write_text(
        'syntax = "proto3";\nservice OrderSvc { rpc CreateOrder(Req) returns (Resp); }\n',
        encoding="utf-8",
    )

    g = nx.DiGraph()
    stats = enrich_graph_with_api_specs(g, tmp_path)
    assert stats["openapi_endpoints"] == 2
    assert stats["asyncapi_channels"] == 1
    assert stats["graphql_types"] == 2
    assert stats["grpc_rpcs"] == 1
    etypes = {d.get("edge_type") for _, _, d in g.edges(data=True)}
    assert {"SPECIFIES_ENDPOINT", "SPECIFIES_CHANNEL", "SPECIFIES_SCHEMA"}.issubset(etypes)


def test_kg_fact_verifier_flags_unknown_identifiers() -> None:
    allowed = {"orders", "customers", "src", "POST /api/orders"}
    assert verify_llm_output_against_kg("Service `src` writes to `orders`.", allowed) == []
    unknown = verify_llm_output_against_kg("Writes to `orders` and `fake_table`.", allowed)
    assert unknown == ["fake_table"]


def test_pipeline_writes_sqlite_graph_and_portal_search(tmp_path: Path) -> None:
    out_dir = tmp_path / "out_v2"
    res = run_pipeline("sample_repo", out_dir, force_full=True)
    db_path = Path(res["outputs"]["knowledge_graph_sqlite"])
    assert db_path.is_file()
    nodes = query_graph_sqlite(db_path, node_type="ServiceModule", limit=20)
    assert len(nodes) >= 3
    idx_html = (out_dir / "index.html").read_text(encoding="utf-8")
    assert "filterMods()" in idx_html
