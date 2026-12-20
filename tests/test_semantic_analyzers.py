"""Tests for unified semantic analyzer adapters (Native Compilers, Joern CPG, Semgrep, LSP)."""

from __future__ import annotations

import json
from pathlib import Path

import networkx as nx

from doc_engine.cli import run_pipeline
from doc_engine.semantic_analyzers import (
    detect_available_semantic_tools,
    enrich_graph_with_joern_cpg,
    enrich_graph_with_native_exports,
    enrich_graph_with_semgrep,
)


def test_detect_available_semantic_tools() -> None:
    tools = detect_available_semantic_tools()
    assert "sqlglot" in tools
    assert "multilspy" in tools
    assert "joern" in tools
    assert "semgrep" in tools
    assert "lsp_servers" in tools
    assert "csharp" in tools["lsp_servers"]


def test_native_compiler_roslyn_export_enrichment(tmp_path: Path) -> None:
    (tmp_path / "semantic_export_roslyn.json").write_text(
        json.dumps(
            {
                "analyzer": "roslyn",
                "language": "csharp",
                "calls": [
                    {
                        "caller_file": "Billing/BillingController.cs",
                        "caller": "Charge",
                        "callee_file": "Billing/PaymentGateway.cs",
                        "callee": "ProcessCard",
                    }
                ],
                "inheritance": [
                    {
                        "file": "Billing/BillingController.cs",
                        "class": "BillingController",
                        "base": "IBillingService",
                        "kind": "implements",
                    }
                ],
                "types": [
                    {
                        "file": "Billing/BillingController.cs",
                        "symbol": "Charge",
                        "type": "Task<IActionResult>",
                    }
                ],
            }
        ),
        encoding="utf-8",
    )

    g = nx.DiGraph()
    g.add_node("fn:Billing/BillingController.cs:Charge:10", node_type="FunctionOrMethod", label="Billing.Charge")
    stats = enrich_graph_with_native_exports(g, tmp_path)
    assert stats["files"] == 1
    assert stats["calls"] == 1
    assert stats["inheritance"] == 1
    assert stats["types"] == 1
    assert g.nodes["fn:Billing/BillingController.cs:Charge:10"]["resolved_type"] == "Task<IActionResult>"
    assert any(d.get("edge_type") == "CALLS" and d.get("source") == "roslyn" for _, _, d in g.edges(data=True))
    assert any(d.get("edge_type") == "INHERITS_FROM" and d.get("source") == "roslyn" for _, _, d in g.edges(data=True))


def test_joern_cpg_and_semgrep_enrichment(tmp_path: Path) -> None:
    (tmp_path / "joern_cpg.json").write_text(
        json.dumps(
            {
                "nodes": [
                    {"id": "1", "label": "IDENTIFIER", "code": "userInput", "filename": "app.py", "lineNumber": 5},
                    {"id": "2", "label": "CALL", "code": "execute(sql)", "filename": "app.py", "lineNumber": 8},
                ],
                "edges": [
                    {"out": "1", "in": "2", "label": "REACHING_DEF"},
                    {"out": "1", "in": "2", "label": "CFG"},
                ],
            }
        ),
        encoding="utf-8",
    )
    (tmp_path / "semgrep_results.json").write_text(
        json.dumps(
            {
                "results": [
                    {
                        "check_id": "python.lang.security.audit.sqli",
                        "path": "app.py",
                        "start": {"line": 8},
                        "extra": {"message": "Possible SQL injection", "severity": "ERROR"},
                    }
                ]
            }
        ),
        encoding="utf-8",
    )

    g = nx.DiGraph()
    g.add_node("file:app.py", node_type="File", label="app.py")
    j_stats = enrich_graph_with_joern_cpg(g, tmp_path)
    s_stats = enrich_graph_with_semgrep(g, tmp_path)
    assert j_stats["nodes"] == 2
    assert j_stats["dataflow_edges"] == 1
    assert j_stats["control_edges"] == 1
    assert s_stats["findings"] == 1
    assert any(d.get("edge_type") == "DATA_FLOWS_TO" or d.get("data_flow") for _, _, d in g.edges(data=True))
    assert any(d.get("edge_type") == "CONTROL_FLOWS_TO" or d.get("control_flow") for _, _, d in g.edges(data=True))
    assert any(d.get("edge_type") == "HAS_SEMGREP_FINDING" for _, _, d in g.edges(data=True))


def test_semantic_analyzers_pipeline_integration(tmp_path: Path) -> None:
    repo = tmp_path / "sem_repo"
    repo.mkdir()
    (repo / "app.py").write_text("def handle():\n    return True\n", encoding="utf-8")
    (repo / "semantic_export_pyright.json").write_text(
        json.dumps(
            {
                "analyzer": "pyright",
                "language": "python",
                "calls": [{"caller_file": "app.py", "caller": "handle", "callee_file": "db.py", "callee": "save"}],
            }
        ),
        encoding="utf-8",
    )
    out = tmp_path / "out"
    res = run_pipeline(repo, out, force_full=True)
    assert res["semantic_stats"]["native"]["files"] == 1
    assert res["semantic_stats"]["native"]["calls"] == 1
