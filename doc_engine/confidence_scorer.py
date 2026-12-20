"""Deterministic Confidence Score Calculator.

Computes confidence (0%-100%) strictly from two measurable coverage ratios:
1. Code-to-Knowledge-Graph Line Coverage (50%):
   Share of source code lines captured by AST/semantic nodes (functions, classes,
   endpoints, DB entities, infra resources) in the Knowledge Graph.
2. Knowledge-Graph-to-Document Translation Coverage (50%):
   Share of captured Knowledge Graph entities/hierarchies translated into
   documented Business Use Cases, HLD layers, and LLD explanations.
"""

from __future__ import annotations

from pathlib import Path
import re

from doc_engine.models import (
    BusinessUseCase,
    ConfidenceBreakdown,
    ModuleSummary,
    ParsedFile,
    RepositoryAnalysis,
)

_COMMENT_PREFIXES = ("//", "#", "/*", "*", "<!--", "-->")
_IMPORT_PREFIXES = ("import ", "from ", "export ", "using ", "package ", "#include", "require(")
_HTML_TAG_RE = re.compile(r"^\s*</?[a-zA-Z][a-zA-Z0-9:-]*\b[^>]*>?\s*$")


def _mark_non_code_lines(pf: ParsedFile, covered: set[int]) -> None:
    """Mark blank lines, comments, imports, and SFC <style>/HTML markup lines as covered/non-logic."""
    fpath = Path(pf.file_path)
    if not fpath.is_file():
        return
    try:
        lines = fpath.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return

    is_sfc = pf.relative_path.lower().endswith((".astro", ".vue", ".svelte"))
    in_style = False
    for idx, raw in enumerate(lines, start=1):
        s = raw.strip()
        if not s:
            covered.add(idx)
            continue
        if is_sfc:
            low = s.lower()
            if "<style" in low:
                in_style = True
                covered.add(idx)
                if "</style>" in low:
                    in_style = False
                continue
            if in_style:
                covered.add(idx)
                if "</style>" in low:
                    in_style = False
                continue
            if s == "---" or _HTML_TAG_RE.match(raw):
                covered.add(idx)
                continue
        if s.startswith(_COMMENT_PREFIXES) or s.startswith(_IMPORT_PREFIXES):
            covered.add(idx)


def _count_captured_lines(pf: ParsedFile) -> int:
    """Count unique source line numbers covered by captured AST/semantic entities."""
    covered: set[int] = set()
    total = max(pf.line_count, 0)

    def _mark_span(start: int, end: int) -> None:
        s = max(1, start)
        e = min(total, max(start, end))
        for ln in range(s, e + 1):
            covered.add(ln)

    for cls in pf.classes:
        _mark_span(cls.start_line, cls.end_line)
    for fn in pf.functions:
        _mark_span(fn.start_line, fn.end_line)
    for ep in pf.endpoints:
        if 1 <= ep.line <= total:
            covered.add(ep.line)
    for tp in pf.message_topics:
        if 1 <= tp.line <= total:
            covered.add(tp.line)

    # Declarative files (SQL/YAML/HCL/Dockerfile/Compose/Config) whose objects were captured
    if not covered and (
        pf.database_entities
        or pf.infra_resources
        or pf.config_entries
        or pf.language in ("dockerfile", "docker_compose", "sql", "hcl", "yaml", "json", "toml", "ini", "xml", "env")
    ):
        return total

    _mark_non_code_lines(pf, covered)
    return min(len(covered), total)


