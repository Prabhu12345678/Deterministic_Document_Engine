"""Deterministic Business Rule Lifting, Domain Glossary Overlay, State Machines & Journey Stitching."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Any

import yaml

from doc_engine.models import (
    BusinessRule,
    BusinessUseCase,
    RepositoryAnalysis,
    StateTransition,
)

# SQL state transition pattern: UPDATE orders SET status = 'ARCHIVED' WHERE status = 'SETTLED';
SQL_STATE_RE = re.compile(
    r"UPDATE\s+([a-zA-Z0-9_]+)\s+SET\s+(?:status|state)\s*=\s*'([^']+)'(?:\s+WHERE\s+(?:status|state)\s*=\s*'([^']+)')?",
    re.IGNORECASE,
)

# Guard clause + error message patterns across Python, Java, C#, JS/TS, Go
# Matches double-quoted or single-quoted messages cleanly without truncating on apostrophes
IF_ERROR_RE = re.compile(
    r"""if\s*\(?\s*(?P<cond>[^:{\n]{3,100}?)\s*\)?\s*(?:\{|:)\s*(?:\n\s*)?(?:raise|throw|return)\s+(?:new\s+)?[A-Za-z0-9_.]*\s*\(\s*(?:status_code\s*=\s*\d+\s*,\s*detail\s*=\s*)?(?:"(?P<dmsg>[^"]{3,140})"|'(?P<smsg>[^']{3,140})')""",
    re.MULTILINE,
)

# Literal URL / path calls for cross-service stitching
HTTP_PATH_CALL_RE = re.compile(
    r"""(?:fetch|axios\.(?:get|post|put|delete)|http\.(?:Get|Post))\s*\(\s*['"](?P<url>[^'"]+)['"]""",
    re.IGNORECASE,
)

# Event publish with literal topic name
EVENT_PUBLISH_RE = re.compile(
    r"""(?:send|publish|emit)\s*\(\s*['"](?P<topic>[a-zA-Z0-9_.-]+)['"]""",
    re.IGNORECASE,
)

# Pydantic Field constraint extraction
PYDANTIC_FIELD_RE = re.compile(
    r"""(?P<field>[a-zA-Z_][a-zA-Z0-9_]*)\s*:\s*(?P<type>[a-zA-Z0-9_]+)\s*=\s*Field\s*\([^)]*(?P<constraint>(?:gt|ge|lt|le|min_length|max_length)\s*=\s*[^,)]+)"""
)


def load_domain_glossary(repo_path: str | Path) -> dict[str, Any]:
    """Load optional repo-local domain_glossary.yaml for deterministic business terminology."""
    glossary_path = Path(repo_path) / "domain_glossary.yaml"
    if not glossary_path.is_file():
        return {"terms": {}, "actors": {}, "capabilities": {}}
    try:
        data = yaml.safe_load(glossary_path.read_text(encoding="utf-8", errors="replace")) or {}
        return {
            "terms": dict(data.get("terms") or {}),
            "actors": dict(data.get("actors") or {}),
            "capabilities": dict(data.get("capabilities") or {}),
        }
    except Exception:
        return {"terms": {}, "actors": {}, "capabilities": {}}


def _cond_to_english(cond: str) -> str:
    """Deterministically translate comparison predicates into clean readable English."""
    c = cond.strip()
    c = re.sub(r"\s*!==\s*(?:null|undefined|void\s+0)\b", " is present", c)
    c = re.sub(r"\s*===\s*(?:null|undefined|void\s+0)\b", " is missing", c)
    c = re.sub(r"\s*!=\s*(?:null|undefined)\b", " is present", c)
    c = re.sub(r"\s*==\s*(?:null|undefined)\b", " is missing", c)
    c = re.sub(r"\s+is\s+not\s+None\b", " is present", c)
    c = re.sub(r"\s+is\s+None\b", " is missing", c)
    c = re.sub(r"\s*<=\s*0\b", " is zero or negative", c)
    c = re.sub(r"\s*<\s*0\b", " is negative", c)
    c = re.sub(r"\s*>=\s*(\d+)\b", r" is at least \1", c)
    c = re.sub(r"\s*>\s*(\d+)\b", r" exceeds \1", c)
    c = re.sub(r"\s*===\s*0\b|\s*==\s*0\b", " is zero", c)
    c = re.sub(r"\s+in\s+\(([^)]+)\)", r" is one of [\1]", c)
    return c


def lift_business_rules(
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
) -> list[BusinessRule]:
    """Extract deterministic BusinessRules with plain-English statements & error messages."""
    rules: list[BusinessRule] = []
    rule_idx = 1
    uc_by_file: dict[str, list[BusinessUseCase]] = {}
    for uc in use_cases:
        uc_by_file.setdefault(uc.file_path, []).append(uc)

    for pf in analysis.files:
        if pf.language in ("dockerfile", "docker_compose", "yaml", "hcl", "bash", "powershell"):
            continue
        try:
            text = Path(pf.file_path).read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue

        file_ucs = uc_by_file.get(pf.relative_path, [])
        default_uc = file_ucs[0] if file_ucs else None

        # 1. Guard clause -> Reject / throw rules with exact error message
        for m in IF_ERROR_RE.finditer(text):
            line_no = text[: m.start()].count("\n") + 1
            cond = m.group("cond").strip()
            msg = (m.group("dmsg") or m.group("smsg") or "").strip()
            plain = f"Reject request when {_cond_to_english(cond)} — Error: \"{msg}\"."
            rule_type = "threshold" if re.search(r"[<>]=?|\d+", cond) else "validation"
            br = BusinessRule(
                rule_id=f"BR-{rule_idx:03d}",
                use_case_id=default_uc.use_case_id if default_uc else "",
                module_name=pf.module_name,
                source_file=pf.relative_path,
                line=line_no,
                condition=cond,
                outcome_message=msg,
                plain_english=plain,
                rule_type=rule_type,
            )
            rules.append(br)
            if default_uc is not None:
                default_uc.business_rules.append(br)
            rule_idx += 1

        # 2. Pydantic / Schema field constraints
        for m in PYDANTIC_FIELD_RE.finditer(text):
            line_no = text[: m.start()].count("\n") + 1
            fld = m.group("field")
            constraint = m.group("constraint").strip()
            plain = f"Input field `{fld}` ({m.group('type')}) must satisfy `{constraint}`."
            br = BusinessRule(
                rule_id=f"BR-{rule_idx:03d}",
                use_case_id=default_uc.use_case_id if default_uc else "",
                module_name=pf.module_name,
                source_file=pf.relative_path,
                line=line_no,
                condition=f"{fld}: {constraint}",
                outcome_message="Schema validation failure (HTTP 422)",
                plain_english=plain,
                rule_type="validation",
            )
            rules.append(br)
            if default_uc is not None:
                default_uc.business_rules.append(br)
            rule_idx += 1

    return rules


def extract_state_transitions(analysis: RepositoryAnalysis) -> list[StateTransition]:
    """Deterministically extract entity lifecycle state transitions from SQL and code."""
    transitions: list[StateTransition] = []
    seen: set[tuple[str, str, str]] = set()

    for pf in analysis.files:
        try:
            text = Path(pf.file_path).read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue

        for m in SQL_STATE_RE.finditer(text):
            entity = m.group(1)
            to_state = m.group(2).upper()
            from_state = (m.group(3) or "ANY").upper()
            key = (entity, from_state, to_state)
            if key not in seen:
                seen.add(key)
                transitions.append(
                    StateTransition(
                        entity_name=entity,
                        from_state=from_state,
                        to_state=to_state,
                        trigger=f"SQL UPDATE in {pf.relative_path}",
                        source_file=pf.relative_path,
                    )
                )

    return transitions


def stitch_cross_service_journeys(
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
) -> dict[str, list[str]]:
    """Resolve UI->API, API->API, and Event Producer->Consumer chains deterministically."""
    # Map endpoint path suffix -> (module_name, method, path)
    endpoint_lookup: dict[str, tuple[str, str, str]] = {}
    consumer_lookup: dict[str, tuple[str, str]] = {}
    for pf in analysis.files:
        for ep in pf.endpoints:
            endpoint_lookup[ep.path] = (pf.module_name, ep.method, ep.path)
        for tp in pf.message_topics:
            if tp.direction == "consume":
                consumer_lookup[tp.topic] = (pf.module_name, tp.handler_name)

    journeys: dict[str, list[str]] = {}
    for pf in analysis.files:
        try:
            text = Path(pf.file_path).read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue

        linked_hops: list[str] = []
        for m in HTTP_PATH_CALL_RE.finditer(text):
            raw_url = m.group("url")
            for ep_path, (target_mod, method, path) in endpoint_lookup.items():
                if raw_url.endswith(ep_path) and target_mod != pf.module_name:
                    linked_hops.append(f"{pf.module_name} --[HTTP {method} {path}]--> {target_mod}")

        for m in EVENT_PUBLISH_RE.finditer(text):
            topic = m.group("topic")
            if topic in consumer_lookup:
                c_mod, c_handler = consumer_lookup[topic]
                linked_hops.append(f"{pf.module_name} --[EVENT {topic}]--> {c_mod}.{c_handler}()")
            else:
                linked_hops.append(f"{pf.module_name} --[PUBLISH {topic}]--> Broker")

        if linked_hops:
            for uc in use_cases:
                if uc.module_name == pf.module_name:
                    for hop in linked_hops:
                        if hop not in uc.journey_steps:
                            uc.journey_steps.append(hop)
                    journeys[uc.use_case_id] = list(uc.journey_steps)

    return journeys
