"""Tests for commit-time awareness and incremental Knowledge Graph updates."""

from __future__ import annotations

from pathlib import Path
import subprocess

from doc_engine.cli import run_pipeline


def _git(repo: Path, *args: str) -> str:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout.strip()


def test_commit_sequence_and_incremental_graph_update(tmp_path: Path):
    repo = tmp_path / "git_repo"
    out_dir = tmp_path / "docs_out"
    (repo / "svc_a").mkdir(parents=True)
    (repo / "svc_b").mkdir(parents=True)

    (repo / "svc_a" / "app.py").write_text("def handle_a():\n    return 1\n", encoding="utf-8")
    (repo / "svc_b" / "app.py").write_text("def handle_b():\n    return 2\n", encoding="utf-8")

    _git(repo, "init")
    _git(repo, "config", "user.email", "ci@example.com")
    _git(repo, "config", "user.name", "CI Bot")
    _git(repo, "add", ".")
    _git(repo, "commit", "-m", "Initial commit")
    c1_sha = _git(repo, "rev-parse", "HEAD")

    # 1. Initial full build
    res1 = run_pipeline(repo, out_dir)
    d1 = res1["commit_delta"]
    assert d1.mode == "FULL_INITIAL_BUILD"
    assert d1.current_commit_sha == c1_sha
    assert len(d1.commit_sequence) == 1
    assert res1["graph"].nodes["file:svc_b/app.py"]["last_updated_commit"] == c1_sha

    # 2. Second run with no changes -> cached
    res2 = run_pipeline(repo, out_dir)
    assert res2["commit_delta"].mode == "NO_CHANGES_CACHED"

    # 3. Commit #2 modifying only svc_a/app.py
    (repo / "svc_a" / "app.py").write_text(
        "def handle_a():\n    return 42\n\ndef new_endpoint():\n    return True\n",
        encoding="utf-8",
    )
    _git(repo, "add", "svc_a/app.py")
    _git(repo, "commit", "-m", "Update svc_a only")
    c2_sha = _git(repo, "rev-parse", "HEAD")

    res3 = run_pipeline(repo, out_dir)
    d3 = res3["commit_delta"]
    assert d3.mode == "INCREMENTAL_COMMIT_UPDATE"
    assert d3.previous_commit_sha == c1_sha
    assert d3.current_commit_sha == c2_sha
    assert d3.affected_modules == ["svc_a"]
    assert "svc_a/app.py" in d3.added_or_modified_files
    assert "svc_b/app.py" in d3.unchanged_files
    assert len(d3.commit_sequence) == 2
    assert d3.commit_sequence[1].subject == "Update svc_a only"

    # Verify only svc_a subgraph updated to c2_sha while svc_b retained c1_sha
    g3 = res3["graph"]
    assert g3.nodes["file:svc_a/app.py"]["last_updated_commit"] == c2_sha
    assert g3.nodes["file:svc_b/app.py"]["last_updated_commit"] == c1_sha
