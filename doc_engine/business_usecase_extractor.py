"""Framework Stereotype & Deterministic Business Use-Case Extractor."""

from __future__ import annotations

import re
from pathlib import Path

from doc_engine.models import (
    BusinessUseCase,
    CallTraceStep,
    EndpointInfo,
    FunctionInfo,
    MessageTopicInfo,
    ParsedFile,
    RepositoryAnalysis,
)

AUTH_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("SpringSecurity", re.compile(r"@PreAuthorize\s*\(\s*['\"]([^'\"]+)['\"]")),
    ("DotNetAuthorize", re.compile(r"\[Authorize(?:\s*\(\s*Roles\s*=\s*['\"]([^'\"]+)['\"]\s*\))?\]")),
    ("FastAPIDepends", re.compile(r"Depends\s*\(\s*(get_current_user|require_[a-zA-Z0-9_]+|verify_jwt)\s*\)")),
    ("JWTMiddleware", re.compile(r"\b(AuthMiddleware|JWTAuth|BearerAuth|requireAuth)\b")),
]

VALIDATION_PATTERNS: list[re.Pattern[str]] = [
    re.compile(r"@Valid\b"),
    re.compile(r"\bField\s*\([^)]+\)"),
    re.compile(r"\bFluentValidation\b|\bAbstractValidator\b"),
    re.compile(r"\[Required\]|\[Range\(|\[StringLength\("),
]


_METHOD_VERBS = {
    "GET": "Get / List",
    "POST": "Create / Submit",
    "PUT": "Update",
    "PATCH": "Modify",
    "DELETE": "Delete",
    "FETCH": "Handle",
}


def _humanize_endpoint_name(ep: EndpointInfo) -> str:
    """Derive a descriptive business use-case name from HTTP method + route when handler is generic."""
    h = (ep.handler_name or "").strip()
    is_generic = h.upper() in ("GET", "POST", "PUT", "DELETE", "PATCH", "FETCH", "HEAD", "OPTIONS") or h.startswith("handler_L")
    if not is_generic:
        return _humanize_name(h)
    verb = _METHOD_VERBS.get(ep.method.upper(), ep.method.title())
    parts = [p for p in ep.path.split("/") if p and p.lower() not in ("api", "index", "v1", "v2", "v3")]
    cleaned_parts: list[str] = []
    for p in parts:
        if p.startswith(":") or (p.startswith("[") and p.endswith("]")) or (p.startswith("{") and p.endswith("}")):
            cleaned_parts.append("By " + _humanize_name(p.strip(":[]{}")))
        else:
            cleaned_parts.append(_humanize_name(p))
    resource = " ".join(cleaned_parts) or "Root Resource"
    return f"{verb} {resource}".strip()


def _humanize_name(raw: str) -> str:
    """Convert snake_case or camelCase identifier into readable Title Case."""
    spaced = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", raw)
    spaced = spaced.replace("_", " ").replace("-", " ").strip()
    return " ".join(w.capitalize() for w in spaced.split()) or "Unnamed Operation"


def _build_function_index(analysis: RepositoryAnalysis) -> dict[str, tuple[ParsedFile, FunctionInfo]]:
    """Index functions by file, module, qualified name, and short name for deterministic call tracing."""
    idx: dict[str, tuple[ParsedFile, FunctionInfo]] = {}
    for pf in analysis.files:
        for fn in pf.functions:
            idx[f"{pf.relative_path}:{fn.name}"] = (pf, fn)
            idx[f"{pf.module_name}:{fn.name}"] = (pf, fn)
            idx[fn.qualified_name] = (pf, fn)
            idx.setdefault(fn.name, (pf, fn))
    return idx


def _infer_business_role(pf: ParsedFile, fn: FunctionInfo) -> str:
    """Classify a function's architectural/business layer role deterministically."""
    if "API_Controller" in pf.stereotypes or pf.endpoints:
        return "Controller / API Layer"
    if "UI_Component" in pf.stereotypes:
        return "UI / Presentation Layer"
    if "ORM_Entity" in pf.stereotypes or "Database_Object" in pf.stereotypes or any(
        fn.name.lower().startswith(p) for p in ("find", "save", "insert", "update", "delete", "query", "get_")
    ):
        return "Data Access / Repository Layer"
    if "Background_Worker" in pf.stereotypes or pf.message_topics:
        return "Async Worker / Consumer Layer"
    if "Service_Layer" in pf.stereotypes:
        return "Business Service Layer"
    return "Application / Domain Logic"


