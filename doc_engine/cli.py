"""CLI and Pipeline Runner for the Deterministic Technical Documentation Engine."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import Any

from doc_engine.api_spec_importer import enrich_graph_with_api_specs
from doc_engine.astro_importer import enrich_graph_with_astro_compiler
from doc_engine.business_semantics import (
    extract_state_transitions,
    lift_business_rules,
    load_domain_glossary,
    stitch_cross_service_journeys,
)
from doc_engine.business_usecase_extractor import extract_business_use_cases
from doc_engine.commit_tracker import IncrementalDelta, compute_incremental_delta, save_engine_state
from doc_engine.confidence_scorer import compute_confidence_scores
from doc_engine.doc_generator import export_documentation
from doc_engine.graph_builder import (
    _compute_metrics,
    build_knowledge_graph,
    restore_graph_from_state,
    update_knowledge_graph_incremental,
)
from doc_engine.graph_store import save_graph_to_sqlite
from doc_engine.llm_enhancer import (
    LLMConfig,
    draft_glossary_with_llm,
    enhance_narratives_with_llm,
    resolve_llm_config,
)
from doc_engine.narrative_synthesizer import synthesize_narratives
from doc_engine.parser_engine import analyze_repository
from doc_engine.projections import build_hld_projection, build_lld_projection
from doc_engine.qa_verifier import run_qa_verification
from doc_engine.scip_importer import enrich_graph_with_scip
from doc_engine.semantic_analyzers import enrich_graph_with_all_semantic_analyzers
from doc_engine.sqlite_introspector import enrich_graph_with_sqlite_schemas
from doc_engine.training_guide import export_traceability_explorer, export_training_and_portal
from doc_engine.uml_generator import generate_uml_diagrams
from doc_engine.user_manual_generator import export_user_manual


def run_pipeline(
    repo_path: str | Path,
    output_dir: str | Path,
    force_full: bool = False,
    include_hashes: bool = False,
    llm_config: LLMConfig | None = None,
    draft_glossary: bool = False,
    repo_name_override: str | None = None,
    llm_stages: set[str] | None = None,
) -> dict[str, Any]:
    """Execute the commit-aware deterministic documentation pipeline on a local repository."""
    out = Path(output_dir)
    root = Path(repo_path).resolve()
    state_path = out / ".doc_engine_state.json"

    analysis = analyze_repository(root, repo_name_override=repo_name_override)
    current_rel_files = [f.relative_path for f in analysis.files]
    delta, prior_state = compute_incremental_delta(root, state_path, current_rel_files, force_full=force_full)

    use_cases = extract_business_use_cases(analysis)
    glossary = load_domain_glossary(root)
    business_rules = lift_business_rules(analysis, use_cases)
    state_transitions = extract_state_transitions(analysis)
    cross_journeys = stitch_cross_service_journeys(analysis, use_cases)

    if delta.mode == "NO_CHANGES_CACHED" and prior_state is not None:
        graph = restore_graph_from_state(prior_state)
        metrics = _compute_metrics(graph, analysis)
    elif delta.mode == "INCREMENTAL_COMMIT_UPDATE" and prior_state is not None:
        graph, metrics = update_knowledge_graph_incremental(
            prior_state,
            analysis,
            use_cases,
            delta.added_or_modified_files,
            delta.deleted_files,
            delta.affected_modules,
            delta.current_commit_sha,
            delta.current_commit_time_iso,
        )
    else:
        graph, metrics = build_knowledge_graph(analysis, use_cases, business_rules=business_rules)
        for nid in graph.nodes():
            if nid.startswith(("module:", "file:", "uc:", "container:")):
                graph.nodes[nid]["last_updated_commit"] = delta.current_commit_sha
                graph.nodes[nid]["last_updated_time"] = delta.current_commit_time_iso

    scip_stats = enrich_graph_with_scip(graph, root)
    api_spec_stats = enrich_graph_with_api_specs(graph, root)
    sqlite_stats = enrich_graph_with_sqlite_schemas(graph, root)
    astro_stats = enrich_graph_with_astro_compiler(graph, root, output_dir=out)
    semantic_stats = enrich_graph_with_all_semantic_analyzers(graph, root, output_dir=out)
    if (
        scip_stats.get("indexes_found", 0) > 0
        or sum(api_spec_stats.values()) > 0
        or sqlite_stats.get("databases", 0) > 0
        or astro_stats.get("files", 0) > 0
        or semantic_stats["native"]["files"] > 0
        or semantic_stats["joern"]["files"] > 0
        or semantic_stats["semgrep"]["findings"] > 0
    ):
        metrics = _compute_metrics(graph, analysis)

    repo_conf, mod_confs, uc_confs = compute_confidence_scores(analysis, use_cases)
    diagrams = generate_uml_diagrams(analysis, use_cases, graph, out / "diagrams", state_transitions=state_transitions)
    narratives = synthesize_narratives(analysis, use_cases, graph, metrics, uc_confs)

    active_llm = (llm_config or LLMConfig()).normalized()
    llm_cache_path = out / ".llm_cache.json"
    llm_stats = enhance_narratives_with_llm(
        active_llm,
        analysis,
        use_cases,
        business_rules,
        narratives,
        cache_path=llm_cache_path,
        stages=llm_stages,
    )
    glossary_draft_path = None
    if draft_glossary and active_llm.provider != "none":
        candidate = out / "domain_glossary.draft.yaml"
        if draft_glossary_with_llm(active_llm, analysis, use_cases, candidate, cache_path=llm_cache_path):
            glossary_draft_path = str(candidate)
    outputs = export_documentation(
        out,
        analysis,
        use_cases,
        graph,
        metrics,
        repo_conf,
        mod_confs,
        uc_confs,
        diagrams,
        narratives,
        commit_delta=delta,
        business_rules=business_rules,
        state_transitions=state_transitions,
        glossary=glossary,
        include_hashes=include_hashes,
    )
    training_outputs = export_training_and_portal(
        out,
        analysis,
        use_cases,
        metrics,
        repo_conf,
        business_rules,
        state_transitions,
        glossary,
    )
    outputs.update(training_outputs)

    user_manual_outputs = export_user_manual(
        out,
        analysis,
        use_cases,
        business_rules,
        state_transitions,
        narratives.hld.project_business_purpose,
    )
    outputs.update(user_manual_outputs)

    hld_proj = build_hld_projection(analysis, use_cases, business_rules)
    lld_proj = build_lld_projection(analysis, use_cases, business_rules)
    outputs["traceability_html"] = export_traceability_explorer(out, analysis, lld_proj.traceability_matrix)

    qa_report = run_qa_verification(out, analysis, outputs, llm_stats=llm_stats)
    outputs["qa_report_json"] = qa_report["report_path"]
    outputs["qa_report_sarif"] = qa_report["sarif_path"]

    graph_db_path = out / ".doc_engine_graph.db"
    save_graph_to_sqlite(graph, graph_db_path)
    outputs["knowledge_graph_sqlite"] = str(graph_db_path)

    file_hashes = {f.relative_path: f.sha256_hash for f in analysis.files}
    graph_nodes = sorted([{"id": n, **d} for n, d in graph.nodes(data=True)], key=lambda x: x["id"])
    graph_edges = sorted([{"source": u, "target": v, **d} for u, v, d in graph.edges(data=True)], key=lambda x: (x["source"], x["target"], x.get("edge_type", "")))
    save_engine_state(
        state_path,
        delta.current_commit_sha,
        delta.current_commit_time_iso,
        file_hashes,
        graph_nodes,
        graph_edges,
    )

    return {
        "analysis": analysis,
        "use_cases": use_cases,
        "graph": graph,
        "metrics": metrics,
        "repo_confidence": repo_conf,
        "module_confidences": mod_confs,
        "use_case_confidences": uc_confs,
        "diagrams": diagrams,
        "narratives": narratives,
        "commit_delta": delta,
        "business_rules": business_rules,
        "state_transitions": state_transitions,
        "glossary": glossary,
        "cross_journeys": cross_journeys,
        "llm_stats": llm_stats,
        "glossary_draft_path": glossary_draft_path,
        "scip_stats": scip_stats,
        "api_spec_stats": api_spec_stats,
        "sqlite_stats": sqlite_stats,
        "astro_stats": astro_stats,
        "semantic_stats": semantic_stats,
        "hld_projection": hld_proj,
        "lld_projection": lld_proj,
        "qa_report": qa_report,
        "outputs": outputs,
    }


def select_repo_folder(initial_dir: str | Path = ".") -> str:
    """Select a local Git/DevOps checked-out repository folder via GUI dialog or terminal prompt."""
    import os

    if os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"):
        try:
            import tkinter as tk
            from tkinter import filedialog

            root = tk.Tk()
            root.withdraw()
            chosen = filedialog.askdirectory(
                initialdir=str(Path(initial_dir).resolve()),
                title="Select Checked-Out Git / DevOps Repository Folder",
            )
            root.destroy()
            if chosen:
                return chosen
        except Exception:
            pass

    entered = input("Enter path to checked-out Git/DevOps repository folder [.]: ").strip()
    return entered or "."


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="doc-engine",
        description="100% Deterministic Offline Technical Documentation Engine",
    )
    parser.add_argument("repo_path", nargs="?", default=None, help="Path to the local repository to analyze")
    parser.add_argument("--select", action="store_true", help="Interactively select a checked-out repo folder")
    parser.add_argument("--full-rebuild", action="store_true", help="Force full Knowledge Graph rebuild ignoring commit cache")
    parser.add_argument("--include-hashes", action="store_true", help="Include full SHA-256 and Merkle hash tables in rendered HLD/LLD documents")
    parser.add_argument("--llm-provider", choices=["none", "ollama", "openai", "claude", "anthropic", "antigravity"], default=None, help="Optional LLM provider for prose enhancement (default: none)")
    parser.add_argument("--llm-model", default=None, help="Model name (e.g. llama3.2, gpt-4o-mini, claude-3-5-haiku-latest)")
    parser.add_argument("--llm-base-url", default=None, help="Custom API base URL (e.g. http://localhost:11434 or OpenAI-compatible endpoint)")
    parser.add_argument("--llm-api-key", default=None, help="API key for OpenAI/Claude (or set OPENAI_API_KEY / ANTHROPIC_API_KEY)")
    parser.add_argument("--llm-timeout", type=int, default=None, help="HTTP timeout in seconds for LLM calls")
    parser.add_argument("--llm-stages", default="all", help="Comma-separated LLM stages: all or subset of hld,layers,flows,modules,rules,functions")
    parser.add_argument("--llm-config", default=None, help="Path to YAML/JSON LLM configuration file")
    parser.add_argument("--draft-glossary", action="store_true", help="Auto-draft domain_glossary.draft.yaml using the configured LLM")
    parser.add_argument("--min-confidence", type=float, default=None, help="Fail with exit code 2 if overall confidence score is below this threshold")
    parser.add_argument("--fail-on-unpinned", action="store_true", help="Fail with exit code 2 if unpinned Docker base images are detected")
    parser.add_argument("--repo-name", default=None, help="Override detected repository name (useful when mounting /repo in Docker)")
    parser.add_argument("-o", "--output", default="docs_output", help="Output directory for HLD/LLD artifacts")
    args = parser.parse_args(argv)

    target_repo = args.repo_path
    if args.select or not target_repo:
        target_repo = select_repo_folder()

    llm_cfg = resolve_llm_config(
        provider=args.llm_provider,
        model=args.llm_model,
        base_url=args.llm_base_url,
        api_key=args.llm_api_key,
        timeout_seconds=args.llm_timeout,
        config_file=args.llm_config,
    )
    try:
        result = run_pipeline(
            target_repo,
            args.output,
            force_full=args.full_rebuild,
            include_hashes=args.include_hashes,
            llm_config=llm_cfg,
            draft_glossary=args.draft_glossary,
            repo_name_override=args.repo_name,
            llm_stages={s.strip().lower() for s in str(args.llm_stages).split(",") if s.strip()},
        )
    except (FileNotFoundError, NotADirectoryError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"Repository: {result['analysis'].repo_name}")
    print(f"Overall Confidence: {result['repo_confidence'].overall_score}%")
    llm_stats = result.get("llm_stats") or {}
    if llm_stats.get("provider", "none") != "none":
        print(
            f"LLM: {llm_stats['provider']}:{llm_stats['model']} "
            f"(enhanced={llm_stats['enhanced']}, calls={llm_stats.get('calls_made', 0)}, "
            f"cache_hits={llm_stats['cache_hits']}, fallback={llm_stats['fallback_used']}, "
            f"hld_layers={llm_stats.get('hld_layers_enhanced', False)}, "
            f"flows={llm_stats.get('flows_enhanced', 0)}, "
            f"modules={llm_stats.get('modules_enhanced', 0)}, "
            f"rules={llm_stats.get('rules_enhanced', 0)}, "
            f"functions={llm_stats.get('functions_enhanced', 0)}, "
            f"rejected={llm_stats.get('rejected_hallucinations', 0)})"
        )
    scip = result.get("scip_stats") or {}
    if scip.get("indexes_found", 0) > 0:
        print(
            f"SCIP Enrichment: {scip['indexes_found']} index(es) "
            f"(docs={scip['documents']}, defs={scip['definitions']}, "
            f"refs={scip['references']}, rels={scip['relationships']}, "
            f"cross_file={scip['cross_file_edges']})"
        )
    sem = result.get("semantic_stats") or {}
    if sem:
        ns = sem.get("native") or {}
        js = sem.get("joern") or {}
        ss = sem.get("semgrep") or {}
        if ns.get("files") or js.get("files") or ss.get("findings"):
            print(
                f"Semantic Enrichment: native(calls={ns.get('calls', 0)}, inh={ns.get('inheritance', 0)}, types={ns.get('types', 0)}) "
                f"joern(nodes={js.get('nodes', 0)}, ddg={js.get('dataflow_edges', 0)}, cfg={js.get('control_edges', 0)}) "
                f"semgrep(findings={ss.get('findings', 0)})"
            )
    sq = result.get("sqlite_stats") or {}
    if sq.get("databases", 0) > 0:
        print(
            f"SQLite Introspection: {sq['databases']} db(s) "
            f"(tables={sq['tables']}, views={sq['views']}, indexes={sq['indexes']}, fks={sq['foreign_keys']})"
        )
    ast_st = result.get("astro_stats") or {}
    if ast_st.get("files", 0) > 0:
        print(
            f"Astro Compiler: {ast_st['files']} file(s) "
            f"(ssr_pages={ast_st['ssr_pages']}, component_edges={ast_st['component_edges']}, directives={ast_st['directives']})"
        )
    qa = result.get("qa_report") or {}
    if qa:
        print(
            f"QA Gate: {'PASS' if qa.get('passed') else 'WARN'} "
            f"(artifacts={qa.get('artifact_count', 0)}, pngs={qa.get('diagram_png_count', 0)}, "
            f"svgs={qa.get('diagram_svg_count', 0)}, broken_links={len(qa.get('broken_links', []))}, "
            f"secret_findings={len(qa.get('secret_findings', []))})"
        )
    if result.get("glossary_draft_path"):
        print(f"Glossary Draft: {result['glossary_draft_path']}")
    for k, v in result["outputs"].items():
        print(f"  {k}: {v}")

    if args.min_confidence is not None and result["repo_confidence"].overall_score < args.min_confidence:
        print(
            f"QUALITY GATE FAILED: confidence {result['repo_confidence'].overall_score}% < {args.min_confidence}%",
            file=sys.stderr,
        )
        return 2
    if args.fail_on_unpinned and result["analysis"].risk_findings:
        print(
            f"QUALITY GATE FAILED: {len(result['analysis'].risk_findings)} unpinned container image risk(s) detected",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
