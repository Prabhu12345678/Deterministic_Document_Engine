"""Tests for training guide, documentation portal, route joining, and CI quality gates."""

from __future__ import annotations

from pathlib import Path

from doc_engine.cli import main, run_pipeline


def test_training_guide_and_portal_generated(tmp_path: Path):
    res = run_pipeline("sample_repo", tmp_path / "out")
    outputs = res["outputs"]

    t_md = Path(outputs["training_guide_md"])
    t_html = Path(outputs["training_guide_html"])
    index_html = Path(outputs["portal_index_html"])

    assert t_md.is_file() and "Recommended Day-1 Reading Order" in t_md.read_text(encoding="utf-8")
    assert t_html.is_file() and "<details>" in t_html.read_text(encoding="utf-8")
    assert index_html.is_file()
    idx_txt = index_html.read_text(encoding="utf-8")
    assert "HLD.html" in idx_txt and "LLD.html" in idx_txt and "TRAINING_GUIDE.html" in idx_txt


def test_cli_error_on_invalid_repo_and_quality_gates(tmp_path: Path):
    # Invalid path -> exit code 1
    assert main([str(tmp_path / "does_not_exist"), "-o", str(tmp_path / "bad_out")]) == 1

    # Quality gates on sample_repo (has unpinned fraud-service-fastapi Dockerfile)
    out = tmp_path / "gate_out"
    assert main(["sample_repo", "-o", str(out), "--min-confidence", "99.9"]) == 2
    assert main(["sample_repo", "-o", str(out), "--fail-on-unpinned"]) == 2
    assert main(["sample_repo", "-o", str(out), "--min-confidence", "50.0"]) == 0