def _trace_callees_with_depth(
    start_pf: ParsedFile,
    start_fn: FunctionInfo,
    fn_index: dict[str, tuple[ParsedFile, FunctionInfo]],
    max_depth: int = 25,
    max_steps: int = 60,
) -> tuple[list[tuple[ParsedFile, FunctionInfo]], list[CallTraceStep], list[str]]:
    """Traverse the full ordered call graph (cycle-safe) down to leaf statements."""
    visited: set[str] = {f"{start_pf.relative_path}:{start_fn.name}:{start_fn.start_line}"}
    trail: list[tuple[ParsedFile, FunctionInfo]] = []
    call_trace: list[CallTraceStep] = []
    leaf_statements: list[str] = []

    def _collect_leaves(pf: ParsedFile, fn: FunctionInfo) -> list[str]:
        leaves: list[str] = []
        for stmt in fn.statements:
            if stmt.kind in ("state_mutation", "db_query", "http_call", "event_publish", "validation", "throw", "return"):
                leaves.append(f"`{fn.qualified_name}` L{stmt.line} [{stmt.kind}]: {stmt.summary}")
        if not leaves and fn.statements:
            last = fn.statements[-1]
            leaves.append(f"`{fn.qualified_name}` L{last.line} [{last.kind}]: {last.summary}")
        return leaves

    def _dfs(pf: ParsedFile, fn: FunctionInfo, depth: int, called_from: str) -> None:
        if depth > max_depth or len(call_trace) >= max_steps:
            return
        ordered = fn.ordered_calls or fn.calls
        resolved_children: list[tuple[ParsedFile, FunctionInfo]] = []
        seen_child_uids: set[str] = set()
        for call_expr in ordered:
            short = call_expr.split(".")[-1]
            target = (
                fn_index.get(f"{pf.relative_path}:{short}")
                or fn_index.get(f"{pf.module_name}:{short}")
                or fn_index.get(short)
            )
            if target is None:
                continue
            t_pf, t_fn = target
            uid = f"{t_pf.relative_path}:{t_fn.name}:{t_fn.start_line}"
            if uid in visited or uid in seen_child_uids:
                continue
            seen_child_uids.add(uid)
            resolved_children.append((t_pf, t_fn))

        is_leaf = len(resolved_children) == 0
        call_trace.append(
            CallTraceStep(
                depth=depth,
                function_name=fn.name,
                qualified_name=fn.qualified_name,
                file_path=pf.relative_path,
                module_name=pf.module_name,
                start_line=fn.start_line,
                end_line=fn.end_line,
                business_role=_infer_business_role(pf, fn),
                statements=list(fn.statements),
                called_from=called_from,
                is_leaf=is_leaf,
            )
        )
        if is_leaf:
            leaf_statements.extend(_collect_leaves(pf, fn))
        else:
            # Also capture critical side-effect/guard statements in intermediate nodes
            for stmt in fn.statements:
                if stmt.kind in ("validation", "state_mutation", "db_query", "http_call", "event_publish"):
                    leaf_statements.append(f"`{fn.qualified_name}` L{stmt.line} [{stmt.kind}]: {stmt.summary}")

        for t_pf, t_fn in resolved_children:
            uid = f"{t_pf.relative_path}:{t_fn.name}:{t_fn.start_line}"
            visited.add(uid)
            trail.append((t_pf, t_fn))
            _dfs(t_pf, t_fn, depth + 1, fn.qualified_name)

    _dfs(start_pf, start_fn, 0, "Trigger")
    # Deduplicate leaf statements while preserving execution order
    seen_leaf: set[str] = set()
    ordered_leaves: list[str] = []
    for ls in leaf_statements:
        if ls not in seen_leaf:
            seen_leaf.add(ls)
            ordered_leaves.append(ls)
    return trail, call_trace, ordered_leaves[:40]


