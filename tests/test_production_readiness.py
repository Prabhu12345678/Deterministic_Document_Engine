"""End-to-end tests for production-readiness upgrades (Phases 1-6)."""

from __future__ import annotations

import json
from pathlib import Path

from doc_engine.cli import run_pipeline


def test_production_readiness_end_to_end(tmp_path: Path) -> None:
    repo = tmp_path / "mounted_repo"
    (repo / "db").mkdir(parents=True)
    (repo / "src" / "api").mkdir(parents=True)
    (repo / "src" / "components").mkdir(parents=True)
    (repo / "scripts").mkdir(parents=True)

    # SQL with real FOREIGN KEY relationship
    (repo / "db" / "schema.sql").write_text(
        """
CREATE TABLE customers (
    id INT PRIMARY KEY,
    email VARCHAR(120) NOT NULL
);

CREATE TABLE bookings (
    id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    status VARCHAR(32) NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);
CREATE INDEX idx_bookings_status ON bookings (status);
""",
        encoding="utf-8",
    )

    # Backend API with env usage, guard rule, SQL write
    (repo / "src" / "api" / "bookings.ts").write_text(
        """
const DB_URL = process.env.BOOKINGS_DB_URL;

export async function POST(req: any) {
    if (!req.customerId) {
        throw new Error("Customer ID is required");
    }
    const sql = "INSERT INTO bookings (id, customer_id, status) VALUES (1, 2, 'CONFIRMED')";
    return sql;
}
""",
        encoding="utf-8",
    )

    # Frontend UI with semantic arrow function name & fetch calling backend endpoint
    (repo / "src" / "components" / "BookingForm.tsx").write_text(
        """
import React from "react";

export const submitBookingForm = async (customerId: string) => {
    return fetch("/api/bookings", { method: "POST" });
};
""",
        encoding="utf-8",
    )

    # Test/E2E script inside scripts/ that MUST be filtered out
    (repo / "scripts" / "test-admin-regression.js").write_text(
        'export function fakeTest() { if (!ok) throw new Error("test fail"); }\n',
        encoding="utf-8",
    )
    (repo / "scripts" / "run-e2e-checkout.js").write_text(
        "export async function run() { return true; }\n",
        encoding="utf-8",
    )

    out_dir = tmp_path / "docs_out"
    res = run_pipeline(repo, out_dir, force_full=True, repo_name_override="TravelBookings")
    analysis = res["analysis"]
    graph = res["graph"]
    qa = res["qa_report"]

    # 1. Repo name override
    assert analysis.repo_name == "TravelBookings"

    # 2. scripts/test-*.js and run-e2e-*.js excluded
    rel_paths = {f.relative_path for f in analysis.files}
    assert "scripts/test-admin-regression.js" not in rel_paths
    assert "scripts/run-e2e-checkout.js" not in rel_paths

    # 3. Semantic callback naming (no anon_*)
    ui_file = next(f for f in analysis.files if f.relative_path == "src/components/BookingForm.tsx")
    assert any(fn.name == "submitBookingForm" for fn in ui_file.functions)

    # 4. Cross-layer KG edges: FOREIGN_KEY_TO, USES_CONFIG, ENFORCES_RULE, CALLS_ENDPOINT, HANDLES_ROUTE
    edge_types = {d.get("edge_type") for _, _, d in graph.edges(data=True)}
    assert "FOREIGN_KEY_TO" in edge_types
    assert "USES_CONFIG" in edge_types
    assert "ENFORCES_RULE" in edge_types
    assert "CALLS_ENDPOINT" in edge_types
    assert "HANDLES_ROUTE" in edge_types

    # 5. User Manual outputs generated
    assert (out_dir / "USER_MANUAL.md").is_file()
    assert (out_dir / "USER_MANUAL.html").is_file()
    assert (out_dir / "USER_MANUAL.docx").is_file()
    um_md = (out_dir / "USER_MANUAL.md").read_text(encoding="utf-8")
    assert "Customer ID is required" in um_md
    assert "BOOKINGS_DB_URL" in um_md

    # 6. Training Guide role tracks & portal link to User Manual
    tg_md = (out_dir / "TRAINING_GUIDE.md").read_text(encoding="utf-8")
    assert "Role-Based Onboarding Tracks" in tg_md
    idx_html = (out_dir / "index.html").read_text(encoding="utf-8")
    assert "USER_MANUAL.html" in idx_html

    # 7. Diagrams include executive blast-radius chart
    assert (out_dir / "diagrams" / "metrics_blast_radius.png").is_file()

    # 8. QA gate passed with zero broken links or secrets
    assert qa["passed"] is True
    assert qa["broken_links"] == []
    assert qa["secret_findings"] == []
    qa_json = json.loads((out_dir / "qa_report.json").read_text(encoding="utf-8"))
    assert qa_json["repo_name"] == "TravelBookings"
    assert qa_json["passed"] is True
