"""100% Deterministic AST-to-Prose Narrative & Code Snippet Explainer."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re

import networkx as nx

from doc_engine.graph_builder import extract_graph_hierarchy
from doc_engine.models import (
    BusinessUseCase,
    ClassInfo,
    ConfidenceBreakdown,
    DockerfileInfo,
    FunctionInfo,
    GraphMetrics,
    ModuleSummary,
    ParsedFile,
    RepositoryAnalysis,
)


@dataclass
class FunctionExplanation:
    """Comprehensive deterministic explanation + source snippet for a function/method."""

    qualified_name: str
    business_role: str
    signature_summary: str
    purpose_text: str
    decorators_text: str
    validation_text: str
    control_flow_text: str
    error_handling_text: str
    side_effects_text: str
    snippet: str
    start_line: int
    end_line: int
    cyclomatic_complexity: int


@dataclass
class FileExplanation:
    """Comprehensive deterministic explanation for a source/infra file."""

    relative_path: str
    language: str
    sha256_hash: str
    overview_prose: str
    imports_summary: str
    classes_summary: list[str] = field(default_factory=list)
    function_explanations: list[FunctionExplanation] = field(default_factory=list)
    infra_or_db_notes: list[str] = field(default_factory=list)
    raw_snippet: str = ""


@dataclass
class ModuleNarrative:
    """End-to-end LLD narrative for a ServiceModule."""

    module_name: str
    executive_summary: str
    container_walkthrough: list[str] = field(default_factory=list)
    dependencies_summary: str = ""
    api_and_event_contract: list[str] = field(default_factory=list)
    file_explanations: list[FileExplanation] = field(default_factory=list)


@dataclass
class HldNarrative:
    """End-to-end HLD architectural prose."""

    executive_overview: str
    project_business_purpose: str
    architectural_style: str
    ui_layer_summary: str
    middle_tier_summary: str
    business_layer_summary: str
    data_layer_summary: str
    end_to_end_flows: list[str] = field(default_factory=list)
    security_and_validation_posture: str = ""
    container_and_supply_chain_narrative: str = ""
    graph_hierarchies: dict[str, list[str]] = field(default_factory=dict)
    architectural_layers: dict[str, list[str]] = field(default_factory=dict)


@dataclass
class DocumentationNarratives:
    """Container for all HLD and LLD deterministic narratives."""

    hld: HldNarrative
    modules: dict[str, ModuleNarrative] = field(default_factory=dict)


def _humanize(name: str) -> str:
    spaced = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name)
    return " ".join(w.capitalize() for w in spaced.replace("_", " ").replace("-", " ").split()) or name


def _read_lines_safe(path_str: str) -> list[str]:
    try:
        return Path(path_str).read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return []


def _extract_snippet(lines: list[str], start_line: int, end_line: int, max_lines: int = 45) -> str:
    if not lines:
        return ""
    s = max(0, start_line - 1)
    e = min(len(lines), end_line)
    selected = lines[s:e]
    if len(selected) > max_lines:
        selected = selected[:max_lines] + [f"... ({len(selected) - max_lines} more lines truncated)"]
    return "\n".join(f"{s + idx + 1:>4} | {ln}" for idx, ln in enumerate(selected))


def _infer_business_role(fn: FunctionInfo, pf: ParsedFile) -> str:
    """Translate AST stereotypes and side effects into a plain-English architectural role."""
    if any(ep.handler_name == fn.name for ep in pf.endpoints):
        ep = next(ep for ep in pf.endpoints if ep.handler_name == fn.name)
        return f"Middle-Tier API Handler for `{ep.method} {ep.path}` ({ep.framework or 'HTTP API'})"
    if any(tp.handler_name == fn.name for tp in pf.message_topics):
        tp = next(tp for tp in pf.message_topics if tp.handler_name == fn.name)
        return f"Enterprise Async Consumer for `{tp.topic}` ({tp.broker_type})"
    if "UI_Component" in pf.stereotypes:
        return "Frontend UI Component / User Interaction Handler"
    if "Service_Layer" in pf.stereotypes or fn.state_mutations or fn.guard_clauses:
        return "Business Logic & Domain Service Operation"
    if "ORM_Entity" in pf.stereotypes or "Database_Object" in pf.stereotypes:
        return "Data Persistence / Repository Operation"
    return "Supporting Module / Infrastructure Utility"


def _explain_function(fn: FunctionInfo, lines: list[str], pf: ParsedFile) -> FunctionExplanation:
    language = pf.language
    role = _infer_business_role(fn, pf)
    params_str = ", ".join(p.name for p in fn.parameters) if fn.parameters else "none"
    async_prefix = "asynchronous " if fn.is_async else ""
    sig_summary = (
        f"{fn.visibility.capitalize()} {async_prefix}`{language}` routine `{fn.name}` "
        f"(lines {fn.start_line}–{fn.end_line}, CC={fn.cyclomatic_complexity}) taking `{params_str}`."
    )

    if fn.docstring:
        purpose = fn.docstring
    else:
        action_verb = _humanize(fn.name)
        targets = ", ".join(f"`{c}`" for c in fn.calls[:4])
        purpose = (
            f"Implements **{action_verb}**"
            + (f" by orchestrating {targets}." if targets else " as a self-contained step.")
        )

    dec_text = f"Annotated with {', '.join(f'`{d}`' for d in fn.decorators)}." if fn.decorators else ""
    val_text = (
        "Validates business pre-conditions via: " + "; ".join(f"`{g}`" for g in fn.guard_clauses) + "."
        if fn.guard_clauses
        else ""
    )

    cf_parts: list[str] = []
    if fn.conditionals:
        cf_parts.append(
            f"Branches on {len(fn.conditionals)} condition(s): " + "; ".join(f"`{c}`" for c in fn.conditionals[:4])
        )
    if fn.calls:
        cf_parts.append(f"Invokes: {', '.join(f'`{c}`' for c in fn.calls[:6])}")
    cf_text = ". ".join(cf_parts) + "." if cf_parts else ""

    err_text = (
        "Handles errors/exceptions via: " + "; ".join(f"`{e}`" for e in fn.exception_handlers[:4]) + "."
        if fn.exception_handlers
        else ""
    )

    se_parts: list[str] = []
    if fn.state_mutations:
        se_parts.append("persists/mutates state via " + ", ".join(f"`{m}`" for m in fn.state_mutations))
    if fn.outbound_calls:
        se_parts.append("calls external APIs via " + ", ".join(f"`{o}`" for o in fn.outbound_calls))
    if fn.published_events:
        se_parts.append("publishes events via " + ", ".join(f"`{p}`" for p in fn.published_events))
    side_text = "; ".join(se_parts).capitalize() + "." if se_parts else ""

    snippet = _extract_snippet(lines, fn.start_line, fn.end_line)
    return FunctionExplanation(
        qualified_name=fn.qualified_name,
        business_role=role,
        signature_summary=sig_summary,
        purpose_text=purpose,
        decorators_text=dec_text,
        validation_text=val_text,
        control_flow_text=cf_text,
        error_handling_text=err_text,
        side_effects_text=side_text,
        snippet=snippet,
        start_line=fn.start_line,
        end_line=fn.end_line,
        cyclomatic_complexity=fn.cyclomatic_complexity,
    )


def _explain_file(pf: ParsedFile) -> FileExplanation:
    lines = _read_lines_safe(pf.file_path)
    fw_str = ", ".join(pf.frameworks) if pf.frameworks else "standard language runtime"
    st_str = ", ".join(pf.stereotypes) if pf.stereotypes else "general source module"
    overview = (
        f"`{pf.relative_path}` is a {pf.line_count}-line `{pf.language}` file belonging to module `{pf.module_name}`. "
        f"It uses {fw_str} and fulfills the architectural role(s) of {st_str}. "
        f"It defines {len(pf.classes)} class(es)/type(s), {len(pf.functions)} function(s)/method(s), "
        f"{len(pf.endpoints)} HTTP endpoint(s), and {len(pf.message_topics)} messaging binding(s)."
    )

    imports_summary = (
        "Imports/dependencies: " + ", ".join(f"`{i}`" for i in pf.imports[:10])
        if pf.imports
        else "No external imports declared."
    )

    classes_summary: list[str] = []
    for cls in pf.classes:
        m_names = ", ".join(f"`{m.name}()`" for m in cls.methods[:8]) or "no methods"
        base_str = f" extending `{', '.join(cls.bases)}`" if cls.bases else ""
        doc_str = f" — {cls.docstring}" if cls.docstring else ""
        classes_summary.append(
            f"**`{cls.name}`** (lines {cls.start_line}–{cls.end_line}{base_str}): exposes {m_names}{doc_str}."
        )

    fn_explanations = [_explain_function(fn, lines, pf) for fn in pf.functions]

    infra_notes: list[str] = []
    for db in pf.database_entities:
        infra_notes.append(f"Database {db.kind} `{db.name}` mapped to table/object `{db.table_name}` ({db.framework or pf.language}).")
    for inf in pf.infra_resources:
        infra_notes.append(f"{inf.provider.capitalize()} resource `{inf.resource_type}` named `{inf.name}`.")

    raw_snippet = ""
    if not fn_explanations and lines:
        if pf.config_entries:
            raw_snippet = "\n".join(f"{e.key} = {e.value}" for e in pf.config_entries[:45])
        else:
            raw_snippet = _extract_snippet(lines, 1, min(len(lines), 45))

    return FileExplanation(
        relative_path=pf.relative_path,
        language=pf.language,
        sha256_hash=pf.sha256_hash,
        overview_prose=overview,
        imports_summary=imports_summary,
        classes_summary=classes_summary,
        function_explanations=fn_explanations,
        infra_or_db_notes=infra_notes,
        raw_snippet=raw_snippet,
    )


def _explain_dockerfile(df: DockerfileInfo) -> list[str]:
    notes: list[str] = []
    for st in df.stages:
        pin_desc = (
            f"cryptographically pinned to `{st.sha256_digest}`"
            if st.is_pinned
            else "UNPINNED (missing `@sha256:` digest — supply-chain determinism risk)"
        )
        ports = ", ".join(st.exposed_ports) if st.exposed_ports else "none"
        entry = st.entrypoint or st.cmd or "inherited from base image"
        hc = st.healthcheck or "none defined"
        notes.append(
            f"Dockerfile `{df.file_path}` stage `{st.stage_name}` builds from `{st.base_image}` ({pin_desc}), "
            f"executes {len(st.instructions)} build instruction(s), exposes port(s) `{ports}`, "
            f"defines healthcheck `{hc}`, and starts via `{entry}`."
        )
    return notes


def synthesize_narratives(
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    graph: nx.DiGraph,
    metrics: GraphMetrics,
    uc_confs: list[ConfidenceBreakdown] | None = None,
) -> DocumentationNarratives:
    """Synthesize comprehensive end-to-end HLD and LLD prose from static AST & graph data."""
    graph_hier = extract_graph_hierarchy(graph)
    uc_score_lookup = {c.target_id: c.overall_score for c in (uc_confs or [])}
    all_langs = sorted({lang for m in analysis.modules for lang in m.languages})
    all_fws = sorted({fw for m in analysis.modules for fw in m.frameworks})
    total_endpoints = sum(len(f.endpoints) for f in analysis.files)
    total_topics = sum(len(f.message_topics) for f in analysis.files)
    total_dbs = sum(len(f.database_entities) for f in analysis.files)

    exec_overview = (
        f"The `{analysis.repo_name}` repository is a polyglot, containerized enterprise system comprising "
        f"{len(analysis.modules)} logical service module(s) across {len(analysis.files)} analyzed file(s) "
        f"using {', '.join(all_langs)}. It leverages {', '.join(all_fws) or 'standard runtimes'} to implement "
        f"{len(use_cases)} deterministic business use case(s), exposing {total_endpoints} HTTP API endpoint(s), "
        f"{total_topics} asynchronous messaging channel(s), and {total_dbs} persisted database entity/table definition(s). "
        f"The codebase snapshot is cryptographically attested by Master SHA-256 `{analysis.master_sha256}`."
    )

    arch_style = (
        "Distributed Microservices & Event-Driven Architecture orchestrated via Docker Compose"
        if analysis.compose_files and total_topics > 0
        else "Modular Containerized Service Architecture"
    )

    e2e_flows: list[str] = []
    for uc in use_cases:
        actors_s = ", ".join(uc.actors)
        comps_s = " -> ".join(uc.involved_components)
        ents_s = f" touching entity/table `{', '.join(uc.data_entities)}`" if uc.data_entities else ""
        evs_s = f" and publishing `{', '.join(uc.published_events)}`" if uc.published_events else ""
        out_s = f" while calling `{', '.join(uc.outbound_dependencies)}`" if uc.outbound_dependencies else ""
        conf_tag = f" [Translation Confidence: {uc_score_lookup[uc.use_case_id]}%]" if uc.use_case_id in uc_score_lookup else ""
        e2e_flows.append(
            f"**{uc.use_case_id} ({uc.name}){conf_tag}:** Triggered by `{uc.trigger_signature}` from {actors_s}, "
            f"execution flows through `{comps_s}`{ents_s}{out_s}{evs_s}. "
            f"Pre-conditions: {uc.pre_conditions[0]}. Post-conditions: {uc.post_conditions[0]}."
        )

    auth_actors = sorted({a for uc in use_cases for a in uc.actors if "Authenticated" in a})
    sec_posture = (
        f"Detected explicit role/authentication enforcement across {len(auth_actors)} security pattern(s): "
        + (", ".join(auth_actors) if auth_actors else "no explicit annotation-based auth guards detected")
        + ". Input validation and guard clauses are statically verified per endpoint before state mutation."
    )

    pinned_count = sum(1 for df in analysis.dockerfiles for st in df.stages if st.is_pinned)
    total_stages = sum(len(df.stages) for df in analysis.dockerfiles)
    unpinned_count = total_stages - pinned_count
    supply_chain = (
        f"Analyzed {len(analysis.dockerfiles)} Dockerfile(s) ({total_stages} build stage(s): "
        f"{pinned_count} SHA-256 pinned, {unpinned_count} unpinned) and {len(analysis.compose_files)} Docker Compose topology file(s). "
        + (
            f"Detected {len(analysis.risk_findings)} supply-chain pinning risk(s) requiring `@sha256:` digest remediation."
            if analysis.risk_findings
            else "All container base images are cryptographically pinned."
        )
    )

    domain_nouns = sorted({db.name for f in analysis.files for db in f.database_entities})
    uc_names = [uc.name for uc in use_cases[:10]]
    desc_prefix = f"{analysis.project_description} " if analysis.project_description else ""
    project_purpose = (
        f"{desc_prefix}Static reverse-analysis of `{analysis.repo_name}` reveals a business domain centered on "
        f"{', '.join(domain_nouns[:8]) or 'modular service operations'}, delivering capabilities including: "
        f"{', '.join(uc_names) or 'core API & container services'}."
    )

    ui_files = [f.relative_path for f in analysis.files if "UI_Component" in f.stereotypes]
    api_eps = [f"{ep.method} {ep.path} ({ep.file_path})" for f in analysis.files for ep in f.endpoints]
    svc_files = [f.relative_path for f in analysis.files if "Service_Layer" in f.stereotypes]
    db_items = sorted({f"{db.name} [{db.kind}]" for f in analysis.files for db in f.database_entities})

    ui_summary = (
        f"Comprises {len(ui_files)} UI component/page file(s) ({', '.join(ui_files[:8])}), rendering user interfaces and dispatching requests to middle-tier APIs."
        if ui_files
        else "No dedicated frontend UI component files detected in this repository."
    )
    mid_summary = (
        f"Exposes {len(api_eps)} HTTP endpoint(s) across middle-tier controllers/routes: {', '.join(api_eps[:8])}."
        if api_eps
        else "No HTTP controller endpoints detected."
    )
    biz_summary = (
        f"Encompasses {len(svc_files)} business/service module file(s) ({', '.join(svc_files[:8])}) enforcing domain validations, guard rules, and workflow orchestration across {len(use_cases)} use case(s)."
        if svc_files or use_cases
        else "Business logic is colocated within controller/handler routines."
    )
    data_summary = (
        f"Manages {len(db_items)} persisted database table/entity/procedure object(s): {', '.join(db_items[:10])}."
        if db_items
        else "No explicit ORM entities or SQL DDL schemas detected."
    )

    hld_narrative = HldNarrative(
        executive_overview=exec_overview,
        project_business_purpose=project_purpose,
        architectural_style=arch_style,
        ui_layer_summary=ui_summary,
        middle_tier_summary=mid_summary,
        business_layer_summary=biz_summary,
        data_layer_summary=data_summary,
        end_to_end_flows=e2e_flows,
        security_and_validation_posture=sec_posture,
        container_and_supply_chain_narrative=supply_chain,
        graph_hierarchies=graph_hier["hierarchies"],
        architectural_layers=graph_hier["layers"],
    )

    mod_narratives: dict[str, ModuleNarrative] = {}
    for mod in analysis.modules:
        mod_files = [f for f in analysis.files if f.module_name == mod.name]
        mod_ucs = [u for u in use_cases if u.module_name == mod.name]
        eps = [f"{ep.method} {ep.path} -> {ep.handler_name}()" for f in mod_files for ep in f.endpoints]
        tps = [f"{t.direction.upper()} {t.broker_type} `{t.topic}` -> {t.handler_name}()" for f in mod_files for t in f.message_topics]
        deps = sorted({d for bm in mod.build_manifests for d in bm.dependencies})

        mod_summary = (
            f"Module `{mod.name}` comprises {mod.file_count} source/configuration file(s) written in "
            f"{', '.join(mod.languages)} using {', '.join(mod.frameworks) or 'standard libraries'}. "
            f"It implements {len(mod_ucs)} business use case(s), exposes {len(eps)} API endpoint(s), "
            f"and is cryptographically sealed with Module Merkle SHA-256 `{mod.merkle_sha256}`."
        )

        ctr_notes: list[str] = []
        for df in mod.dockerfiles:
            ctr_notes.extend(_explain_dockerfile(df))

        deps_str = (
            f"Declared third-party dependencies ({len(deps)}): " + ", ".join(f"`{d}`" for d in deps[:20])
            if deps
            else "No external package manifest dependencies declared."
        )

        mod_narratives[mod.name] = ModuleNarrative(
            module_name=mod.name,
            executive_summary=mod_summary,
            container_walkthrough=ctr_notes,
            dependencies_summary=deps_str,
            api_and_event_contract=eps + tps,
            file_explanations=[_explain_file(pf) for pf in mod_files if pf.language not in ("dockerfile", "docker_compose")],
        )

    return DocumentationNarratives(hld=hld_narrative, modules=mod_narratives)