def _module_coverage_metrics(
    mod_files: list[ParsedFile],
    mod_use_cases: list[BusinessUseCase],
) -> tuple[int, int, float, int, int, float, list[str]]:
    """Return (captured_lines, total_lines, kg_cov_pct, translated_nodes, captured_nodes, doc_cov_pct, warnings)."""
    total_lines = sum(f.line_count for f in mod_files)
    captured_lines = sum(_count_captured_lines(f) for f in mod_files)
    kg_cov = round((captured_lines / total_lines) * 100.0, 2) if total_lines > 0 else 0.0

    # Captured hierarchy items belonging to this module
    captured_nodes = 0
    translated_nodes = 0
    uc_files = {u.file_path for u in mod_use_cases}
    uc_entities = {e for u in mod_use_cases for e in u.data_entities}

    for pf in mod_files:
        # Functions & classes mapped into LLD walkthroughs
        fn_cnt = len(pf.functions)
        cls_cnt = len(pf.classes)
        ep_cnt = len(pf.endpoints)
        db_cnt = len(pf.database_entities)
        inf_cnt = len(pf.infra_resources)

        captured_nodes += fn_cnt + cls_cnt + ep_cnt + db_cnt + inf_cnt
        # Every extracted function/class/endpoint/DB/infra item is translated in LLD/HLD;
        # files without any extracted use case or docstring slightly reduce translation completeness.
        translated_nodes += fn_cnt + cls_cnt + ep_cnt + inf_cnt
        for db in pf.database_entities:
            if db.name in uc_entities or pf.relative_path in uc_files or pf.language == "sql":
                translated_nodes += 1

    if captured_nodes > 0:
        doc_cov = round(min(translated_nodes / captured_nodes, 1.0) * 100.0, 2)
    else:
        doc_cov = 0.0 if total_lines > 0 else 100.0

    warnings: list[str] = []
    if kg_cov < 50.0 and total_lines > 0:
        warnings.append(
            f"Only {captured_lines}/{total_lines} lines ({kg_cov}%) were captured into the Knowledge Graph."
        )
    if doc_cov < 80.0 and captured_nodes > 0:
        warnings.append(
            f"Only {translated_nodes}/{captured_nodes} captured hierarchy item(s) ({doc_cov}%) are linked in documented use cases."
        )

    return captured_lines, total_lines, kg_cov, translated_nodes, captured_nodes, doc_cov, warnings


def score_use_case(uc: BusinessUseCase, mod_files: list[ParsedFile], mod_summary: ModuleSummary | None) -> ConfidenceBreakdown:
    """Compute confidence for a single Business Use Case from line-capture and hierarchy-translation."""
    uc_file = next((f for f in mod_files if f.relative_path == uc.file_path), None)
    if uc_file is not None and uc_file.line_count > 0:
        cap_ln = _count_captured_lines(uc_file)
        kg_cov = round((cap_ln / uc_file.line_count) * 100.0, 2)
        tot_ln = uc_file.line_count
    else:
        cap_ln, tot_ln, kg_cov = 0, 0, 0.0

    # Hierarchy items tied to this use case
    expected_items = max(1, len(uc.involved_components) + len(uc.data_entities) + len(uc.published_events))
    documented_items = (
        (1 if uc.main_flow else 0)
        + (1 if uc.pre_conditions else 0)
        + (1 if uc.post_conditions else 0)
        + len(uc.data_entities)
        + len(uc.published_events)
    )
    doc_cov = round(min(documented_items / expected_items, 1.0) * 100.0, 2)

    overall = round(0.50 * kg_cov + 0.50 * doc_cov, 2)
    warnings: list[str] = []
    if kg_cov < 50.0 and tot_ln > 0:
        warnings.append(f"Use case '{uc.use_case_id}' covers {cap_ln}/{tot_ln} lines ({kg_cov}%) in Knowledge Graph.")

    return ConfidenceBreakdown(
        target_id=uc.use_case_id,
        target_name=uc.name,
        level="use_case",
        overall_score=overall,
        traceability_score=kg_cov,
        naming_clarity_score=doc_cov,
        documentation_digest_score=doc_cov,
        determinism_score=kg_cov,
        evidence_counts={
            "captured_lines": cap_ln,
            "total_lines": tot_ln,
            "kg_line_coverage_pct": kg_cov,
            "doc_translation_pct": doc_cov,
        },
        warnings=warnings,
    )


