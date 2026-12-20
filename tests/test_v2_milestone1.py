"""Tests for v2 Milestone 1: projections, LLD.docx parity, SARIF export, and Traceability Explorer."""

from __future__ import annotations

import json
from pathlib import Path

from docx import Document

from doc_engine.cli import run_pipeline


def test_v2_projections_sarif_traceability_and_docx_parity(tmp_path: Path) -> None:
    out_dir = tmp_path / "docs_v2"
    res = run_pipeline("sample_repo", out_dir, force_full=True, repo_name_override="SampleFinTech")

    # 1. HLD & LLD projections populated
    hld_proj = res["hld_projection"]
    lld_proj = res["lld_projection"]
    assert len(hld_proj.domain_capabilities) >= 3
    assert len(hld_proj.adrs) >= 2
    assert len(hld_proj.nfrs) == 4
    assert len(lld_proj.traceability_matrix) >= 3
    assert len(lld_proj.api_contracts_by_module) >= 2

    # 2. Traceability Explorer HTML generated & linked in portal
    trace_html = out_dir / "traceability.html"
    assert trace_html.is_file()
    trace_txt = trace_html.read_text(encoding="utf-8")
    assert "filterRows()" in trace_txt
    assert "SampleFinTech" in trace_txt
    idx_txt = (out_dir / "index.html").read_text(encoding="utf-8")
    assert "traceability.html" in idx_txt

    # 3. SARIF 2.1.0 report generated
    sarif_path = out_dir / "qa_report.sarif"
    assert sarif_path.is_file()
    sarif = json.loads(sarif_path.read_text(encoding="utf-8"))
    assert sarif["version"] == "2.1.0"
    assert len(sarif["runs"]) == 1

    # 4. LLD.docx contains parity sections (no crash, valid Word document)
    lld_doc = Document(str(out_dir / "LLD.docx"))
    all_text = "\n".join(p.text for p in lld_doc.paragraphs)
    assert "Low-Level Design (LLD): SampleFinTech" in all_text
    assert "End-to-End Call Trace" in all_text or "Implemented Business Use Cases" in all_text