def _extract_actors(fn: FunctionInfo | None, file_text: str) -> list[str]:
    """Extract caller/actor roles from security annotations and middleware."""
    actors: set[str] = set()
    search_blob = " ".join(fn.decorators) if fn else ""
    if fn and fn.parameters:
        search_blob += " " + " ".join(p.name for p in fn.parameters)
    combined = search_blob + "\n" + file_text[:4000]

    for label, pat in AUTH_PATTERNS:
        for m in pat.finditer(search_blob):
            role = m.group(1) if m.lastindex and m.group(1) else label
            actors.add(f"Authenticated Actor ({role})")
        if not actors:
            for m in pat.finditer(combined):
                role = m.group(1) if m.lastindex and m.group(1) else label
                actors.add(f"Authenticated Actor ({role})")

    if not actors:
        actors.add("External Client / System Caller")
    return sorted(actors)


def _trace_callees(
    start_fn: FunctionInfo,
    module_name: str,
    fn_index: dict[str, tuple[ParsedFile, FunctionInfo]],
    max_depth: int = 25,
) -> list[tuple[ParsedFile, FunctionInfo]]:
    """Deterministically traverse callees up to max_depth within/across modules."""
    visited: set[str] = set()
    trail: list[tuple[ParsedFile, FunctionInfo]] = []

    def _dfs(fn: FunctionInfo, mod: str, depth: int) -> None:
        if depth > max_depth or len(trail) >= 60:
            return
        for call_expr in (fn.ordered_calls or fn.calls):
            short = call_expr.split(".")[-1]
            key_mod = f"{mod}:{short}"
            target = fn_index.get(key_mod) or fn_index.get(short)
            if target is None:
                continue
            t_pf, t_fn = target
            uid = f"{t_pf.relative_path}:{t_fn.name}:{t_fn.start_line}"
            if uid in visited:
                continue
            visited.add(uid)
            trail.append((t_pf, t_fn))
            _dfs(t_fn, t_pf.module_name, depth + 1)

    _dfs(start_fn, module_name, 1)
    return trail


def _extract_from_function_trail(
    entry_pf: ParsedFile,
    entry_fn: FunctionInfo | None,
    trail: list[tuple[ParsedFile, FunctionInfo]],
) -> tuple[list[str], list[str], list[str], list[str], list[str], list[str], list[str], bool, int, int]:
    """Assemble pre-conditions, main/alt flows, post-conditions, entities, and metrics."""
    all_fns = ([entry_fn] if entry_fn else []) + [fn for _, fn in trail]
    all_pfs = [entry_pf] + [pf for pf, _ in trail]

    pre_conditions: list[str] = []
    main_flow: list[str] = []
    alt_flows: list[str] = []
    post_conditions: list[str] = []
    components: set[str] = {entry_pf.module_name}
    entities: set[str] = set()
    outbound: set[str] = set()
    events: set[str] = set()
    dyn_count = 0
    max_cc = 1

    for pf in all_pfs:
        components.add(pf.module_name)
        for db in pf.database_entities:
            entities.add(db.name)

    for fn in all_fns:
        if fn is None:
            continue
        max_cc = max(max_cc, fn.cyclomatic_complexity)
        dyn_count += len(fn.dynamic_constructs)
        for dec in fn.decorators:
            if any(p.search(dec) for p in VALIDATION_PATTERNS):
                pre_conditions.append(f"Input validation enforced via {dec}")
        for p in fn.parameters:
            if any(pat.search(p.name) for pat in VALIDATION_PATTERNS):
                pre_conditions.append(f"Schema/field constraint on parameter: {p.name}")
        for gc in fn.guard_clauses:
            pre_conditions.append(f"Guard rule in {fn.name}: {gc}")
        main_flow.append(f"Execute `{fn.qualified_name}` (CC={fn.cyclomatic_complexity})")
        for cond in fn.conditionals[:4]:
            alt_flows.append(f"Branch in `{fn.name}`: {cond}")
        for exc in fn.exception_handlers[:4]:
            alt_flows.append(f"Exception handling in `{fn.name}`: {exc}")
        for mut in fn.state_mutations:
            post_conditions.append(f"State mutation via `{mut}` in `{fn.name}`")
        for out in fn.outbound_calls:
            outbound.add(out)
            post_conditions.append(f"Outbound API call `{out}` from `{fn.name}`")
        for ev in fn.published_events:
            events.add(ev)
            post_conditions.append(f"Domain event published via `{ev}` in `{fn.name}`")

    if not pre_conditions:
        pre_conditions.append("Caller reaches entry trigger with valid payload/context")
    if not alt_flows:
        alt_flows.append("Standard error propagation on invalid input or downstream failure")
    if not post_conditions:
        post_conditions.append("Returns deterministic response to caller")

    trace_complete = bool(
        any(fn.state_mutations or fn.outbound_calls or fn.published_events for fn in all_fns if fn)
        or entities
        or outbound
        or events
    )

    return (
        sorted(set(pre_conditions)),
        main_flow,
        alt_flows,
        sorted(set(post_conditions)),
        sorted(components),
        sorted(entities),
        sorted(outbound),
        trace_complete,
        dyn_count,
        max_cc,
    )


