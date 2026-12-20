"""LLD View Projection: Grouped API Contracts & End-to-End Traceability Matrix."""

from __future__ import annotations

from dataclasses import dataclass, field

from doc_engine.models import BusinessRule, BusinessUseCase, RepositoryAnalysis


@dataclass
class TraceabilityRow:
    """Single row linking Business Use Case -> Trigger -> Leaf Statement -> Tables -> Rules."""

    use_case_id: str
    use_case_name: str
    module_name: str
    trigger: str
    source_file: str
    call_depth: int
    tables: str
    rule_ids: str
    leaf_outcome: str


@dataclass
class LldProjection:
    """Structured developer-focused LLD view model."""

    api_contracts_by_module: dict[str, list[dict[str, str]]] = field(default_factory=dict)
    traceability_matrix: list[TraceabilityRow] = field(default_factory=list)


def build_lld_projection(
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    business_rules: list[BusinessRule],
) -> LldProjection:
    """Build grouped API contract tables and the full end-to-end traceability matrix."""
    api_by_mod: dict[str, list[dict[str, str]]] = {}
    for pf in analysis.files:
        for ep in pf.endpoints:
            api_by_mod.setdefault(pf.module_name, []).append(
                {
                    "method": ep.method,
                    "path": ep.path,
                    "handler": ep.handler_name,
                    "framework": ep.framework or pf.language,
                    "source": f"{pf.relative_path}:{ep.line}",
                }
            )
    for mod in api_by_mod:
        api_by_mod[mod].sort(key=lambda r: (r["path"], r["method"]))

    rules_by_uc: dict[str, list[str]] = {}
    for br in business_rules:
        if br.use_case_id:
            rules_by_uc.setdefault(br.use_case_id, []).append(br.rule_id)

    matrix: list[TraceabilityRow] = []
    for uc in use_cases:
        depth = max((s.depth for s in uc.call_trace), default=0)
        tables = ", ".join(sorted(set(uc.data_entities))[:5]) or "-"
        rids = ", ".join(rules_by_uc.get(uc.use_case_id, [])[:5]) or "-"
        leaf = uc.leaf_statements[0][:100] if uc.leaf_statements else (uc.post_conditions[0][:100] if uc.post_conditions else "-")
        matrix.append(
            TraceabilityRow(
                use_case_id=uc.use_case_id,
                use_case_name=uc.name,
                module_name=uc.module_name,
                trigger=uc.trigger_signature,
                source_file=uc.file_path,
                call_depth=depth,
                tables=tables,
                rule_ids=rids,
                leaf_outcome=leaf,
            )
        )

    return LldProjection(
        api_contracts_by_module=api_by_mod,
        traceability_matrix=matrix,
    )
