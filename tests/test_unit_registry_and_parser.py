"""Unit tests for language_registry and parser_engine."""

from __future__ import annotations

import io
import json
import tarfile
from pathlib import Path

from doc_engine.language_registry import detect_language, get_ts_parser
from doc_engine.parser_engine import (
    analyze_repository,
    compute_merkle_hash,
    compute_sha256_bytes,
    inspect_oci_manifest_or_tar,
    parse_docker_compose,
    parse_dockerfile,
)


def test_detect_language_polyglot_and_containers():
    assert detect_language(Path("Dockerfile")) == "dockerfile"
    assert detect_language(Path("Dockerfile.prod")) == "dockerfile"
    assert detect_language(Path("docker-compose.yml")) == "docker_compose"
    assert detect_language(Path("docker-compose.prod.yaml")) == "docker_compose"
    assert detect_language(Path("docker-bake.hcl")) == "docker_bake"
    assert detect_language(Path("App.java")) == "java"
    assert detect_language(Path("Billing.cs")) == "csharp"
    assert detect_language(Path("main.py")) == "python"
    assert detect_language(Path("server.go")) == "go"
    assert detect_language(Path("index.tsx")) == "tsx"
    assert detect_language(Path("schema.sql")) == "sql"
    assert detect_language(Path("main.tf")) == "hcl"
    assert detect_language(Path("deploy.sh")) == "bash"
    assert detect_language(Path("setup.ps1")) == "powershell"
    assert detect_language(Path("lib.rs")) == "rust"


def test_tree_sitter_parsers_load_offline():
    for lang in ("python", "java", "csharp", "go", "typescript", "tsx", "dockerfile", "hcl", "sql", "yaml"):
        assert get_ts_parser(lang) is not None


def test_sha256_and_merkle_determinism():
    h1 = compute_sha256_bytes(b"hello")
    h2 = compute_sha256_bytes(b"world")
    assert compute_merkle_hash([h1, h2]) == compute_merkle_hash([h2, h1])


def test_parse_dockerfile_pinned_and_unpinned(tmp_path: Path):
    pinned_df = tmp_path / "Dockerfile"
    pinned_df.write_text(
        "FROM python:3.11-slim@sha256:" + "a" * 64 + " AS base\nEXPOSE 8000\nENTRYPOINT [\"python\", \"app.py\"]\n",
        encoding="utf-8",
    )
    info = parse_dockerfile(pinned_df, "svc/Dockerfile")
    assert len(info.stages) == 1
    assert info.stages[0].is_pinned is True
    assert info.stages[0].sha256_digest == "sha256:" + "a" * 64
    assert info.risk_findings == []

    unpinned_df = tmp_path / "Dockerfile.bad"
    unpinned_df.write_text("FROM python:3.11-slim\nCMD [\"python\"]\n", encoding="utf-8")
    bad_info = parse_dockerfile(unpinned_df, "bad/Dockerfile")
    assert bad_info.stages[0].is_pinned is False
    assert len(bad_info.risk_findings) == 1
    assert "python:3.11-slim" in bad_info.risk_findings[0]


def test_parse_docker_compose_and_oci_tarball(tmp_path: Path):
    dc_path = tmp_path / "docker-compose.yml"
    dc_path.write_text(
        "services:\n"
        "  db:\n"
        f"    image: postgres:16@sha256:{'b' * 64}\n"
        "    networks: [app-net]\n"
        "  api:\n"
        "    image: myapi:latest\n"
        "    depends_on: [db]\n"
        "networks:\n  app-net:\n",
        encoding="utf-8",
    )
    dc = parse_docker_compose(dc_path, "docker-compose.yml")
    assert len(dc.services) == 2
    api_svc = [s for s in dc.services if s.name == "api"][0]
    assert api_svc.depends_on == ["db"]
    assert api_svc.is_image_pinned is False
    assert any("myapi:latest" in r for r in dc.risk_findings)

    # Create a real OCI/Docker save tarball
    tar_path = tmp_path / "image.tar"
    manifest_bytes = json.dumps(
        [{"Config": "blobs/sha256/cfg1", "RepoTags": ["demo:1.0"], "Layers": ["blobs/sha256/layer1"]}]
    ).encode("utf-8")
    with tarfile.open(tar_path, "w") as tf:
        ti = tarfile.TarInfo("manifest.json")
        ti.size = len(manifest_bytes)
        tf.addfile(ti, io.BytesIO(manifest_bytes))

    oci = inspect_oci_manifest_or_tar(tar_path, "image.tar")
    assert len(oci) == 1
    assert oci[0].repo_tags == ["demo:1.0"]
    assert oci[0].layer_digests == ["blobs/sha256/layer1"]


def test_gitignore_is_respected():
    analysis = analyze_repository("sample_repo")
    rel_paths = {f.relative_path for f in analysis.files}
    assert "ignored_dir/secret.py" not in rel_paths


def test_test_integration_and_regression_files_are_excluded(tmp_path: Path):
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "service.py").write_text("def create_order():\n    return True\n", encoding="utf-8")
    (tmp_path / "src" / "service.test.ts").write_text("export function runTest() {}\n", encoding="utf-8")
    (tmp_path / "src" / "app.spec.tsx").write_text("export function spec() {}\n", encoding="utf-8")
    (tmp_path / "src" / "test_helper.py").write_text("def test_x(): pass\n", encoding="utf-8")
    (tmp_path / "src" / "OrderTests.cs").write_text("class OrderTests {}\n", encoding="utf-8")
    (tmp_path / "vitest.integration.config.ts").write_text("export default {};\n", encoding="utf-8")

    for d in ("tests", "e2e", "integration", "regression"):
        p = tmp_path / d
        p.mkdir()
        (p / "check.py").write_text("def check(): pass\n", encoding="utf-8")

    analysis = analyze_repository(tmp_path)
    rels = {f.relative_path for f in analysis.files}
    assert rels == {"src/service.py"}
