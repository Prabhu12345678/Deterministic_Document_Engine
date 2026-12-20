"""Integration and Regression (Determinism) tests for the full pipeline."""

from __future__ import annotations

import json
from pathlib import Path

from docx import Document

from doc_engine.cli import run_pipeline


def test_full_pipeline_integration_on_sample_repo(tmp_path: Path):
    out_dir = tmp_path / "docs_out"
    result = run_pipeline("sample_repo", out_dir)
    outputs = result["outputs"]

    hld_md = Path(outputs["hld_md"])
    lld_md = Path(outputs["lld_md"])
    hld_docx = Path(outputs["hld_docx"])
    lld_docx = Path(outputs["lld_docx"])
    hld_html = Path(outputs["hld_html"])
    lld_html = Path(outputs["lld_html"])
    graph_json = Path(outputs["knowledge_graph_json"])

    assert hld_md.is_file() and hld_md.stat().st_size > 500
    assert lld_md.is_file() and lld_md.stat().st_size > 500
    assert hld_docx.is_file() and hld_docx.stat().st_size > 5000
    assert lld_docx.is_file() and lld_docx.stat().st_size > 5000
    assert hld_html.is_file() and "<!DOCTYPE html>" in hld_html.read_text(encoding="utf-8")
    hld_html_txt = hld_html.read_text(encoding="utf-8")
    assert "data:image/png;base64," in hld_html_txt
    assert "Executive System Overview" in hld_html_txt
    assert "Knowledge Graph Hierarchy" in hld_html_txt
    assert "Translation Confidence:" in hld_html_txt
    assert lld_html.is_file() and "<!DOCTYPE html>" in lld_html.read_text(encoding="utf-8")
    lld_html_txt = lld_html.read_text(encoding="utf-8")
    assert "End-to-End Source Code &amp; Snippet Walkthroughs" in lld_html_txt
    assert "Side Effects &amp; Post-Conditions:" in lld_html_txt
    assert graph_json.is_file()

    # Verify Word documents are valid and readable
    hld_doc = Document(str(hld_docx))
    lld_doc = Document(str(lld_docx))
    assert len(hld_doc.paragraphs) > 5
    assert len(lld_doc.paragraphs) > 5

    # Verify PNG diagrams were rendered
    for img_path in result["diagrams"].rendered_images.values():
        assert Path(img_path).is_file()
        assert Path(img_path).stat().st_size > 1000

    # Verify knowledge graph JSON structure
    gdata = json.loads(graph_json.read_text(encoding="utf-8"))
    assert gdata["master_sha256"] == result["analysis"].master_sha256
    assert len(gdata["nodes"]) == result["metrics"].node_count


def test_regression_100_percent_deterministic_outputs(tmp_path: Path):
    out_a = tmp_path / "run_a"
    out_b = tmp_path / "run_b"

    res_a = run_pipeline("sample_repo", out_a)
    res_b = run_pipeline("sample_repo", out_b)

    assert res_a["analysis"].master_sha256 == res_b["analysis"].master_sha256
    assert res_a["repo_confidence"].overall_score == res_b["repo_confidence"].overall_score

    for key in ("hld_md", "lld_md", "hld_html", "lld_html", "knowledge_graph_json"):
        text_a = Path(res_a["outputs"][key]).read_text(encoding="utf-8")
        text_b = Path(res_b["outputs"][key]).read_text(encoding="utf-8")
        assert text_a == text_b, f"Non-deterministic output detected in {key}"


def test_docx_sanitizes_control_characters(tmp_path: Path):
    repo = tmp_path / "ctrl_repo"
    svc = repo / "svc"
    svc.mkdir(parents=True)
    # Contains ANSI escape \x1b, NULL \x00, and form-feed \x0c
    (svc / "ansi.py").write_text(
        'def colored():\n    return "\x1b[31mred\x00\x0c"\n',
        encoding="utf-8",
    )
    res = run_pipeline(repo, tmp_path / "out")
    lld_docx = Path(res["outputs"]["lld_docx"])
    assert lld_docx.is_file() and lld_docx.stat().st_size > 1000
    assert len(Document(str(lld_docx)).paragraphs) > 0
