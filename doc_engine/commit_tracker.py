"""Commit-Sequence & Commit-Time Awareness for Incremental Knowledge Graph Updates."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
import json
from pathlib import Path
import subprocess
from typing import Any

from doc_engine.parser_engine import compute_sha256_file


@dataclass
class CommitRecord:
    """Represents a single Git commit in chronological sequence."""

    seq: int
    commit_sha: str
    commit_time_iso: str
    author: str
    subject: str
    changed_files: list[str] = field(default_factory=list)


@dataclass
class IncrementalDelta:
    """Result of comparing checked-out repo against previous saved state."""

    mode: str  # FULL_INITIAL_BUILD | INCREMENTAL_COMMIT_UPDATE | NO_CHANGES_CACHED
    previous_commit_sha: str
    current_commit_sha: str
    current_commit_time_iso: str
    commit_sequence: list[CommitRecord] = field(default_factory=list)
    added_or_modified_files: list[str] = field(default_factory=list)
    deleted_files: list[str] = field(default_factory=list)
    unchanged_files: list[str] = field(default_factory=list)
    affected_modules: list[str] = field(default_factory=list)


def _run_git(repo_path: Path, args: list[str]) -> tuple[int, str]:
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo_path), *args],
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        return proc.returncode, proc.stdout.strip()
    except Exception:
        return 1, ""


def get_commit_sequence(repo_path: Path, max_commits: int = 50) -> list[CommitRecord]:
    """Return chronological commit sequence with ISO timestamps and changed files."""
    rc, out = _run_git(repo_path, ["log", "--reverse", f"-n{max_commits}", "--format=%H|%cI|%an|%s"])
    if rc != 0 or not out:
        return []

    records: list[CommitRecord] = []
    for idx, line in enumerate(out.splitlines(), start=1):
        parts = line.split("|", 3)
        if len(parts) < 4:
            continue
        sha, ctime, author, subj = parts
        rc_files, files_out = _run_git(repo_path, ["diff-tree", "--no-commit-id", "--name-only", "-r", "--root", sha])
        changed = sorted(f for f in files_out.splitlines() if f.strip()) if rc_files == 0 else []
        records.append(
            CommitRecord(
                seq=idx,
                commit_sha=sha,
                commit_time_iso=ctime,
                author=author,
                subject=subj,
                changed_files=changed,
            )
        )
    return records


def get_head_commit_info(repo_path: Path) -> tuple[str, str]:
    """Return (head_sha, head_commit_iso_time)."""
    rc_sha, sha = _run_git(repo_path, ["rev-parse", "HEAD"])
    rc_time, ctime = _run_git(repo_path, ["show", "-s", "--format=%cI", "HEAD"])
    return (
        sha if rc_sha == 0 and sha else "UNTRACKED_OR_NO_GIT",
        ctime if rc_time == 0 and ctime else "1970-01-01T00:00:00Z",
    )


def compute_incremental_delta(
    repo_path: Path,
    state_path: Path,
    current_rel_files: list[str],
    force_full: bool = False,
) -> tuple[IncrementalDelta, dict[str, Any] | None]:
    """Compare current repo commit & file hashes against saved state."""
    head_sha, head_time = get_head_commit_info(repo_path)
    seq = get_commit_sequence(repo_path)

    if force_full or not state_path.is_file():
        mods = sorted({Path(p).parts[0] if len(Path(p).parts) > 1 else "root" for p in current_rel_files})
        return (
            IncrementalDelta(
                mode="FULL_INITIAL_BUILD",
                previous_commit_sha="",
                current_commit_sha=head_sha,
                current_commit_time_iso=head_time,
                commit_sequence=seq,
                added_or_modified_files=sorted(current_rel_files),
                deleted_files=[],
                unchanged_files=[],
                affected_modules=mods,
            ),
            None,
        )

    prior = json.loads(state_path.read_text(encoding="utf-8"))
    prev_sha = prior.get("commit_sha", "")
    prev_hashes: dict[str, str] = prior.get("file_hashes", {})

    # Check git diff between prev_sha and HEAD if both are valid git SHAs
    git_changed: set[str] = set()
    if prev_sha and head_sha != "UNTRACKED_OR_NO_GIT" and prev_sha != head_sha:
        rc_diff, diff_out = _run_git(repo_path, ["diff", "--name-only", prev_sha, head_sha])
        if rc_diff == 0:
            git_changed.update(f.strip() for f in diff_out.splitlines() if f.strip())

    # Also verify exact SHA-256 hashes for working-tree changes
    current_set = set(current_rel_files)
    prev_set = set(prev_hashes.keys())
    deleted = sorted(prev_set - current_set)

    added_or_mod: list[str] = []
    unchanged: list[str] = []
    for rel in sorted(current_rel_files):
        fpath = repo_path / rel
        cur_hash = compute_sha256_file(fpath) if fpath.is_file() else ""
        if rel not in prev_hashes or prev_hashes[rel] != cur_hash or rel in git_changed:
            added_or_mod.append(rel)
        else:
            unchanged.append(rel)

    mode = "NO_CHANGES_CACHED" if (not added_or_mod and not deleted and prev_sha == head_sha) else "INCREMENTAL_COMMIT_UPDATE"
    affected_mods = sorted(
        {Path(p).parts[0] if len(Path(p).parts) > 1 else "root" for p in (added_or_mod + deleted)}
    )

    return (
        IncrementalDelta(
            mode=mode,
            previous_commit_sha=prev_sha,
            current_commit_sha=head_sha,
            current_commit_time_iso=head_time,
            commit_sequence=seq,
            added_or_modified_files=added_or_mod,
            deleted_files=deleted,
            unchanged_files=unchanged,
            affected_modules=affected_mods,
        ),
        prior,
    )


def save_engine_state(
    state_path: Path,
    commit_sha: str,
    commit_time_iso: str,
    file_hashes: dict[str, str],
    graph_nodes: list[dict[str, Any]],
    graph_edges: list[dict[str, Any]],
) -> None:
    """Persist commit-traced state and Knowledge Graph snapshot for incremental runs."""
    payload = {
        "commit_sha": commit_sha,
        "commit_time_iso": commit_time_iso,
        "file_hashes": dict(sorted(file_hashes.items())),
        "graph_nodes": graph_nodes,
        "graph_edges": graph_edges,
    }
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
