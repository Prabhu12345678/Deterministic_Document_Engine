"""Automated Post-Generation Documentation QA Verifier."""

from __future__ import annotations

import json
from pathlib import Path
import re
from typing import Any

from doc_engine.models import RepositoryAnalysis

_SECRET_LEAK_RE = re.compile(
    r"""(?:sk-[a-zA-Z0-9]{20,}|AKIA[0-9A-Z]{16}|ghp_[a-zA-Z0-9]{30,}|-----BEGIN (?:RSA |EC )?PRIVATE KEY-----)"""
)
_HREF_RE = re.compile(r"""href=["']([^"'#]+)["']""")


def run_qa_verification(
    output_dir: str | Path,
    analysis: RepositoryAnalysis,
    outputs: dict[str, str],
    llm_stats: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Verify generated artifacts exist, are non-empty, have valid local links, and leak no secrets."""
    out = Path(output_dir)
    missing_artifacts: list[str] = []
    empty_artifacts: list[str] = []
    broken_links: list[str] = []
    secret_findings: list[str] = []

    for key, pstr in outputs.items():
        p = Path(pstr)
        if not p.is_file():
            missing_artifacts.append(f"{key}: {pstr}")
        elif p.stat().st_size == 0:
            empty_artifacts.append(f"{key}: {pstr}")

    # Check HTML internal links & secret patterns across MD/HTML outputs
    for fpath in sorted(out.rglob("*")):
        if not fpath.is_file():
            continue
        if fpath.suffix.lower() not in (".html", ".md"):
            continue
        try:
            text = fpath.read_text(encoding="utf-8", errors="replace")
        except Exception:
            continue
        if _SECRET_LEAK_RE.search(text):
            secret_findings.append(f"Potential secret pattern detected in {fpath.relative_to(out)}")
        if fpath.suffix.lower() == ".html":
            for m in _HREF_RE.finditer(text):
                href = m.group(1).strip()
                if href.startswith(("http://", "https://", "mailto:", "data:", "javascript:")):
                    continue
                target = (fpath.parent / href).resolve()
                if not target.exists():
                    broken_links.append(f"{fpath.relative_to(out)} -> {href}")

    diagrams_dir = out / "diagrams"
    diagram_count = len(list(diagrams_dir.glob("*.png"))) if diagrams_dir.is_dir() else 0
    svg_count = len(list(diagrams_dir.glob("*.svg"))) if diagrams_dir.is_dir() else 0

    passed = not (missing_artifacts or empty_artifacts or broken_links or secret_findings)
    report: dict[str, Any] = {
        "repo_name": analysis.repo_name,
        "passed": passed,
        "artifact_count": len(outputs),
        "diagram_png_count": diagram_count,
        "diagram_svg_count": svg_count,
        "missing_artifacts": missing_artifacts,
        "empty_artifacts": empty_artifacts,
        "broken_links": sorted(set(broken_links)),
        "secret_findings": secret_findings,
        "llm_stats": llm_stats or {},
    }

    report_path = out / "qa_report.json"
    report_path.write_text(json.dumps(report, indent=2, sort_keys=True), encoding="utf-8")
    report["report_path"] = str(report_path)

    # Also emit SARIF 2.1.0 report for CI/CD code-scanning tabs (GitHub/GitLab)
    sarif_results: list[dict[str, Any]] = []
    for finding in secret_findings:
        sarif_results.append(
            {
                "ruleId": "doc-engine/secret-leak",
                "level": "error",
                "message": {"text": finding},
            }
        )
    for bl in sorted(set(broken_links)):
        sarif_results.append(
            {
                "ruleId": "doc-engine/broken-link",
                "level": "warning",
                "message": {"text": f"Broken local HTML link: {bl}"},
            }
        )
    for miss in missing_artifacts:
        sarif_results.append(
            {
                "ruleId": "doc-engine/missing-artifact",
                "level": "error",
                "message": {"text": f"Missing generated artifact: {miss}"},
            }
        )
    sarif_doc = {
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {"driver": {"name": "doc-engine", "version": "2.0.0"}},
                "results": sarif_results,
            }
        ],
    }
    sarif_path = out / "qa_report.sarif"
    sarif_path.write_text(json.dumps(sarif_doc, indent=2, sort_keys=True), encoding="utf-8")
    report["sarif_path"] = str(sarif_path)
    return report