def extract_business_use_cases(analysis: RepositoryAnalysis) -> list[BusinessUseCase]:
    """Deterministically extract all implemented business use cases from triggers."""
    use_cases: list[BusinessUseCase] = []
    fn_index = _build_function_index(analysis)
    uc_counter = 1

    for pf in analysis.files:
        file_text = ""
        try:
            file_text = Path(pf.file_path).read_text(encoding="utf-8", errors="replace")
        except Exception:
            pass

        fn_by_name = {fn.name: fn for fn in pf.functions}

        # 1. HTTP API Endpoints
        for ep in pf.endpoints:
            entry_fn = fn_by_name.get(ep.handler_name)
            if entry_fn:
                trail, ctrace, leaves = _trace_callees_with_depth(pf, entry_fn, fn_index)
            else:
                trail, ctrace, leaves = [], [], []
            (
                pre,
                main,
                alt,
                post,
                comps,
                ents,
                out,
                trace_ok,
                dyn_cnt,
                max_cc,
            ) = _extract_from_function_trail(pf, entry_fn, trail)
            events = sorted({ev for fn in ([entry_fn] + [f for _, f in trail]) if fn for ev in fn.published_events})
            use_cases.append(
                BusinessUseCase(
                    use_case_id=f"UC-{uc_counter:03d}",
                    name=_humanize_endpoint_name(ep),
                    module_name=pf.module_name,
                    trigger_type="HTTP_API",
                    trigger_signature=f"{ep.method} {ep.path}",
                    entry_point=ep.handler_name,
                    file_path=pf.relative_path,
                    actors=_extract_actors(entry_fn, file_text),
                    pre_conditions=pre,
                    main_flow=main,
                    alternate_flows=alt,
                    post_conditions=post,
                    involved_components=comps,
                    data_entities=ents,
                    outbound_dependencies=out,
                    published_events=events,
                    call_trace=ctrace,
                    leaf_statements=leaves,
                    trace_complete=trace_ok or bool(leaves),
                    dynamic_construct_count=dyn_cnt,
                    max_complexity=max_cc,
                )
            )
            uc_counter += 1

        # 2. Message Consumers / Background Workers
        for topic in pf.message_topics:
            entry_fn = fn_by_name.get(topic.handler_name)
            if entry_fn:
                trail, ctrace, leaves = _trace_callees_with_depth(pf, entry_fn, fn_index)
            else:
                trail, ctrace, leaves = [], [], []
            (
                pre,
                main,
                alt,
                post,
                comps,
                ents,
                out,
                trace_ok,
                dyn_cnt,
                max_cc,
            ) = _extract_from_function_trail(pf, entry_fn, trail)
            events = sorted({ev for fn in ([entry_fn] + [f for _, f in trail]) if fn for ev in fn.published_events})
            use_cases.append(
                BusinessUseCase(
                    use_case_id=f"UC-{uc_counter:03d}",
                    name=f"Process {_humanize_name(topic.topic)}",
                    module_name=pf.module_name,
                    trigger_type="Message_Consumer",
                    trigger_signature=f"{topic.broker_type.upper()} topic `{topic.topic}`",
                    entry_point=topic.handler_name,
                    file_path=pf.relative_path,
                    actors=["Message Broker / Async Producer"],
                    pre_conditions=pre,
                    main_flow=main,
                    alternate_flows=alt,
                    post_conditions=post,
                    involved_components=comps,
                    data_entities=ents,
                    outbound_dependencies=out,
                    published_events=events,
                    call_trace=ctrace,
                    leaf_statements=leaves,
                    trace_complete=trace_ok or bool(leaves),
                    dynamic_construct_count=dyn_cnt,
                    max_complexity=max_cc,
                )
            )
            uc_counter += 1

        # 3. UI Components making API calls (React/Next.js/Angular/Astro/Vue/Svelte)
        if "UI_Component" in pf.stereotypes:
            ui_calls = [out for fn in pf.functions for out in fn.outbound_calls]
            if ui_calls or pf.functions:
                main_fn = pf.functions[0] if pf.functions else None
                ui_ctrace: list[CallTraceStep] = []
                ui_leaves: list[str] = []
                if main_fn is not None:
                    _, ui_ctrace, ui_leaves = _trace_callees_with_depth(pf, main_fn, fn_index)
                use_cases.append(
                    BusinessUseCase(
                        use_case_id=f"UC-{uc_counter:03d}",
                        name=f"UI Workflow: {_humanize_name(Path(pf.relative_path).stem)}",
                        module_name=pf.module_name,
                        trigger_type="UI_Action",
                        trigger_signature=f"Frontend Component `{Path(pf.relative_path).name}`",
                        entry_point=main_fn.name if main_fn else Path(pf.relative_path).stem,
                        file_path=pf.relative_path,
                        actors=["End User (Browser)"],
                        pre_conditions=["User session active in Web Portal"],
                        main_flow=[f"Render UI component `{Path(pf.relative_path).name}` and invoke backend APIs"],
                        alternate_flows=["Display validation or network error state on API failure"],
                        post_conditions=[f"Invokes outbound API via `{c}`" for c in sorted(set(ui_calls))] or ["Updates client UI state"],
                        involved_components=[pf.module_name],
                        outbound_dependencies=sorted(set(ui_calls)),
                        call_trace=ui_ctrace,
                        leaf_statements=ui_leaves,
                        trace_complete=bool(ui_calls or ui_leaves),
                        dynamic_construct_count=sum(len(f.dynamic_constructs) for f in pf.functions),
                        max_complexity=pf.max_cyclomatic_complexity,
                    )
                )
                uc_counter += 1

    # 4. Docker ENTRYPOINT / CLI Entrypoints
    for df in analysis.dockerfiles:
        for stage in df.stages:
            if stage.entrypoint or stage.cmd:
                entry = stage.entrypoint or stage.cmd
                mod_name = Path(df.file_path).parts[0] if len(Path(df.file_path).parts) > 1 else "root"
                use_cases.append(
                    BusinessUseCase(
                        use_case_id=f"UC-{uc_counter:03d}",
                        name=f"Container Runtime: {_humanize_name(mod_name)}",
                        module_name=mod_name,
                        trigger_type="Scheduled_Job" if "cron" in entry.lower() else "CLI_Entry",
                        trigger_signature=f"Docker ENTRYPOINT/CMD `{entry[:80]}`",
                        entry_point=entry[:80],
                        file_path=df.file_path,
                        actors=["Container Orchestrator / Runtime"],
                        pre_conditions=[f"Base image `{stage.base_image}` built and healthy"],
                        main_flow=[f"Start container `{mod_name}` with `{entry}`"],
                        alternate_flows=["Container exits non-zero and triggers orchestrator restart policy"],
                        post_conditions=[f"Exposes ports {', '.join(stage.exposed_ports) or 'internal'}"],
                        involved_components=[mod_name],
                        trace_complete=stage.is_pinned,
                    )
                )
                uc_counter += 1

    return use_cases
