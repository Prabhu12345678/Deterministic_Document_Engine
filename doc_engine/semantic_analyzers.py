"""Unified Pluggable Semantic Analyzer Adapters (LSP/multilspy, Joern CPG, Semgrep, Native Compilers).

Complements tree-sitter, SQLGlot, and SCIP by integrating optional compiler-grade
and static-analysis ecosystems whenever their tools or exported artifacts are present:
  - Native compiler exports (`roslyn`, `ts_compiler`, `spoon`, `go_callgraph`, `pyright`, `rust_analyzer`, `libclang`, `phpstan`)
  - Joern CPG JSON exports (`cpg.json` / `joern_cpg.json`) for CFG/PDG dataflow edges
  - Semgrep OSS JSON findings (`semgrep_results.json` or live `semgrep --json` when installed)
  - LSP servers detection (`multilspy`, `pyright-langserver`, `typescript-language-server`, `gopls`, `jdtls`, `csharp-ls`, `rust-analyzer`, `clangd`)

Every adapter degrades gracefully with zero hard dependencies.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
from typing import Any

import networkx as nx

_LSP_BINARIES = {
    "python": "pyright-langserver",
    "typescript": "typescript-language-server",
    "go": "gopls",
    "java": "jdtls",
    "csharp": "csharp-ls",
    "rust": "rust-analyzer",
    "cpp": "clangd",
    "php": "intelephense",
}


def detect_available_semantic_tools() -> dict[str, Any]:
    """Report which optional Roslyn-like semantic tools/libraries are available locally."""
    lsp_available = {lang: (shutil.which(binary) is not None) for lang, binary in _LSP_BINARIES.items()}
    return {
        "sqlglot": importlib.util.find_spec("sqlglot") is not None,
        "multilspy": importlib.util.find_spec("multilspy") is not None,
        "joern": shutil.which("joern") is not None,
        "semgrep": shutil.which("semgrep") is not None,
        "lsp_servers": lsp_available,
    }


def _find_fn_node(graph: nx.DiGraph, rel_path: str, name: str) -> str | None:
    prefix = f"fn:{rel_path}:{name}:"
    for nid in graph.nodes():
        if nid.startswith(prefix):
            return nid
    # Fallback by label suffix
    for nid, data in graph.nodes(data=True):
        if data.get("node_type") == "FunctionOrMethod" and str(data.get("label", "")).endswith(f".{name}"):
            return nid
    return None


def _import_native_export_file(graph: nx.DiGraph, path: Path, stats: dict[str, int]) -> None:
    try:
        data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    except Exception:
        return
    if not isinstance(data, dict):
        return
    analyzer = str(data.get("analyzer", "native_compiler"))
    stats["files"] += 1

    for call in data.get("calls") or []:
        if not isinstance(call, dict):
            continue
        cf = str(call.get("caller_file", "")).replace("\\", "/")
        cn = str(call.get("caller", ""))
        tf = str(call.get("callee_file", "")).replace("\\", "/")
        tn = str(call.get("callee", ""))
        if not (cn and tn):
            continue
        src = _find_fn_node(graph, cf, cn) or f"fn:ref:{cf}:{cn}"
        dst = _find_fn_node(graph, tf, tn) or f"fn:ref:{tf}:{tn}"
        if not graph.has_node(src):
            graph.add_node(src, node_type="FunctionOrMethod", label=cn, source=analyzer)
        if not graph.has_node(dst):
            graph.add_node(dst, node_type="FunctionOrMethod", label=tn, source=analyzer)
        graph.add_edge(src, dst, edge_type="CALLS", resolved=True, source=analyzer)
        stats["calls"] += 1

    for inh in data.get("inheritance") or []:
        if not isinstance(inh, dict):
            continue
        f = str(inh.get("file", "")).replace("\\", "/")
        cls = str(inh.get("class", ""))
        base = str(inh.get("base", ""))
        if not (cls and base):
            continue
        src = f"class:{f}:{cls}"
        dst = f"class:ref:{base}"
        for nid, nd in graph.nodes(data=True):
            if nd.get("node_type") == "ClassOrComponent" and nd.get("label") == base:
                dst = nid
                break
        if not graph.has_node(src):
            graph.add_node(src, node_type="ClassOrComponent", label=cls, source=analyzer)
        if not graph.has_node(dst):
            graph.add_node(dst, node_type="ClassOrComponent", label=base, source=analyzer)
        graph.add_edge(src, dst, edge_type="INHERITS_FROM", resolved=True, source=analyzer, kind=inh.get("kind", "extends"))
        stats["inheritance"] += 1

    for tinfo in data.get("types") or []:
        if not isinstance(tinfo, dict):
            continue
        sym = str(tinfo.get("symbol", ""))
        typ = str(tinfo.get("type", ""))
        f = str(tinfo.get("file", "")).replace("\\", "/")
        if sym and typ:
            nid = _find_fn_node(graph, f, sym) or f"class:{f}:{sym}"
            if graph.has_node(nid):
                graph.nodes[nid]["resolved_type"] = typ
                graph.nodes[nid]["type_source"] = analyzer
                stats["types"] += 1


def run_roslyn_exporter_if_available(repo_path: str | Path, output_dir: str | Path | None = None) -> Path | None:
    """Run the bundled C# Roslyn sidecar exporter when `dotnet` is installed and repo has `.cs` files."""
    if shutil.which("dotnet") is None or output_dir is None:
        return None
    root = Path(repo_path)
    if not root.is_dir() or not any(root.rglob("*.cs")):
        return None
    proj = Path(__file__).resolve().parent.parent / "tools" / "roslyn-exporter" / "RoslynExporter.csproj"
    if not proj.is_file():
        return None
    out_json = Path(output_dir) / "semantic_export_roslyn.json"
    out_json.parent.mkdir(parents=True, exist_ok=True)
    try:
        proc = subprocess.run(
            ["dotnet", "run", "--no-restore", "--project", str(proj), "--", str(root), str(out_json)],
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
        if proc.returncode == 0 and out_json.is_file():
            return out_json
    except Exception:
        pass
    return None


def enrich_graph_with_native_exports(
    graph: nx.DiGraph,
    repo_path: str | Path,
    output_dir: str | Path | None = None,
) -> dict[str, int]:
    """Import normalized compiler-native semantic exports (`semantic_export*.json`)."""
    root = Path(repo_path)
    stats = {"files": 0, "calls": 0, "inheritance": 0, "types": 0}
    if not root.is_dir():
        return stats

    candidates = sorted(p for p in root.rglob("semantic_export*.json") if p.is_file() and ".git" not in p.parts)
    roslyn_out = run_roslyn_exporter_if_available(root, output_dir=output_dir)
    if roslyn_out is not None:
        candidates.append(roslyn_out)
    for path in candidates:
        _import_native_export_file(graph, path, stats)

    return stats


def enrich_graph_with_joern_cpg(graph: nx.DiGraph, repo_path: str | Path) -> dict[str, int]:
    """Import Joern Code Property Graph (CPG) CFG/PDG dataflow edges from `cpg.json` / `joern_cpg.json`."""
    root = Path(repo_path)
    stats = {"files": 0, "nodes": 0, "dataflow_edges": 0, "control_edges": 0}
    if not root.is_dir():
        return stats

    candidates = []
    for pat in ("joern_cpg.json", "cpg.json"):
        candidates.extend(sorted(p for p in root.rglob(pat) if p.is_file() and ".git" not in p.parts))

    for path in candidates:
        try:
            data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            continue
        if not isinstance(data, dict):
            continue
        stats["files"] += 1

        for node in data.get("nodes") or []:
            if not isinstance(node, dict) or not node.get("id"):
                continue
            nid = f"cpg:{node['id']}"
            graph.add_node(
                nid,
                node_type=f"CPG_{node.get('label', 'Node')}",
                label=str(node.get("code") or node.get("name") or node["id"])[:80],
                file=str(node.get("filename", "")),
                line=node.get("lineNumber"),
                source="joern",
            )
            stats["nodes"] += 1

        for edge in data.get("edges") or []:
            if not isinstance(edge, dict):
                continue
            src_raw = edge.get("out") or edge.get("source")
            dst_raw = edge.get("in") or edge.get("target")
            etype = str(edge.get("label") or edge.get("type") or "").upper()
            if not (src_raw and dst_raw and etype):
                continue
            src = f"cpg:{src_raw}"
            dst = f"cpg:{dst_raw}"
            if etype in ("REACHING_DEF", "DATA_FLOW", "DATAFLOW", "DDG"):
                if graph.has_edge(src, dst):
                    graph.edges[src, dst]["data_flow"] = True
                else:
                    graph.add_edge(src, dst, edge_type="DATA_FLOWS_TO", resolved=True, source="joern", data_flow=True)
                stats["dataflow_edges"] += 1
            elif etype in ("CFG", "CONTROL_FLOW", "CDG"):
                if graph.has_edge(src, dst):
                    graph.edges[src, dst]["control_flow"] = True
                else:
                    graph.add_edge(src, dst, edge_type="CONTROL_FLOWS_TO", resolved=True, source="joern", control_flow=True)
                stats["control_edges"] += 1

    return stats


def enrich_graph_with_semgrep(
    graph: nx.DiGraph,
    repo_path: str | Path,
    run_live_if_installed: bool = False,
) -> dict[str, int]:
    """Import Semgrep OSS findings from `semgrep_results.json` (or live `semgrep --json`)."""
    root = Path(repo_path)
    stats = {"files": 0, "findings": 0}
    if not root.is_dir():
        return stats

    results_data: list[dict[str, Any]] = []
    candidates = sorted(p for p in root.rglob("semgrep_results.json") if p.is_file() and ".git" not in p.parts)
    for path in candidates:
        try:
            payload = json.loads(path.read_text(encoding="utf-8", errors="replace"))
            if isinstance(payload, dict) and isinstance(payload.get("results"), list):
                results_data.extend(payload["results"])
                stats["files"] += 1
        except Exception:
            continue

    if not results_data and run_live_if_installed and shutil.which("semgrep"):
        try:
            proc = subprocess.run(
                ["semgrep", "--config", "auto", "--json", "--quiet", str(root)],
                capture_output=True,
                text=True,
                timeout=120,
                check=False,
            )
            if proc.stdout.strip():
                payload = json.loads(proc.stdout)
                if isinstance(payload, dict) and isinstance(payload.get("results"), list):
                    results_data.extend(payload["results"])
        except Exception:
            pass

    for idx, finding in enumerate(results_data, start=1):
        if not isinstance(finding, dict):
            continue
        check_id = str(finding.get("check_id", f"rule_{idx}"))
        f_path = str(finding.get("path", "")).replace("\\", "/")
        start_line = (finding.get("start") or {}).get("line", 0)
        extra = finding.get("extra") or {}
        msg = str(extra.get("message", ""))[:160]
        sev = str(extra.get("severity", "INFO"))

        nid = f"semgrep:{check_id}:{f_path}:{start_line}:{idx}"
        graph.add_node(
            nid,
            node_type="SemgrepFinding",
            label=f"[{sev}] {check_id.split('.')[-1]}",
            severity=sev,
            message=msg,
            source_file=f_path,
            line=start_line,
            source="semgrep",
        )
        # Link to file node if present
        file_nid = f"file:{f_path}"
        if graph.has_node(file_nid):
            graph.add_edge(file_nid, nid, edge_type="HAS_SEMGREP_FINDING", source="semgrep")
        else:
            for gn in list(graph.nodes()):
                if gn.startswith("file:") and f_path.endswith(gn[5:]):
                    graph.add_edge(gn, nid, edge_type="HAS_SEMGREP_FINDING", source="semgrep")
                    break
        stats["findings"] += 1

    return stats


def enrich_graph_with_all_semantic_analyzers(
    graph: nx.DiGraph,
    repo_path: str | Path,
    output_dir: str | Path | None = None,
) -> dict[str, Any]:
    """Run all pluggable semantic graph enrichers (Native Compilers / Roslyn, Joern CPG, Semgrep)."""
    native_stats = enrich_graph_with_native_exports(graph, repo_path, output_dir=output_dir)
    joern_stats = enrich_graph_with_joern_cpg(graph, repo_path)
    semgrep_stats = enrich_graph_with_semgrep(graph, repo_path)
    return {
        "available_tools": detect_available_semantic_tools(),
        "native": native_stats,
        "joern": joern_stats,
        "semgrep": semgrep_stats,
    }
