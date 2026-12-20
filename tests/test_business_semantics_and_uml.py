"""Unit and integration tests for business rule lifting, glossary, state machines, journeys, and UMLs."""

from __future__ import annotations

from pathlib import Path

from doc_engine.business_semantics import (
    extract_state_transitions,
    lift_business_rules,
    load_domain_glossary,
    stitch_cross_service_journeys,
)
from doc_engine.business_usecase_extractor import extract_business_use_cases
from doc_engine.cli import run_pipeline
from doc_engine.parser_engine import analyze_repository


def test_domain_glossary_loads_from_sample_repo():
    glossary = load_domain_glossary("sample_repo")
    assert "orders" in glossary["terms"]
    assert glossary["terms"]["orders"]["business_name"] == "Customer Payment Order"
    assert "MERCHANT" in glossary["actors"]
    assert "order-service-spring" in glossary["capabilities"]


def test_business_rule_lifting_and_error_messages():
    analysis = analyze_repository("sample_repo")
    use_cases = extract_business_use_cases(analysis)
    rules = lift_business_rules(analysis, use_cases)

    assert len(rules) >= 4
    texts = "\n".join(r.plain_english for r in rules)
    assert "Order amount must be positive" in texts
    assert "Exceeds single-transaction threshold" in texts
    assert "amount" in texts


def test_state_transitions_and_cross_service_journeys():
    analysis = analyze_repository("sample_repo")
    use_cases = extract_business_use_cases(analysis)
    transitions = extract_state_transitions(analysis)
    assert any(t.entity_name == "orders" and t.from_state == "SETTLED" and t.to_state == "ARCHIVED" for t in transitions)

    journeys = stitch_cross_service_journeys(analysis, use_cases)
    all_hops = "\n".join(h for hops in journeys.values() for h in hops)
    assert "web-portal-nextjs --[HTTP POST /v1/checkout]--> gateway-go" in all_hops
    assert "gateway-go --[HTTP POST /v1/orders/submit]--> order-service-spring" in all_hops
    assert "fraud-service-fastapi --[EVENT fraud.verdicts]--> order-service-spring" in all_hops


def test_all_uml_diagrams_and_rules_rendered_in_hld(tmp_path: Path):
    res = run_pipeline("sample_repo", tmp_path / "out")
    d = res["diagrams"]

    assert "usecase" in d.usecase_puml.lower()
    assert "subgraph System" in d.usecase_mermaid
    assert "erDiagram" in d.er_mermaid
    assert "stateDiagram-v2" in d.state_mermaid
    assert "SETTLED --> ARCHIVED" in d.state_mermaid
    assert len(d.journey_sequence_mermaid) > 0

    hld_html = Path(res["outputs"]["hld_html"]).read_text(encoding="utf-8")
    assert "Lifted Business Rules" in hld_html
    assert "UML Use Case Diagram" in hld_html
    assert "UML ER / Database Table Diagram" in hld_html
    assert "Entity Lifecycle State Diagram" in hld_html
    assert "Cross-Service Journey Sequence Diagrams" in hld_html