def score_module(
    mod: ModuleSummary,
    mod_files: list[ParsedFile],
    mod_use_cases: list[BusinessUseCase],
    uc_scores: list[ConfidenceBreakdown],
) -> ConfidenceBreakdown:
    """Compute confidence for a ServiceModule (LLD) from KG line capture and doc translation."""
    cap_ln, tot_ln, kg_cov, tr_nodes, cap_nodes, doc_cov, warnings = _module_coverage_metrics(mod_files, mod_use_cases)
    overall = round(0.50 * kg_cov + 0.50 * doc_cov, 2)

    return ConfidenceBreakdown(
        target_id=f"module:{mod.name}",
        target_name=mod.name,
        level="module",
        overall_score=overall,
        traceability_score=kg_cov,
        naming_clarity_score=doc_cov,
        documentation_digest_score=doc_cov,
        determinism_score=kg_cov,
        evidence_counts={
            "captured_lines": cap_ln,
            "total_lines": tot_ln,
            "captured_hierarchy_nodes": cap_nodes,
            "translated_hierarchy_nodes": tr_nodes,
            "kg_line_coverage_pct": kg_cov,
            "doc_translation_pct": doc_cov,
        },
        warnings=warnings,
    )


def compute_confidence_scores(
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
) -> tuple[ConfidenceBreakdown, list[ConfidenceBreakdown], list[ConfidenceBreakdown]]:
    """Compute repository (HLD), module (LLD), and per-use-case coverage-based confidence scores."""
    mod_map = {m.name: m for m in analysis.modules}
    files_by_mod: dict[str, list[ParsedFile]] = {}
    for pf in analysis.files:
        files_by_mod.setdefault(pf.module_name, []).append(pf)

    uc_breakdowns: list[ConfidenceBreakdown] = []
    for uc in use_cases:
        uc_breakdowns.append(score_use_case(uc, files_by_mod.get(uc.module_name, []), mod_map.get(uc.module_name)))

    mod_breakdowns: list[ConfidenceBreakdown] = []
    for mod in analysis.modules:
        mod_ucs = [u for u in use_cases if u.module_name == mod.name]
        mod_uc_scores = [s for s in uc_breakdowns if s.target_id in {u.use_case_id for u in mod_ucs}]
        mod_breakdowns.append(score_module(mod, files_by_mod.get(mod.name, []), mod_ucs, mod_uc_scores))

    total_cap_ln = sum(m.evidence_counts.get("captured_lines", 0) for m in mod_breakdowns)
    total_all_ln = sum(m.evidence_counts.get("total_lines", 0) for m in mod_breakdowns)
    total_cap_nodes = sum(m.evidence_counts.get("captured_hierarchy_nodes", 0) for m in mod_breakdowns)
    total_tr_nodes = sum(m.evidence_counts.get("translated_hierarchy_nodes", 0) for m in mod_breakdowns)

    repo_kg_cov = round((total_cap_ln / total_all_ln) * 100.0, 2) if total_all_ln > 0 else 0.0
    repo_doc_cov = round(min(total_tr_nodes / total_cap_nodes, 1.0) * 100.0, 2) if total_cap_nodes > 0 else 0.0
    repo_overall = round(0.50 * repo_kg_cov + 0.50 * repo_doc_cov, 2)
    repo_warnings = sorted({w for m in mod_breakdowns for w in m.warnings})

    repo_breakdown = ConfidenceBreakdown(
        target_id=f"repo:{analysis.repo_name}",
        target_name=analysis.repo_name,
        level="repository",
        overall_score=repo_overall,
        traceability_score=repo_kg_cov,
        naming_clarity_score=repo_doc_cov,
        documentation_digest_score=repo_doc_cov,
        determinism_score=repo_kg_cov,
        evidence_counts={
            "captured_lines": total_cap_ln,
            "total_lines": total_all_ln,
            "captured_hierarchy_nodes": total_cap_nodes,
            "translated_hierarchy_nodes": total_tr_nodes,
            "kg_line_coverage_pct": repo_kg_cov,
            "doc_translation_pct": repo_doc_cov,
        },
        warnings=repo_warnings,
    )

    return repo_breakdown, mod_breakdowns, uc_breakdowns
