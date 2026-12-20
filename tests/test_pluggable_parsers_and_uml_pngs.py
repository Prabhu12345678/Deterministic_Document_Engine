"""Tests for offline UML PNG rendering and pluggable framework adapter registry."""

from __future__ import annotations

from pathlib import Path

from doc_engine.cli import run_pipeline
from doc_engine.parsers import AdapterContext, DeclarativeYamlAdapter, discover_adapters


def test_all_uml_pngs_rendered_and_embedded(tmp_path: Path):
    res = run_pipeline("sample_repo", tmp_path / "out")
    imgs = res["diagrams"].rendered_images

    for key in ("component_architecture", "deployment_topology", "use_case_diagram", "er_table_diagram", "state_lifecycle_diagram"):
        assert key in imgs
        assert Path(imgs[key]).is_file() and Path(imgs[key]).stat().st_size > 1000

    assert any(k.startswith("class:") for k in imgs)
    assert any(k.startswith("sequence:") for k in imgs)

    hld_html = Path(res["outputs"]["hld_html"]).read_text(encoding="utf-8")
    assert 'alt="UML Use Case Diagram"' in hld_html
    assert 'alt="UML ER / Database Table Diagram"' in hld_html
    assert 'alt="UML Entity Lifecycle State Diagram"' in hld_html

    lld_html = Path(res["outputs"]["lld_html"]).read_text(encoding="utf-8")
    assert 'alt="Class Diagram ' in lld_html
    assert 'alt="Sequence Diagram ' in lld_html


def test_declarative_yaml_framework_adapter(tmp_path: Path):
    rules_dir = tmp_path / "framework_rules"
    rules_dir.mkdir()
    (rules_dir / "custom_mvc.yaml").write_text(
        "name: CustomMVC\n"
        "languages:\n  - python\n"
        "match_contains:\n  - '@custom_route'\n"
        "stereotypes:\n  - API_Controller\n"
        "endpoint_regex: \"@custom_route\\\\(['\\\"]([^'\\\"]+)['\\\"]\\\\)\"\n"
        "endpoint_method: POST\n",
        encoding="utf-8",
    )

    adapters = discover_adapters(extra_rules_dir=rules_dir)
    assert any(isinstance(a, DeclarativeYamlAdapter) and a.name == "CustomMVC" for a in adapters)

    ctx = AdapterContext(
        rel_path="svc/routes.py",
        language="python",
        text="@custom_route('/v1/custom')\ndef handle():\n    pass\n",
        classes=[],
        functions=[],
    )
    for a in adapters:
        if a.detect(ctx):
            a.enrich(ctx)

    assert "CustomMVC" in ctx.frameworks
    assert "API_Controller" in ctx.stereotypes
    assert any(ep.method == "POST" and ep.path == "/v1/custom" for ep in ctx.endpoints)
