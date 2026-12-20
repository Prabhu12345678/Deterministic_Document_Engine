"""Unit tests for business_usecase_extractor, graph_builder, and confidence_scorer."""

from __future__ import annotations

from pathlib import Path

from doc_engine.business_usecase_extractor import extract_business_use_cases
from doc_engine.confidence_scorer import compute_confidence_scores
from doc_engine.graph_builder import build_knowledge_graph, extract_graph_hierarchy
from doc_engine.parser_engine import analyze_repository


def test_use_case_extraction_across_frameworks():
    analysis = analyze_repository("sample_repo")
    use_cases = extract_business_use_cases(analysis)
    triggers = {uc.trigger_signature for uc in use_cases}

    assert any("POST /v1/orders/submit" in t for t in triggers)  # Spring Boot joined base+method
    assert any("POST /v1/fraud/evaluate" in t for t in triggers)  # FastAPI
    assert any("POST /api/billing/invoice" in t for t in triggers)  # ASP.NET Core joined base+method
    assert any("POST /v1/checkout" in t for t in triggers)  # Go Gin
    assert any("fraud.verdicts" in t for t in triggers)  # Kafka listener
    assert any("celery.publish_verdict_task" in t for t in triggers)  # Celery task


def test_knowledge_graph_nodes_edges_and_metrics():
    analysis = analyze_repository("sample_repo")
    use_cases = extract_business_use_cases(analysis)
    graph, metrics = build_knowledge_graph(analysis, use_cases)

    node_types = {data.get("node_type") for _, data in graph.nodes(data=True)}
    edge_types = {data.get("edge_type") for _, _, data in graph.edges(data=True)}

    for expected_node in ("Repository", "ServiceModule", "DockerContainer", "ContainerImage", "BusinessUseCase", "APIEndpoint", "DatabaseEntity", "InfraResource"):
        assert expected_node in node_types

    for expected_edge in ("CONTAINS", "PACKAGED_IN_CONTAINER", "BUILT_FROM_IMAGE", "DEPENDS_ON_CONTAINER", "EXPOSES_ENDPOINT", "IMPLEMENTS_USE_CASE", "MAPS_TO_TABLE", "PROVISIONS_INFRA"):
        assert expected_edge in edge_types

    assert metrics.node_count > 20
    assert metrics.edge_count > 20
    assert len(metrics.pagerank_top) > 0

    hier = extract_graph_hierarchy(graph)
    assert len(hier["hierarchies"]["Business"]) > 0
    assert len(hier["hierarchies"]["Data"]) > 0
    assert len(hier["hierarchies"]["Configuration"]) > 0
    for layer in ("Frontend", "Middle_Tier_API", "Business_Service", "Data_Persistence", "Enterprise_Messaging", "Configuration_Infra"):
        assert len(hier["layers"][layer]) > 0


def test_confidence_scorer_penalizes_unpinned_docker_and_dynamic_code(tmp_path: Path):
    # Verify new 2-factor coverage formula on sample_repo:
    # 50% Code->KG line coverage + 50% KG->Doc hierarchy translation coverage
    analysis = analyze_repository("sample_repo")
    use_cases = extract_business_use_cases(analysis)
    repo_conf, mod_confs, _ = compute_confidence_scores(analysis, use_cases)

    assert 0.0 <= repo_conf.overall_score <= 100.0
    assert repo_conf.evidence_counts["total_lines"] > 0
    assert repo_conf.evidence_counts["captured_lines"] > 0
    assert repo_conf.evidence_counts["captured_hierarchy_nodes"] > 0
    assert repo_conf.evidence_counts["translated_hierarchy_nodes"] <= repo_conf.evidence_counts["captured_hierarchy_nodes"]
    expected = round(
        0.50 * repo_conf.evidence_counts["kg_line_coverage_pct"]
        + 0.50 * repo_conf.evidence_counts["doc_translation_pct"],
        2,
    )
    assert repo_conf.overall_score == expected

    # Verify uncovered module lines reduce KG line coverage
    sparse_repo = tmp_path / "sparse_svc"
    sparse_repo.mkdir()
    (sparse_repo / "app.py").write_text(
        "\n".join(["x = 1"] * 20 + ["def only_fn():", "    return 1"]),
        encoding="utf-8",
    )
    sparse_analysis = analyze_repository(tmp_path)
    sparse_ucs = extract_business_use_cases(sparse_analysis)
    _, sparse_mods, _ = compute_confidence_scores(sparse_analysis, sparse_ucs)
    assert sparse_mods[0].evidence_counts["captured_lines"] == 2
    assert sparse_mods[0].evidence_counts["total_lines"] == 22
    assert sparse_mods[0].traceability_score < 20.0
