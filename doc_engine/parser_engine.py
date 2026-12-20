"""Polyglot AST, Docker, Container & SHA-256 Integrity Parser."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import tarfile
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import lizard
import pathspec
import toml
import yaml
from tree_sitter import Node

from doc_engine.language_registry import LANGUAGE_SPECS, detect_language, get_ts_parser
from doc_engine.models import (
    BuildManifestInfo,
    ClassInfo,
    ComposeServiceInfo,
    ConfigEntryInfo,
    DatabaseEntityInfo,
    DockerComposeInfo,
    DockerfileInfo,
    DockerStageInfo,
    EndpointInfo,
    FunctionInfo,
    InfraResourceInfo,
    MessageTopicInfo,
    ModuleSummary,
    OciImageManifestInfo,
    ParameterInfo,
    ParsedFile,
    RepositoryAnalysis,
    SqlReferenceInfo,
    StatementInfo,
)

DEFAULT_IGNORE_DIRS = {
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    ".wrangler",
    ".astro",
    ".cloudflare",
    "coverage",
    "target",
    "dist",
    "build",
    ".next",
    ".nuxt",
    ".svelte-kit",
    "bin",
    "obj",
    # Test, integration, E2E & regression directories (pure source code only in docs)
    "tests",
    "test",
    "__tests__",
    "spec",
    "specs",
    "e2e",
    "integration",
    "integration_tests",
    "regression",
    "regression_tests",
    "cypress",
    "playwright",
    "fixtures",
    "mocks",
    "__mocks__",
    "testdata",
    "evidence",
    "test-results",
    "playwright-report",
}

TEST_FILE_PATTERNS = re.compile(
    r"(?:^test[_-].*|_test\.(?:py|go|rb|rs|c|cpp|js|ts)|"
    r"\.(?:test|spec)\.(?:js|jsx|ts|tsx|mjs|cjs)|"
    r"^(?:run[_-])?(?:e2e|smoke|regression|integration)[_-].*\.(?:js|jsx|ts|tsx|mjs|cjs|py|sh)$|"
    r"^(?:capture|verify)[_-].*\.(?:js|jsx|ts|tsx|mjs|cjs)$|"
    r"[_-](?:e2e|smoke|regression)\.(?:js|jsx|ts|tsx|mjs|cjs|py|sh)$|"
    r"(?:Tests?|IT)\.(?:java|kt|scala|cs)|"
    r"^conftest\.py$|"
    r"^(?:vitest|jest|playwright|cypress)(?:\.[a-z0-9_-]+)?\.config\.[a-z]+$)",
    re.IGNORECASE,
)

ENV_VAR_USAGE_RE = re.compile(
    r"""(?:process\.env\.|import\.meta\.env\.|env\.)([A-Z][A-Z0-9_]{2,})"""
    r"""|(?:os\.getenv|os\.Getenv|System\.getenv|getenv)\s*\(\s*['"]([A-Z][A-Z0-9_]{2,})['"]"""
    r"""|os\.environ(?:\.get)?\s*[\[\(]\s*['"]([A-Z][A-Z0-9_]{2,})['"]"""
)

SQL_FK_RE = re.compile(
    r"""FOREIGN\s+KEY\s*\(\s*([a-zA-Z0-9_`"\[\]]+)\s*\)\s*REFERENCES\s+([a-zA-Z0-9_.`"\[\]]+)\s*\(\s*([a-zA-Z0-9_`"\[\]]+)\s*\)""",
    re.IGNORECASE,
)
SQL_INLINE_FK_RE = re.compile(
    r"""^([a-zA-Z0-9_`"\[\]]+)\s+[^\n,]*?\bREFERENCES\s+([a-zA-Z0-9_.`"\[\]]+)\s*\(\s*([a-zA-Z0-9_`"\[\]]+)\s*\)""",
    re.IGNORECASE,
)


def _is_test_file(rel: Path) -> bool:
    """Return True if path belongs to unit, integration, E2E, or regression tests."""
    return bool(TEST_FILE_PATTERNS.search(rel.name))

DEFAULT_IGNORE_SUFFIXES = (
    ".d.ts",
    ".min.js",
    ".min.css",
    ".bundle.js",
    ".chunk.js",
    ".map",
    ".lock",
)

DEFAULT_IGNORE_FILENAMES = {
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml",
    "composer.lock",
    "cargo.lock",
    "poetry.lock",
    "uv.lock",
}

SECRET_KEY_RE = re.compile(
    r"(?:password|passwd|pwd|secret|token|api[_-]?key|private[_-]?key|client[_-]?secret|credential|auth[_-]?token|access[_-]?key)",
    re.IGNORECASE,
)

SQL_DML_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("SELECT", re.compile(r"\bFROM\s+([a-zA-Z_][a-zA-Z0-9_.]*)", re.IGNORECASE)),
    ("INSERT", re.compile(r"\bINSERT\s+(?:OR\s+\w+\s+)?INTO\s+([a-zA-Z_][a-zA-Z0-9_.]*)", re.IGNORECASE)),
    ("UPDATE", re.compile(r"\bUPDATE\s+([a-zA-Z_][a-zA-Z0-9_.]*)\s+SET\b", re.IGNORECASE)),
    ("DELETE", re.compile(r"\bDELETE\s+FROM\s+([a-zA-Z_][a-zA-Z0-9_.]*)", re.IGNORECASE)),
    ("ALTER", re.compile(r"\bALTER\s+TABLE\s+([a-zA-Z_][a-zA-Z0-9_.]*)", re.IGNORECASE)),
    ("REFERENCES", re.compile(r"\bREFERENCES\s+([a-zA-Z_][a-zA-Z0-9_.]*)", re.IGNORECASE)),
]

SQL_STOPWORDS = {
    "select", "where", "values", "set", "table", "if", "not", "exists", "null", "true", "false",
    "and", "or", "join", "inner", "left", "right", "outer", "on", "as", "by", "order", "group",
    "having", "limit", "offset", "union", "all", "distinct", "into", "from", "dual",
}

SQL_INVALID_TABLE_NAMES = {"IF", "NOT", "EXISTS", "OR", "REPLACE", "TEMP", "TEMPORARY", "VIRTUAL", "UNLOGGED"}

IMAGE_REF_RE = re.compile(
    r"^(?P<name>[^\s:@]+(?:/[^\s:@]+)*)(?::(?P<tag>[^\s@]+))?(?:@(?P<digest>sha256:[a-fA-F0-9]{64}))?$"
)

DYNAMIC_CONSTRUCT_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("eval_call", re.compile(r"\b(eval|exec)\s*\(")),
    ("dynamic_import", re.compile(r"\b(__import__|importlib\.import_module|require\s*\(\s*[^'\"]+\))")),
    ("reflection", re.compile(r"\b(Class\.forName|Method\.invoke|Activator\.CreateInstance|reflect\.ValueOf|getattr\s*\()")),
    ("raw_sql_concat", re.compile(r"(SELECT|INSERT|UPDATE|DELETE)\s+.{0,80}(\+\s*[a-zA-Z_]|f['\"].*\{)", re.IGNORECASE)),
]


def compute_sha256_bytes(data: bytes) -> str:
    """Compute deterministic lowercase hex SHA-256 digest of bytes."""
    return hashlib.sha256(data).hexdigest()


def compute_sha256_file(path: Path) -> str:
    """Compute deterministic SHA-256 digest of a file."""
    return compute_sha256_bytes(path.read_bytes())


def compute_merkle_hash(hashes: list[str]) -> str:
    """Compute deterministic Merkle-style SHA-256 hash from sorted child hashes."""
    if not hashes:
        return compute_sha256_bytes(b"EMPTY")
    joined = "\n".join(sorted(hashes)).encode("utf-8")
    return compute_sha256_bytes(joined)


def get_git_head_sha(repo_path: Path) -> str:
    """Return local git HEAD commit SHA if available, else deterministic fallback."""
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo_path), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        if proc.returncode == 0 and proc.stdout.strip():
            return proc.stdout.strip()
    except Exception:
        pass
    return "UNTRACKED_OR_NO_GIT"


def load_gitignore_spec(repo_path: Path) -> pathspec.PathSpec:
    """Load .gitignore rules using pathspec."""
    gitignore_path = repo_path / ".gitignore"
    patterns: list[str] = []
    if gitignore_path.is_file():
        patterns = gitignore_path.read_text(encoding="utf-8", errors="replace").splitlines()
    return pathspec.PathSpec.from_lines("gitignore", patterns)


def _infer_module_name(rel_path: Path) -> str:
    """Determine logical service/module name from relative path."""
    parts = rel_path.parts
    if len(parts) <= 1:
        return "root"
    return parts[0]


def _parse_image_ref(image_ref: str) -> tuple[str, str, str, bool]:
    """Parse Docker image reference into (name, tag, sha256_digest, is_pinned)."""
    ref = image_ref.strip()
    match = IMAGE_REF_RE.match(ref)
    if not match:
        return ref, "", "", ("@sha256:" in ref)
    name = match.group("name") or ref
    tag = match.group("tag") or ("latest" if not match.group("digest") else "")
    digest = match.group("digest") or ""
    is_pinned = bool(digest)
    return name, tag, digest, is_pinned


def _node_text(node: Node, source_bytes: bytes) -> str:
    return source_bytes[node.start_byte : node.end_byte].decode("utf-8", errors="replace")


def _walk_tree(node: Node):
    yield node
    for child in node.children:
        yield from _walk_tree(child)


def parse_dockerfile(path: Path, rel_path: str) -> DockerfileInfo:
    """Parse Dockerfile AST and extract multi-stage builds and SHA-256 pinning."""
    raw_bytes = path.read_bytes()
    file_hash = compute_sha256_bytes(raw_bytes)
    text = raw_bytes.decode("utf-8", errors="replace")

    stages: list[DockerStageInfo] = []
    risk_findings: list[str] = []
    current_stage: DockerStageInfo | None = None

    parser = get_ts_parser("dockerfile")
    instructions_raw: list[tuple[str, str]] = []
    if parser is not None:
        tree = parser.parse(raw_bytes)
        for child in tree.root_node.children:
            if child.type.endswith("_instruction"):
                cmd = child.type.replace("_instruction", "").upper()
                full = _node_text(child, raw_bytes).strip()
                arg = full[len(cmd) :].strip() if full.upper().startswith(cmd) else full
                instructions_raw.append((cmd, arg))
    else:
        for line in text.splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            parts = stripped.split(None, 1)
            instructions_raw.append((parts[0].upper(), parts[1] if len(parts) > 1 else ""))

    for cmd, arg in instructions_raw:
        if cmd == "FROM":
            # Handle: image [AS stage_name] or --platform=... image [AS stage_name]
            tokens = [t for t in arg.split() if not t.startswith("--platform=")]
            base_image = tokens[0] if tokens else arg
            stage_name = ""
            if len(tokens) >= 3 and tokens[1].upper() == "AS":
                stage_name = tokens[2]
            else:
                stage_name = f"stage_{len(stages)}"
            img_name, tag, digest, is_pinned = _parse_image_ref(base_image)
            current_stage = DockerStageInfo(
                stage_index=len(stages),
                stage_name=stage_name,
                base_image=base_image,
                image_name=img_name,
                tag=tag,
                sha256_digest=digest,
                is_pinned=is_pinned,
            )
            stages.append(current_stage)
            if not is_pinned:
                risk_findings.append(
                    f"Unpinned Docker base image '{base_image}' without '@sha256:' digest in {rel_path}"
                )
            continue

        if current_stage is None:
            continue

        current_stage.instructions.append({"instruction": cmd, "argument": arg})
        if cmd == "EXPOSE":
            current_stage.exposed_ports.extend(arg.split())
        elif cmd == "HEALTHCHECK":
            current_stage.healthcheck = arg
        elif cmd == "ENTRYPOINT":
            current_stage.entrypoint = arg
        elif cmd == "CMD":
            current_stage.cmd = arg
        elif cmd == "ENV":
            for pair in re.findall(r"([A-Za-z_][A-Za-z0-9_]*)=([^\s]+)", arg):
                current_stage.env_vars[pair[0]] = pair[1].strip("\"'")
        elif cmd == "ARG":
            if "=" in arg:
                k, v = arg.split("=", 1)
                current_stage.args[k.strip()] = v.strip()
            else:
                current_stage.args[arg.strip()] = ""

    return DockerfileInfo(
        file_path=rel_path,
        sha256_hash=file_hash,
        stages=stages,
        risk_findings=risk_findings,
    )


def parse_docker_compose(path: Path, rel_path: str) -> DockerComposeInfo:
    """Parse docker-compose*.yml topology, networks, volumes, depends_on, and digests."""
    raw_bytes = path.read_bytes()
    file_hash = compute_sha256_bytes(raw_bytes)
    data = yaml.safe_load(raw_bytes.decode("utf-8", errors="replace")) or {}

    services: list[ComposeServiceInfo] = []
    risk_findings: list[str] = []

    raw_services = data.get("services") or {}
    for svc_name in sorted(raw_services.keys()):
        svc = raw_services[svc_name] or {}
        image = str(svc.get("image", "") or "")
        _, _, digest, is_pinned = _parse_image_ref(image) if image else ("", "", "", False)

        build_cfg = svc.get("build")
        build_context = ""
        dockerfile = ""
        if isinstance(build_cfg, str):
            build_context = build_cfg
        elif isinstance(build_cfg, dict):
            build_context = str(build_cfg.get("context", ""))
            dockerfile = str(build_cfg.get("dockerfile", ""))

        if image and not is_pinned:
            risk_findings.append(
                f"Unpinned Compose service image '{image}' for service '{svc_name}' without '@sha256:' digest in {rel_path}"
            )

        env_raw = svc.get("environment") or {}
        env_dict: dict[str, str] = {}
        if isinstance(env_raw, dict):
            env_dict = {str(k): str(v) for k, v in env_raw.items()}
        elif isinstance(env_raw, list):
            for item in env_raw:
                if "=" in str(item):
                    k, v = str(item).split("=", 1)
                    env_dict[k] = v
                else:
                    env_dict[str(item)] = ""

        depends_raw = svc.get("depends_on") or []
        depends_list: list[str] = []
        if isinstance(depends_raw, list):
            depends_list = [str(d) for d in depends_raw]
        elif isinstance(depends_raw, dict):
            depends_list = sorted(str(k) for k in depends_raw.keys())

        networks_raw = svc.get("networks") or []
        if isinstance(networks_raw, dict):
            networks_list = sorted(str(k) for k in networks_raw.keys())
        elif isinstance(networks_raw, list):
            networks_list = [str(n) for n in networks_raw]
        else:
            networks_list = []

        hc = svc.get("healthcheck")
        hc_str = json.dumps(hc, sort_keys=True) if isinstance(hc, dict) else str(hc or "")

        services.append(
            ComposeServiceInfo(
                name=str(svc_name),
                image=image,
                image_sha256=digest,
                is_image_pinned=is_pinned,
                build_context=build_context,
                dockerfile=dockerfile,
                ports=[str(p) for p in (svc.get("ports") or [])],
                environment=env_dict,
                networks=networks_list,
                volumes=[str(v) for v in (svc.get("volumes") or [])],
                depends_on=depends_list,
                healthcheck=hc_str,
            )
        )

    top_networks = sorted((data.get("networks") or {}).keys()) if isinstance(data.get("networks"), dict) else []
    top_volumes = sorted((data.get("volumes") or {}).keys()) if isinstance(data.get("volumes"), dict) else []

    return DockerComposeInfo(
        file_path=rel_path,
        sha256_hash=file_hash,
        services=services,
        networks=top_networks,
        volumes=top_volumes,
        risk_findings=risk_findings,
    )


def inspect_oci_manifest_or_tar(path: Path, rel_path: str) -> list[OciImageManifestInfo]:
    """Inspect local OCI/Docker save tarballs or manifest.json files offline."""
    results: list[OciImageManifestInfo] = []
    if path.suffix.lower() == ".tar":
        try:
            with tarfile.open(path, "r") as tf:
                if "manifest.json" in tf.getnames():
                    f = tf.extractfile("manifest.json")
                    if f is not None:
                        entries = json.loads(f.read().decode("utf-8", errors="replace"))
                        for entry in entries:
                            results.append(
                                OciImageManifestInfo(
                                    source_path=rel_path,
                                    repo_tags=entry.get("RepoTags") or [],
                                    config_digest=str(entry.get("Config", "")),
                                    layer_digests=[str(l) for l in (entry.get("Layers") or [])],
                                )
                            )
        except Exception:
            pass
    elif path.name == "manifest.json":
        try:
            entries = json.loads(path.read_text(encoding="utf-8", errors="replace"))
            if isinstance(entries, list):
                for entry in entries:
                    if isinstance(entry, dict) and ("Config" in entry or "Layers" in entry):
                        results.append(
                            OciImageManifestInfo(
                                source_path=rel_path,
                                repo_tags=entry.get("RepoTags") or [],
                                config_digest=str(entry.get("Config", "")),
                                layer_digests=[str(l) for l in (entry.get("Layers") or [])],
                            )
                        )
        except Exception:
            pass
    return results


def parse_build_manifest(path: Path, rel_path: str) -> BuildManifestInfo | None:
    """Parse common enterprise build manifests deterministically."""
    name = path.name
    lower = name.lower()
    text = path.read_text(encoding="utf-8", errors="replace")

    if lower == "package.json":
        try:
            data = json.loads(text)
            deps = sorted(list((data.get("dependencies") or {}).keys()) + list((data.get("devDependencies") or {}).keys()))
            return BuildManifestInfo(
                file_path=rel_path,
                ecosystem="npm",
                project_name=str(data.get("name", "")),
                version=str(data.get("version", "")),
                dependencies=deps,
            )
        except Exception:
            return None

    if lower == "requirements.txt":
        deps = []
        for line in text.splitlines():
            s = line.strip()
            if s and not s.startswith("#"):
                deps.append(s)
        return BuildManifestInfo(file_path=rel_path, ecosystem="pip", dependencies=sorted(deps))

    if lower == "pyproject.toml":
        try:
            data = toml.loads(text)
            proj = data.get("project") or {}
            deps = sorted(str(d) for d in (proj.get("dependencies") or []))
            return BuildManifestInfo(
                file_path=rel_path,
                ecosystem="pip",
                project_name=str(proj.get("name", "")),
                version=str(proj.get("version", "")),
                dependencies=deps,
            )
        except Exception:
            return None

    if lower == "pom.xml":
        try:
            root = ET.fromstring(text)
            ns = ""
            if root.tag.startswith("{"):
                ns = root.tag.split("}")[0] + "}"
            art = root.findtext(f"{ns}artifactId") or ""
            ver = root.findtext(f"{ns}version") or ""
            deps = []
            for dep in root.findall(f".//{ns}dependency"):
                g = dep.findtext(f"{ns}groupId") or ""
                a = dep.findtext(f"{ns}artifactId") or ""
                if a:
                    deps.append(f"{g}:{a}" if g else a)
            return BuildManifestInfo(
                file_path=rel_path,
                ecosystem="maven",
                project_name=art,
                version=ver,
                dependencies=sorted(set(deps)),
            )
        except Exception:
            return None

    if lower.endswith(".csproj"):
        try:
            root = ET.fromstring(text)
            deps = []
            for pkg in root.findall(".//PackageReference"):
                inc = pkg.attrib.get("Include")
                if inc:
                    deps.append(inc)
            return BuildManifestInfo(
                file_path=rel_path,
                ecosystem="dotnet",
                project_name=path.stem,
                dependencies=sorted(set(deps)),
            )
        except Exception:
            return None

    if lower == "go.mod":
        mod_name = ""
        deps: list[str] = []
        for line in text.splitlines():
            s = line.strip()
            if s.startswith("module "):
                mod_name = s.split(None, 1)[1].strip()
            elif s and not s.startswith(("module ", "go ", "require (", ")", "//")):
                parts = s.replace("require ", "").split()
                if len(parts) >= 1 and "." in parts[0]:
                    deps.append(parts[0])
        return BuildManifestInfo(file_path=rel_path, ecosystem="go", project_name=mod_name, dependencies=sorted(set(deps)))

    if lower == "composer.json":
        try:
            data = json.loads(text)
            deps = sorted(str(k) for k in (data.get("require") or {}).keys())
            return BuildManifestInfo(
                file_path=rel_path,
                ecosystem="composer",
                project_name=str(data.get("name", "")),
                dependencies=deps,
            )
        except Exception:
            return None

    if lower == "gemfile":
        deps = re.findall(r"""gem\s+['"]([^'"]+)['"]""", text)
        return BuildManifestInfo(file_path=rel_path, ecosystem="bundler", dependencies=sorted(set(deps)))

    if lower == "cargo.toml":
        try:
            data = toml.loads(text)
            pkg = data.get("package") or {}
            deps = sorted(str(k) for k in (data.get("dependencies") or {}).keys())
            return BuildManifestInfo(
                file_path=rel_path,
                ecosystem="cargo",
                project_name=str(pkg.get("name", "")),
                version=str(pkg.get("version", "")),
                dependencies=deps,
            )
        except Exception:
            return None

    return None


def _extract_identifier(node: Node, source_bytes: bytes) -> str:
    """Extract primary name identifier from an AST node."""
    name_node = node.child_by_field_name("name")
    if name_node is not None:
        return _node_text(name_node, source_bytes).strip()
    for child in node.children:
        if child.type in ("identifier", "type_identifier", "property_identifier", "simple_identifier"):
            return _node_text(child, source_bytes).strip()
    return ""


def _extract_docstring_near(node: Node, source_bytes: bytes, lines: list[str]) -> str:
    """Extract Python/JS/Java/C# docstring or leading comment block."""
    # Check first child string literal (Python docstring)
    body = node.child_by_field_name("body")
    if body is not None and body.children:
        first = body.children[0]
        if first.type == "expression_statement" and first.children:
            inner = first.children[0]
            if inner.type == "string":
                return _node_text(inner, source_bytes).strip("\"' \n")
    # Check preceding comment lines
    start_row = node.start_point[0]
    collected: list[str] = []
    idx = start_row - 1
    while idx >= 0 and len(collected) < 8:
        stripped = lines[idx].strip()
        if stripped.startswith(("//", "#", "/*", "*", "///")):
            cleaned = stripped.lstrip("/*# ").rstrip("*/").strip()
            if cleaned:
                collected.append(cleaned)
            idx -= 1
        elif stripped.startswith(("@", "[")) and not collected:
            idx -= 1
        else:
            break
    collected.reverse()
    return " ".join(collected)


def _extract_decorators(node: Node, source_bytes: bytes, lines: list[str]) -> list[str]:
    """Extract decorators/annotations/attributes from AST or preceding lines."""
    decs: list[str] = []
    if node.parent and node.parent.type == "decorated_definition":
        for child in node.parent.children:
            if child.type == "decorator":
                decs.append(_node_text(child, source_bytes).strip())
    for child in node.children:
        if child.type in ("modifiers", "attribute_list", "marker_annotation", "annotation"):
            for sub in _walk_tree(child):
                if sub.type in ("annotation", "marker_annotation", "attribute"):
                    decs.append(_node_text(sub, source_bytes).strip())
    if not decs:
        row = node.start_point[0] - 1
        while row >= 0 and len(decs) < 6:
            s = lines[row].strip()
            if s.startswith(("@", "[", "#[")):
                decs.append(s)
                row -= 1
            else:
                break
        decs.reverse()
    return decs


def _infer_class_kind(node: Node) -> str:
    """Map tree-sitter class-like node types to canonical UML kinds."""
    nt = node.type
    if "interface" in nt:
        return "interface"
    if "struct" in nt:
        return "struct"
    if "enum" in nt:
        return "enum"
    if "trait" in nt:
        return "trait"
    if "record" in nt:
        return "record"
    if "module" in nt:
        return "module"
    return "class"


def _extract_class_bases(node: Node, source_bytes: bytes, language: str) -> list[str]:
    """Extract extends/implements/base-class/trait/embedded-struct names across polyglot ASTs."""
    header_parts: list[str] = []
    # Collect header text up to the body opening brace/colon
    body = node.child_by_field_name("body")
    if body is not None and body.start_byte > node.start_byte:
        header = source_bytes[node.start_byte : body.start_byte].decode("utf-8", errors="replace")
    else:
        raw = _node_text(node, source_bytes)
        header = raw.split("{", 1)[0].split("\n", 1)[0]
    header_one_line = " ".join(header.split())

    bases: list[str] = []

    def _split_types(chunk: str) -> list[str]:
        # Strip generic angle brackets cleanly at shallow nesting
        cleaned = re.sub(r"<[^>]*>", "", chunk)
        cleaned = re.sub(r"\([^)]*\)", "", cleaned)
        out: list[str] = []
        for item in cleaned.split(","):
            tok = item.strip().split()[0] if item.strip() else ""
            tok = tok.strip(":;{}[]()").lstrip("*&")
            if tok and re.match(r"^[A-Za-z_][A-Za-z0-9_.]*$", tok):
                if tok.lower() not in ("where", "public", "private", "protected", "class", "interface", "extends", "implements", "with"):
                    out.append(tok)
        return out

    if language == "python":
        m = re.search(r"\bclass\s+[A-Za-z_][A-Za-z0-9_]*\s*\(([^)]+)\)", header_one_line)
        if m:
            for item in m.group(1).split(","):
                tok = item.strip()
                if "=" in tok or not tok:
                    continue
                tok = tok.split("[", 1)[0].strip()
                if re.match(r"^[A-Za-z_][A-Za-z0-9_.]*$", tok):
                    bases.append(tok)
    elif language in ("java", "javascript", "typescript", "tsx", "php"):
        header_no_generics = re.sub(r"<[^>]*>", "", header_one_line)
        for kw in ("extends", "implements"):
            m = re.search(rf"\b{kw}\s+([^{{;]+?)(?=\s+(?:extends|implements)\b|\s*$)", header_no_generics)
            if m:
                bases.extend(_split_types(m.group(1)))
    elif language in ("csharp", "kotlin"):
        m = re.search(r":\s*([^{;]+?)(?=\bwhere\b|$)", header_one_line)
        if m:
            bases.extend(_split_types(m.group(1)))
    elif language == "scala":
        m = re.search(r"\b(?:extends|with)\s+([^{]+)", header_one_line)
        if m:
            for seg in re.split(r"\bwith\b", m.group(1)):
                bases.extend(_split_types(seg))
    elif language == "ruby":
        m = re.search(r"<\s*([A-Za-z_][A-Za-z0-9_:]*)", header_one_line)
        if m:
            bases.append(m.group(1))
    elif language == "cpp":
        m = re.search(r":\s*([^{;]+)", header_one_line)
        if m:
            for seg in m.group(1).split(","):
                tok = seg.strip().split()[-1] if seg.strip() else ""
                if tok and re.match(r"^[A-Za-z_][A-Za-z0-9_:]*$", tok):
                    bases.append(tok)
    elif language == "rust":
        m = re.search(r"\bimpl(?:<[^>]*>)?\s+([A-Za-z_][A-Za-z0-9_:<>]*)\s+for\s+", header_one_line)
        if m:
            bases.extend(_split_types(m.group(1)))
    elif language == "go":
        # Struct embedding: lines containing only a type identifier inside struct { ... }
        raw = _node_text(node, source_bytes)
        if "struct" in raw and "{" in raw:
            inner = raw.split("{", 1)[1].rsplit("}", 1)[0]
            for ln in inner.splitlines():
                s = ln.strip().split("//", 1)[0].strip()
                if s and " " not in s and "\t" not in s and re.match(r"^\*?[A-Za-z_][A-Za-z0-9_.]*$", s):
                    bases.append(s.lstrip("*"))

    # Deduplicate while preserving declaration order
    seen: set[str] = set()
    ordered: list[str] = []
    for b in bases:
        if b not in seen:
            seen.add(b)
            ordered.append(b)
    return ordered


def _extract_class_fields(node: Node, source_bytes: bytes) -> list[ParameterInfo]:
    """Extract concise field/property declarations from a class/struct body."""
    fields: list[ParameterInfo] = []
    body = node.child_by_field_name("body")
    if body is None:
        return fields
    field_node_types = {
        "field_declaration",
        "property_declaration",
        "public_field_definition",
        "property_signature",
        "class_field",
        "annotated_assignment",
    }
    for child in body.children:
        if child.type in field_node_types:
            ftxt = " ".join(_node_text(child, source_bytes).split()).strip(";")
            if ftxt and len(ftxt) <= 100:
                fields.append(ParameterInfo(name=ftxt))
        if len(fields) >= 25:
            break
    return fields


def _extract_sql_refs_from_text(
    text: str,
    rel_path: str,
    base_line: int = 1,
    fn_name: str = "",
) -> list[SqlReferenceInfo]:
    """Extract SQL table read/write references from SQL files or inline code strings."""
    refs: list[SqlReferenceInfo] = []
    seen: set[tuple[str, str, int]] = set()
    for op, pat in SQL_DML_PATTERNS:
        for m in pat.finditer(text):
            tbl = m.group(1).strip().strip("`\"'[]")
            tbl_short = tbl.split(".")[-1].lower()
            if not tbl or tbl_short in SQL_STOPWORDS or len(tbl) < 2:
                continue
            line_no = base_line + text[: m.start()].count("\n")
            key = (tbl, op, line_no)
            if key not in seen:
                seen.add(key)
                refs.append(
                    SqlReferenceInfo(
                        table_name=tbl,
                        operation=op,
                        file_path=rel_path,
                        line=line_no,
                        function_name=fn_name,
                    )
                )
    return refs


def _summarize_statement(kind: str, code: str, callee: str, sql_tables: list[str]) -> str:
    """Build a deterministic plain-English business/functional summary for a statement."""
    if kind == "validation":
        return f"Validates input/precondition: {code[:100]}"
    if kind == "db_query":
        tbl_txt = f" on table(s) {', '.join(sql_tables)}" if sql_tables else ""
        return f"Executes database query/operation{tbl_txt}: {code[:90]}"
    if kind == "http_call":
        return f"Invokes external/downstream HTTP endpoint via `{callee or 'http client'}`"
    if kind == "event_publish":
        return f"Publishes asynchronous event/message via `{callee or 'broker'}`"
    if kind == "state_mutation":
        tbl_txt = f" affecting {', '.join(sql_tables)}" if sql_tables else ""
        return f"Persists/mutates state via `{callee or 'repository'}`{tbl_txt}"
    if kind == "conditional":
        return f"Evaluates business branch condition: {code[:100]}"
    if kind == "loop":
        return f"Iterates over collection/range: {code[:100]}"
    if kind == "throw":
        return f"Raises error/exception to abort flow: {code[:100]}"
    if kind == "return":
        return f"Returns result to caller: {code[:100]}"
    if kind == "try_catch":
        return f"Enters error-handling boundary: {code[:90]}"
    if kind == "call":
        return f"Calls `{callee}`" if callee else f"Executes call: {code[:90]}"
    if kind == "assign":
        lhs = code.split("=", 1)[0].strip()[:40]
        return f"Computes/assigns `{lhs}`" + (f" using `{callee}`" if callee else "")
    return f"Executes statement: {code[:90]}"


def _classify_statement(node_type: str, text: str, callee: str, sql_tables: list[str]) -> str:
    """Classify a single AST statement node by its functional semantics."""
    low = text.lower()
    low_callee = callee.lower()
    if any(k in node_type for k in ("return",)):
        return "return"
    if any(k in node_type for k in ("throw", "raise")):
        return "throw"
    if any(k in node_type for k in ("try", "catch", "except")):
        return "try_catch"
    if node_type in ("if_statement", "elif_clause", "switch_statement", "switch_expression", "if_expression", "match_expression", "when_expression", "unless", "case"):
        if re.search(r"\b(raise|throw|return\s+none|return\s+err|httpexception|badrequest|unauthorized)\b", low):
            return "validation"
        return "conditional"
    if any(k in node_type for k in ("for", "while", "loop", "foreach", "enhanced_for")):
        return "loop"
    if sql_tables or any(k in low_callee for k in ("query", "prepare", "select", "findby", "findall", "getby")):
        if any(k in low for k in ("insert ", "update ", "delete ")) or any(k in low_callee for k in ("save", "insert", "update", "delete", "persist", "commit")):
            return "state_mutation"
        return "db_query"
    if any(k in low_callee for k in ("fetch", "axios", "requests.", "httpx.", "resttemplate", "webclient", "httpclient", "http.get", "http.post")):
        return "http_call"
    if any(k in low_callee for k in ("publish", "emit", "kafka", "rabbit", "sendmessage", "apply_async", ".delay")):
        return "event_publish"
    if any(k in low_callee for k in ("save", "insert", "update", "delete", "commit", "persist", "create", "execute", "add", "remove")):
        return "state_mutation"
    if any(k in low_callee for k in ("validate", "check", "verify", "assert", "ensure", "parse")):
        return "validation"
    if "=" in text and not text.strip().startswith(("==", "!=")) and any(k in node_type for k in ("assign", "variable", "lexical", "local_declaration", "short_var")):
        return "assign"
    if callee:
        return "call"
    return "expression"


def _extract_statements_from_body(
    fn_node: Node,
    source_bytes: bytes,
    spec_name: str,
    rel_path: str,
    fn_name: str,
    max_statements: int = 80,
) -> tuple[list[StatementInfo], list[str]]:
    """Walk a function body in source execution order to capture statement-level traces."""
    spec = LANGUAGE_SPECS[spec_name]
    body = fn_node.child_by_field_name("body") or fn_node
    statements: list[StatementInfo] = []
    ordered_calls: list[str] = []

    container_types = {
        "block", "statement_block", "compound_statement", "suite", "body",
        "if_statement", "else_clause", "elif_clause", "try_statement", "except_clause",
        "catch_clause", "finally_clause", "for_statement", "while_statement",
        "enhanced_for_statement", "foreach_statement", "switch_statement",
        "switch_expression", "case_clause", "if_expression", "when_expression",
        "match_expression", "match_arm", "consequence", "alternative",
    }
    leaf_stmt_types = {
        "expression_statement", "return_statement", "throw_statement", "raise_statement",
        "assignment", "augmented_assignment", "local_variable_declaration",
        "variable_declaration", "lexical_declaration", "short_var_declaration",
        "local_declaration_statement", "assignment_statement", "call_expression",
        "assert_statement", "delete_statement", "defer_statement", "go_statement",
        "yield_statement", "await_expression", "declaration",
    }

    def _first_call_in(n: Node) -> str:
        for sub in _walk_tree(n):
            if sub.type in spec.call_node_types:
                c = _node_text(sub, source_bytes).split("(", 1)[0].strip()
                if c and len(c) < 120:
                    return c
        return ""

    def _record_node(n: Node, force_kind: str | None = None) -> None:
        if len(statements) >= max_statements:
            return
        raw = _node_text(n, source_bytes).strip()
        if not raw:
            return
        first_line = raw.splitlines()[0].strip()[:140]
        # Skip pure docstrings as first statement in Python
        if n.type == "expression_statement" and n.children and n.children[0].type == "string":
            return
        callee = _first_call_in(n)
        if callee:
            ordered_calls.append(callee)
        sql_refs = _extract_sql_refs_from_text(raw, rel_path, base_line=n.start_point[0] + 1, fn_name=fn_name)
        sql_tables = sorted({r.table_name for r in sql_refs})
        kind = force_kind or _classify_statement(n.type, first_line, callee, sql_tables)
        summary = _summarize_statement(kind, first_line, callee, sql_tables)
        statements.append(
            StatementInfo(
                line=n.start_point[0] + 1,
                kind=kind,
                code=first_line,
                summary=summary,
                callee=callee,
                sql_tables=sql_tables,
            )
        )

    def _visit(n: Node) -> None:
        if len(statements) >= max_statements:
            return
        # Skip nested function/class definitions when walking outer function statements
        if n is not body and n.type in (spec.function_node_types + spec.class_node_types):
            return
        if n.type in ("comment", "line_comment", "block_comment", "{", "}", ";"):
            return

        if n.type in ("if_statement", "elif_clause", "switch_statement", "switch_expression", "if_expression", "when_expression", "match_expression"):
            header = _node_text(n, source_bytes).splitlines()[0].strip()[:140]
            cond_kind = "validation" if re.search(r"\b(raise|throw|return\s+none|return\s+err|httpexception|badrequest|unauthorized)\b", _node_text(n, source_bytes).lower()[:240]) else "conditional"
            statements.append(
                StatementInfo(
                    line=n.start_point[0] + 1,
                    kind=cond_kind,
                    code=header,
                    summary=_summarize_statement(cond_kind, header, "", []),
                )
            )
            for child in n.children:
                if child.type in container_types or child.type in leaf_stmt_types:
                    _visit(child)
            return

        if any(k in n.type for k in ("for_statement", "while_statement", "enhanced_for", "foreach")):
            header = _node_text(n, source_bytes).splitlines()[0].strip()[:140]
            statements.append(
                StatementInfo(
                    line=n.start_point[0] + 1,
                    kind="loop",
                    code=header,
                    summary=_summarize_statement("loop", header, "", []),
                )
            )
            for child in n.children:
                if child.type in container_types or child.type in leaf_stmt_types:
                    _visit(child)
            return

        if n.type == "try_statement":
            statements.append(
                StatementInfo(
                    line=n.start_point[0] + 1,
                    kind="try_catch",
                    code="try",
                    summary="Enters error-handling boundary",
                )
            )
            for child in n.children:
                _visit(child)
            return

        if n.type in container_types or n is body:
            for child in n.children:
                _visit(child)
            return

        if n.type in leaf_stmt_types:
            _record_node(n)
            return

    _visit(body)

    # Also capture any calls in order from the whole function body that weren't in top-level statements
    if not ordered_calls:
        for sub in _walk_tree(body):
            if sub.type in spec.call_node_types:
                c = _node_text(sub, source_bytes).split("(", 1)[0].strip()
                if c and len(c) < 120:
                    ordered_calls.append(c)

    return statements, ordered_calls


def _redact_config_value(key: str, val: Any) -> tuple[str, bool]:
    """Deterministically redact sensitive configuration values while preserving keys."""
    sval = str(val)
    if SECRET_KEY_RE.search(key) and sval and not sval.startswith(("${", "{{", "<")):
        return "***REDACTED***", True
    return sval[:120], False


def _flatten_config_dict(obj: Any, prefix: str = "", fmt: str = "") -> list[ConfigEntryInfo]:
    """Flatten nested JSON/TOML/YAML config objects into ConfigEntryInfo items."""
    entries: list[ConfigEntryInfo] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            full_k = f"{prefix}.{k}" if prefix else str(k)
            if isinstance(v, (dict, list)):
                entries.extend(_flatten_config_dict(v, full_k, fmt))
            else:
                rval, is_red = _redact_config_value(full_k, v)
                entries.append(ConfigEntryInfo(key=full_k, value=rval, source_format=fmt, is_redacted=is_red))
            if len(entries) >= 150:
                break
    elif isinstance(obj, list):
        if len(obj) <= 10 and all(not isinstance(x, (dict, list)) for x in obj):
            rval, is_red = _redact_config_value(prefix, ", ".join(str(x) for x in obj))
            entries.append(ConfigEntryInfo(key=prefix, value=rval, source_format=fmt, is_redacted=is_red))
        else:
            entries.append(ConfigEntryInfo(key=prefix, value=f"[{len(obj)} items]", source_format=fmt))
    return entries[:150]


def _extract_config_entries(text: str, language: str) -> list[ConfigEntryInfo]:
    """Parse JSON, TOML, INI/properties, XML, YAML, and ENV config files deterministically."""
    if language == "json":
        try:
            data = json.loads(text)
            return _flatten_config_dict(data, fmt="json")
        except Exception:
            return []
    if language == "toml":
        try:
            data = toml.loads(text)
            return _flatten_config_dict(data, fmt="toml")
        except Exception:
            return []
    if language == "yaml":
        try:
            docs = list(yaml.safe_load_all(text))
            out: list[ConfigEntryInfo] = []
            for doc in docs:
                if isinstance(doc, dict):
                    out.extend(_flatten_config_dict(doc, fmt="yaml"))
            return out[:150]
        except Exception:
            return []
    if language in ("ini", "env"):
        entries: list[ConfigEntryInfo] = []
        section = ""
        for raw in text.splitlines():
            s = raw.strip()
            if not s or s.startswith(("#", ";")):
                continue
            if language == "ini" and s.startswith("[") and s.endswith("]"):
                section = s[1:-1].strip()
                continue
            if "=" in s:
                k, v = s.split("=", 1)
                key = f"{section}.{k.strip()}" if section else k.strip()
                rval, is_red = _redact_config_value(key, v.strip().strip("\"'"))
                entries.append(ConfigEntryInfo(key=key, value=rval, source_format=language, is_redacted=is_red))
            if len(entries) >= 150:
                break
        return entries
    if language == "xml":
        try:
            root = ET.fromstring(text)
            entries = []
            for elem in list(root.iter())[:120]:
                tag = elem.tag.split("}", 1)[-1]
                val = (elem.text or "").strip()
                if val:
                    rval, is_red = _redact_config_value(tag, val)
                    entries.append(ConfigEntryInfo(key=tag, value=rval, source_format="xml", is_redacted=is_red))
                for ak, av in elem.attrib.items():
                    key = f"{tag}@{ak}"
                    rval, is_red = _redact_config_value(key, av)
                    entries.append(ConfigEntryInfo(key=key, value=rval, source_format="xml", is_redacted=is_red))
            return entries[:150]
        except Exception:
            return []
    return []


def _clean_fn_identifier(candidate: str, fallback_line: int) -> str:
    """Sanitize an inferred function/callback name to a valid identifier (no CSS/HTML/newlines)."""
    cleaned = candidate.strip()
    if not cleaned or any(ch in cleaned for ch in ("\n", "\r", ";", "{", "}", "#", ":", ",")):
        return f"anon_{fallback_line}"
    if re.match(r"^[A-Za-z_][A-Za-z0-9_]{0,59}$", cleaned):
        return cleaned
    return f"anon_{fallback_line}"


def _infer_semantic_fn_name(node: Node, source_bytes: bytes) -> str:
    """Infer a meaningful name for anonymous arrow/callback functions from parent AST context."""
    line_no = node.start_point[0] + 1
    parent = node.parent
    if parent is not None:
        if parent.type in ("variable_declarator", "pair", "property_assignment", "public_field_definition"):
            pname = _extract_identifier(parent, source_bytes)
            if pname:
                return _clean_fn_identifier(pname, line_no)
        if parent.type == "arguments" and parent.parent is not None:
            call_node = parent.parent
            call_txt = _node_text(call_node, source_bytes).split("(", 1)[0].strip()
            short_call = call_txt.split(".")[-1].strip()
            if not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", short_call):
                return f"anon_{line_no}"
            m_arg = re.search(r"""['"](/[A-Za-z0-9_./:-]{1,40})['"]""", _node_text(parent, source_bytes))
            if short_call and m_arg:
                slug = re.sub(r"[^a-zA-Z0-9]+", "_", m_arg.group(1)).strip("_")
                return _clean_fn_identifier(f"{short_call}_{slug}"[:60], line_no)
            if short_call:
                return _clean_fn_identifier(f"{short_call}_cb_{line_no}"[:60], line_no)
        if parent.type in ("assignment_expression", "assignment"):
            left = parent.child_by_field_name("left")
            if left is not None:
                ltxt = _node_text(left, source_bytes).strip().split(".")[-1]
                if re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", ltxt):
                    return _clean_fn_identifier(ltxt, line_no)
    return f"anon_{line_no}"


def _analyze_function_body(node: Node, source_bytes: bytes, spec_name: str, lines: list[str], rel_path: str = "") -> FunctionInfo:
    """Extract detailed AST metadata for a function/method node."""
    spec = LANGUAGE_SPECS[spec_name]
    fn_name = _extract_identifier(node, source_bytes) or _infer_semantic_fn_name(node, source_bytes)
    fn_text = _node_text(node, source_bytes)
    decorators = _extract_decorators(node, source_bytes, lines)
    docstring = _extract_docstring_near(node, source_bytes, lines)

    calls: list[str] = []
    conditionals: list[str] = []
    exceptions: list[str] = []
    for sub in _walk_tree(node):
        if sub.type in spec.call_node_types:
            call_txt = _node_text(sub, source_bytes).split("(", 1)[0].strip()
            if call_txt and len(call_txt) < 120:
                calls.append(call_txt)
        elif sub.type in spec.conditional_node_types:
            cond_line = _node_text(sub, source_bytes).splitlines()[0].strip()[:120]
            conditionals.append(cond_line)
        elif sub.type in spec.exception_node_types:
            exc_line = _node_text(sub, source_bytes).splitlines()[0].strip()[:120]
            exceptions.append(exc_line)

    guard_clauses = [
        line.strip()[:120]
        for line in fn_text.splitlines()
        if re.search(r"\b(if\s+.*(raise|throw|return\s+None|return\s+err|HTTPException|BadRequest|Unauthorized))\b", line)
    ]
    state_mutations = [
        c for c in calls if any(k in c.lower() for k in ("save", "insert", "update", "delete", "commit", "persist", "create", "execute"))
    ]
    outbound_calls = [
        c for c in calls if any(k in c.lower() for k in ("fetch", "axios", "requests.", "httpx.", "http", "resttemplate", "webclient", "httpclient"))
    ]
    published_events = [
        c for c in calls if any(k in c.lower() for k in ("publish", "emit", "send", "kafka", "rabbit", "delay", "apply_async"))
    ]
    dynamic = [name for name, pat in DYNAMIC_CONSTRUCT_PATTERNS if pat.search(fn_text)]

    params: list[ParameterInfo] = []
    params_node = node.child_by_field_name("parameters")
    if params_node is not None:
        for ch in params_node.children:
            if ch.type in ("identifier", "typed_parameter", "typed_default_parameter", "formal_parameter", "parameter", "parameter_declaration"):
                ptxt = _node_text(ch, source_bytes).strip()
                if ptxt and ptxt not in ("self", "cls", "(", ")", ","):
                    params.append(ParameterInfo(name=ptxt))

    statements, ordered_calls = _extract_statements_from_body(node, source_bytes, spec_name, rel_path, fn_name)

    return FunctionInfo(
        name=fn_name,
        qualified_name=fn_name,
        file_path=rel_path,
        start_line=node.start_point[0] + 1,
        end_line=node.end_point[0] + 1,
        parameters=params,
        decorators=decorators,
        docstring=docstring,
        calls=sorted(set(calls)),
        ordered_calls=ordered_calls,
        statements=statements,
        conditionals=conditionals[:15],
        exception_handlers=exceptions[:15],
        guard_clauses=guard_clauses[:10],
        state_mutations=sorted(set(state_mutations)),
        outbound_calls=sorted(set(outbound_calls)),
        published_events=sorted(set(published_events)),
        dynamic_constructs=sorted(set(dynamic)),
        is_async=("async " in fn_text.splitlines()[0]) if fn_text else False,
    )


def _join_route_path(base: str, sub: str) -> str:
    """Join class-level and method-level HTTP route segments cleanly."""
    b = base.strip().strip("/")
    s = sub.strip().strip("/")
    if not b and not s:
        return "/"
    if not b:
        return f"/{s}"
    if not s:
        return f"/{b}"
    return f"/{b}/{s}"


def _detect_frameworks_and_semantics(
    text: str,
    rel_path: str,
    language: str,
    classes: list[ClassInfo],
    functions: list[FunctionInfo],
) -> tuple[list[str], list[str], list[EndpointInfo], list[MessageTopicInfo], list[DatabaseEntityInfo], list[InfraResourceInfo]]:
    """Deterministically detect frameworks, stereotypes, endpoints, topics, DB entities, and infra."""
    frameworks: set[str] = set()
    stereotypes: set[str] = set()
    endpoints: list[EndpointInfo] = []
    topics: list[MessageTopicInfo] = []
    db_entities: list[DatabaseEntityInfo] = []
    infra_resources: list[InfraResourceInfo] = []

    # Java / Spring Boot / Quarkus / JPA
    if language in ("java", "kotlin"):
        if "@RestController" in text or "@Controller" in text or "@RequestMapping" in text:
            frameworks.add("Spring Boot")
            stereotypes.add("API_Controller")
        if "@Service" in text:
            frameworks.add("Spring Boot")
            stereotypes.add("Service_Layer")
        if "@Repository" in text or "JpaRepository" in text:
            frameworks.add("Spring Data JPA")
            stereotypes.add("ORM_Entity")
        if "@Entity" in text or "@Table" in text:
            frameworks.add("Hibernate/JPA")
            stereotypes.add("ORM_Entity")
        if "@KafkaListener" in text or "KafkaTemplate" in text:
            frameworks.add("Apache Kafka")
            stereotypes.add("Message_Broker")
        if "io.quarkus" in text:
            frameworks.add("Quarkus")

        # Extract class-level @RequestMapping base path (e.g., @RequestMapping("/v1/orders"))
        spring_base = ""
        cls_rm = re.search(r"""@RequestMapping\s*\(\s*(?:value\s*=\s*)?['"]([^'"]+)['"]\s*\)\s*(?:public\s+)?(?:class|interface)""", text)
        if cls_rm:
            spring_base = cls_rm.group(1).strip()

        for m in re.finditer(r"""@(GetMapping|PostMapping|PutMapping|DeleteMapping|PatchMapping)\s*\(\s*(?:value\s*=\s*)?['"]([^'"]+)['"]""", text):
            http_m = m.group(1).replace("Mapping", "").upper()
            line_no = text[: m.start()].count("\n") + 1
            full_path = _join_route_path(spring_base, m.group(2))
            endpoints.append(EndpointInfo(method=http_m, path=full_path, handler_name=_find_next_fn_name(functions, line_no), qualified_handler="", file_path=rel_path, line=line_no, framework="Spring Boot"))

        for m in re.finditer(r"""@KafkaListener\s*\([^)]*topics\s*=\s*['"]([^'"]+)['"]""", text):
            line_no = text[: m.start()].count("\n") + 1
            topics.append(MessageTopicInfo(topic=m.group(1), direction="consume", broker_type="kafka", handler_name=_find_next_fn_name(functions, line_no), file_path=rel_path, line=line_no))

    # C# / ASP.NET Core / EF Core
    if language == "csharp":
        if "[ApiController]" in text or "ControllerBase" in text:
            frameworks.add("ASP.NET Core")
            stereotypes.add("API_Controller")
        if "DbContext" in text or "[Table" in text:
            frameworks.add("Entity Framework Core")
            stereotypes.add("ORM_Entity")
        if "MediatR" in text or "MassTransit" in text:
            frameworks.add("MassTransit/MediatR")
            stereotypes.add("Message_Broker")

        # Extract class-level [Route("api/billing")] base path
        dotnet_base = ""
        cls_rt = re.search(r"""\[Route\(['"]([^'"]+)['"]\)\]""", text)
        if cls_rt:
            dotnet_base = cls_rt.group(1).strip()

        for m in re.finditer(r"""\[(HttpGet|HttpPost|HttpPut|HttpDelete|HttpPatch)(?:\(['"]([^'"]*)['"]\))?\]""", text):
            line_no = text[: m.start()].count("\n") + 1
            http_m = m.group(1).replace("Http", "").upper()
            full_path = _join_route_path(dotnet_base, m.group(2) or "")
            endpoints.append(EndpointInfo(method=http_m, path=full_path, handler_name=_find_next_fn_name(functions, line_no), qualified_handler="", file_path=rel_path, line=line_no, framework="ASP.NET Core"))

    # Python / FastAPI / Django / Flask / SQLAlchemy / Celery
    if language == "python":
        if "FastAPI" in text or "APIRouter" in text:
            frameworks.add("FastAPI")
            stereotypes.add("API_Controller")
        if "Flask" in text or "@app.route" in text:
            frameworks.add("Flask")
            stereotypes.add("API_Controller")
        if "django" in text.lower() or "APIView" in text or "models.Model" in text:
            frameworks.add("Django/DRF")
        if "sqlalchemy" in text.lower() or "__tablename__" in text:
            frameworks.add("SQLAlchemy")
            stereotypes.add("ORM_Entity")
        if "@shared_task" in text or "Celery" in text:
            frameworks.add("Celery")
            stereotypes.add("Background_Worker")

        for m in re.finditer(r"""@(?:app|router)\.(get|post|put|delete|patch)\s*\(\s*['"]([^'"]+)['"]""", text):
            line_no = text[: m.start()].count("\n") + 1
            endpoints.append(EndpointInfo(method=m.group(1).upper(), path=m.group(2), handler_name=_find_next_fn_name(functions, line_no), qualified_handler="", file_path=rel_path, line=line_no, framework="FastAPI"))

        for m in re.finditer(r"""@shared_task[^\n]*\n\s*(?:async\s+)?def\s+([a-zA-Z_][a-zA-Z0-9_]*)""", text):
            line_no = text[: m.start()].count("\n") + 1
            topics.append(MessageTopicInfo(topic=f"celery.{m.group(1)}", direction="consume", broker_type="rabbitmq", handler_name=m.group(1), file_path=rel_path, line=line_no))

    # Go / Gin / Echo / Fiber / GORM
    if language == "go":
        if "gin-gonic/gin" in text or "*gin.Context" in text:
            frameworks.add("Gin")
            stereotypes.add("API_Controller")
        if "labstack/echo" in text:
            frameworks.add("Echo")
            stereotypes.add("API_Controller")
        if "gofiber/fiber" in text:
            frameworks.add("Fiber")
            stereotypes.add("API_Controller")
        if "gorm.Model" in text or "gorm.io" in text:
            frameworks.add("GORM")
            stereotypes.add("ORM_Entity")

        for m in re.finditer(r"""\.(GET|POST|PUT|DELETE|PATCH)\s*\(\s*"([^"]+)"\s*,\s*([a-zA-Z0-9_.]+)""", text):
            line_no = text[: m.start()].count("\n") + 1
            endpoints.append(EndpointInfo(method=m.group(1), path=m.group(2), handler_name=m.group(3), qualified_handler=m.group(3), file_path=rel_path, line=line_no, framework="Gin"))

    # JS / TS / React / Next.js / Astro / Angular / NestJS / Express / Prisma / SQLite / Zod
    if language in ("javascript", "typescript", "tsx"):
        lower_rel = rel_path.lower()
        if lower_rel.endswith(".astro") or "astro" in text.lower():
            frameworks.add("Astro")
            if "/api/" not in lower_rel:
                stereotypes.add("UI_Component")
        if "react" in text.lower() or "useState" in text or "useEffect" in text:
            frameworks.add("React/Next.js")
            stereotypes.add("UI_Component")
        if "@Component" in text or "@Injectable" in text:
            frameworks.add("Angular")
            stereotypes.add("UI_Component")
        if "@Controller" in text and ("@Get" in text or "@Post" in text):
            frameworks.add("NestJS")
            stereotypes.add("API_Controller")
        if "express" in text.lower() and ("app.get" in text or "router.get" in text):
            frameworks.add("Express")
            stereotypes.add("API_Controller")
        if "prisma" in text.lower() or "typeorm" in text.lower():
            frameworks.add("Prisma/TypeORM")
            stereotypes.add("ORM_Entity")
        if "better-sqlite3" in text or ".prepare(" in text:
            frameworks.add("SQLite (better-sqlite3)")
            stereotypes.add("ORM_Entity")
        if "zod" in text.lower() and "z." in text:
            frameworks.add("Zod Validation")
        if any(k in text for k in ("jose", "bcrypt", "otplib", "nodemailer")):
            frameworks.add("Auth/Security (JWT/OTP/SMTP)")

        # Path-based layer classification for modern web/full-stack repos
        if "/api/" in lower_rel or lower_rel.startswith("api/") or "controller" in lower_rel:
            stereotypes.add("API_Controller")
        elif any(seg in lower_rel for seg in ("/components/", "/pages/", "/layouts/", "/views/")):
            stereotypes.add("UI_Component")
        elif any(seg in lower_rel for seg in ("/services/", "/service/", "/lib/", "/domain/", "/business/")):
            stereotypes.add("Service_Layer")

        # Astro / Next.js App Router API endpoints: export const GET / export async function POST
        if "/api/" in lower_rel or lower_rel.startswith("api/"):
            route_path = "/" + lower_rel.split("pages/", 1)[-1].rsplit(".", 1)[0]
            for m in re.finditer(r"""export\s+(?:async\s+)?(?:function|const)\s+(GET|POST|PUT|DELETE|PATCH)\b""", text):
                line_no = text[: m.start()].count("\n") + 1
                endpoints.append(
                    EndpointInfo(
                        method=m.group(1),
                        path=route_path,
                        handler_name=m.group(1),
                        qualified_handler=f"{rel_path}:{m.group(1)}",
                        file_path=rel_path,
                        line=line_no,
                        framework="Astro/Next.js API",
                    )
                )

        # Inline SQL CREATE TABLE in TS/JS
        for m in re.finditer(r"""CREATE\s+(?:TEMP(?:ORARY)?\s+)?TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?([a-zA-Z0-9_]+)""", text, re.IGNORECASE):
            tbl = m.group(1).strip()
            if tbl.upper() not in SQL_INVALID_TABLE_NAMES:
                db_entities.append(DatabaseEntityInfo(name=tbl, table_name=tbl, kind="table", file_path=rel_path, framework="SQLite/SQL"))

        # Cloudflare Workers / Hono / itty-router / standalone fetch handler
        if re.search(r"""export\s+default\s*\{[\s\S]{0,200}\basync\s+fetch\s*\(""", text):
            frameworks.add("Cloudflare Workers")
            stereotypes.add("API_Controller")
            stereotypes.discard("UI_Component")
            endpoints.append(
                EndpointInfo(
                    method="FETCH",
                    path=f"/{Path(rel_path).stem}",
                    handler_name="fetch",
                    qualified_handler=f"{rel_path}:fetch",
                    file_path=rel_path,
                    line=1,
                    framework="Cloudflare Workers",
                )
            )
        for m in re.finditer(r"""\b(?:app|router|worker)\.(get|post|put|delete|patch)\s*\(\s*['"]([^'"]+)['"]""", text, re.IGNORECASE):
            line_no = text[: m.start()].count("\n") + 1
            stereotypes.add("API_Controller")
            endpoints.append(
                EndpointInfo(
                    method=m.group(1).upper(),
                    path=m.group(2),
                    handler_name=_find_next_fn_name(functions, line_no),
                    qualified_handler="",
                    file_path=rel_path,
                    line=line_no,
                    framework="Express/Hono",
                )
            )

        # Ensure src/lib/ files are classified as Service_Layer, not UI_Component
        if any(seg in lower_rel for seg in ("/services/", "/service/", "/lib/", "/domain/", "/business/")):
            stereotypes.discard("UI_Component")
            stereotypes.add("Service_Layer")

        # Ensure scripts/ utility/test/seed scripts are NOT misclassified as UI_Component
        if lower_rel.startswith("scripts/") or "/scripts/" in lower_rel:
            stereotypes.discard("UI_Component")
            stereotypes.add("CLI_Script")

    # PHP & Ruby
    if language == "php":
        if "Route::" in text or "Eloquent" in text:
            frameworks.add("Laravel")
        if "#[Route" in text:
            frameworks.add("Symfony")
    if language == "ruby":
        if "ApplicationController" in text or "ActiveRecord::Base" in text:
            frameworks.add("Ruby on Rails")

    # SQL DDL (SQLGlot AST first when available, supplemented by regex for procedures/triggers/dialect quirks)
    if language == "sql":
        stereotypes.add("Database_Object")
        from doc_engine.sql_analyzer import analyze_sql_with_sqlglot

        sg_res = analyze_sql_with_sqlglot(text, rel_path)
        if sg_res is not None:
            sg_entities, _ = sg_res
            for ent in sg_entities:
                if not any(d.name == ent.name and d.kind == ent.kind for d in db_entities):
                    db_entities.append(ent)
            frameworks.add("SQLGlot")
        for m in re.finditer(r"""CREATE\s+(?:TEMP(?:ORARY)?\s+)?TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?([a-zA-Z0-9_.]+)\s*\(([\s\S]*?)\);""", text, re.IGNORECASE):
            tbl = m.group(1).strip()
            if tbl.upper() not in SQL_INVALID_TABLE_NAMES and not any(d.name == tbl and d.kind == "table" for d in db_entities):
                cols: list[ParameterInfo] = []
                fks: list[dict[str, str]] = []
                for col_line in m.group(2).splitlines():
                    cs = col_line.strip().rstrip(",")
                    if not cs or cs.startswith("--"):
                        continue
                    fk_m = SQL_FK_RE.search(cs)
                    if fk_m:
                        fks.append(
                            {
                                "column": fk_m.group(1).strip("`\"[]"),
                                "ref_table": fk_m.group(2).strip("`\"[]"),
                                "ref_column": fk_m.group(3).strip("`\"[]"),
                            }
                        )
                        continue
                    upper_cs = cs.upper()
                    if upper_cs.startswith(("PRIMARY KEY", "FOREIGN KEY", "UNIQUE", "CHECK", "CONSTRAINT", "INDEX")):
                        continue
                    inline_fk = SQL_INLINE_FK_RE.search(cs)
                    if inline_fk:
                        fks.append(
                            {
                                "column": inline_fk.group(1).strip("`\"[]"),
                                "ref_table": inline_fk.group(2).strip("`\"[]"),
                                "ref_column": inline_fk.group(3).strip("`\"[]"),
                            }
                        )
                    parts = cs.split()
                    if len(parts) >= 2:
                        cols.append(ParameterInfo(name=parts[0].strip("`\"[]"), type_annotation=parts[1]))
                db_entities.append(
                    DatabaseEntityInfo(
                        name=tbl,
                        table_name=tbl,
                        kind="table",
                        file_path=rel_path,
                        columns=cols[:40],
                        foreign_keys=fks,
                        framework="SQL",
                    )
                )
        seen_sql_tbls = {d.name for d in db_entities}
        for m in re.finditer(r"""CREATE\s+(?:TEMP(?:ORARY)?\s+)?TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?([a-zA-Z0-9_.]+)""", text, re.IGNORECASE):
            tbl = m.group(1).strip()
            if tbl.upper() not in SQL_INVALID_TABLE_NAMES and tbl not in seen_sql_tbls:
                seen_sql_tbls.add(tbl)
                db_entities.append(DatabaseEntityInfo(name=tbl, table_name=tbl, kind="table", file_path=rel_path, framework="SQL"))
        for m in re.finditer(r"""CREATE\s+(?:OR\s+REPLACE\s+)?(?:MATERIALIZED\s+)?VIEW\s+(?:IF\s+NOT\s+EXISTS\s+)?([a-zA-Z0-9_.]+)""", text, re.IGNORECASE):
            vname = m.group(1).strip()
            if vname.upper() not in SQL_INVALID_TABLE_NAMES:
                db_entities.append(DatabaseEntityInfo(name=vname, table_name=vname, kind="view", file_path=rel_path, framework="SQL"))
        for m in re.finditer(r"""CREATE\s+(?:UNIQUE\s+)?INDEX\s+(?:IF\s+NOT\s+EXISTS\s+)?([a-zA-Z0-9_.]+)""", text, re.IGNORECASE):
            iname = m.group(1).strip()
            if iname.upper() not in SQL_INVALID_TABLE_NAMES:
                db_entities.append(DatabaseEntityInfo(name=iname, table_name=iname, kind="index", file_path=rel_path, framework="SQL"))
        for m in re.finditer(r"""CREATE\s+(?:OR\s+REPLACE\s+)?TRIGGER\s+(?:IF\s+NOT\s+EXISTS\s+)?([a-zA-Z0-9_.]+)""", text, re.IGNORECASE):
            tname = m.group(1).strip()
            if tname.upper() not in SQL_INVALID_TABLE_NAMES:
                db_entities.append(DatabaseEntityInfo(name=tname, table_name=tname, kind="trigger", file_path=rel_path, framework="SQL"))
        for m in re.finditer(r"""CREATE\s+(?:OR\s+REPLACE\s+)?(?:PROCEDURE|FUNCTION)\s+([a-zA-Z0-9_.]+)""", text, re.IGNORECASE):
            proc = m.group(1).strip()
            if proc.upper() not in SQL_INVALID_TABLE_NAMES:
                db_entities.append(DatabaseEntityInfo(name=proc, table_name=proc, kind="procedure", file_path=rel_path, framework="SQL"))

    # Configuration files (non-Kubernetes YAML, JSON, TOML, INI, XML, ENV)
    if language in ("json", "toml", "ini", "xml", "env"):
        stereotypes.add("Configuration")
        frameworks.add(f"Config ({language.upper()})")

    # Terraform / HCL & Kubernetes YAML
    if language == "hcl":
        frameworks.add("Terraform")
        stereotypes.add("Infrastructure_Resource")
        for m in re.finditer(r"""resource\s+"([^"]+)"\s+"([^"]+)""", text):
            infra_resources.append(InfraResourceInfo(resource_type=m.group(1), name=m.group(2), provider="terraform", file_path=rel_path))
    if language == "yaml":
        try:
            docs = list(yaml.safe_load_all(text))
            for doc in docs:
                if isinstance(doc, dict) and "kind" in doc and "metadata" in doc:
                    frameworks.add("Kubernetes")
                    stereotypes.add("Infrastructure_Resource")
                    meta = doc.get("metadata") or {}
                    infra_resources.append(
                        InfraResourceInfo(
                            resource_type=str(doc.get("kind")),
                            name=str(meta.get("name", "unnamed")),
                            provider="kubernetes",
                            file_path=rel_path,
                        )
                    )
        except Exception:
            pass

    # ORM & Data layer class extraction
    for cls in classes:
        joined_decs = " ".join(cls.decorators + cls.bases)
        if any(k in joined_decs for k in ("@Entity", "@Table", "models.Model", "Base", "DbContext", "gorm.Model", "JpaRepository", "CrudRepository", "@Repository")) or any(
            cls.name.endswith(suf) for suf in ("Repository", "Repo", "DAO", "Dao", "DbContext", "Entity", "Mapper")
        ):
            if not any(d.name == cls.name for d in db_entities):
                db_entities.append(DatabaseEntityInfo(name=cls.name, table_name=cls.name.lower(), kind="entity", file_path=rel_path, framework=", ".join(sorted(frameworks))))
            if "ORM_Entity" not in cls.stereotypes:
                cls.stereotypes.append("ORM_Entity")
            stereotypes.add("ORM_Entity")
        if any(k in joined_decs for k in ("@RestController", "[ApiController]", "@Controller")):
            if "API_Controller" not in cls.stereotypes:
                cls.stereotypes.append("API_Controller")
        if any(k in joined_decs for k in ("@Service", "Service")) or cls.name.endswith("Service"):
            if "Service_Layer" not in cls.stereotypes:
                cls.stereotypes.append("Service_Layer")
            stereotypes.add("Service_Layer")

    # Apply pluggable FrameworkAdapters (built-ins, pip entry_points, YAML rule packs)
    from doc_engine.parsers import AdapterContext, discover_adapters

    adapters = discover_adapters()
    if adapters:
        ctx = AdapterContext(
            rel_path=rel_path,
            language=language,
            text=text,
            classes=classes,
            functions=functions,
            frameworks=frameworks,
            stereotypes=stereotypes,
            endpoints=endpoints,
            message_topics=topics,
            database_entities=db_entities,
            infra_resources=infra_resources,
        )
        for adapter in adapters:
            if adapter.detect(ctx):
                adapter.enrich(ctx)

    return sorted(frameworks), sorted(stereotypes), endpoints, topics, db_entities, infra_resources


def _find_next_fn_name(functions: list[FunctionInfo], line_no: int) -> str:
    for fn in functions:
        if fn.start_line >= line_no:
            return fn.name
    return f"handler_L{line_no}"


def _parse_code_file(path: Path, rel_path: str, module_name: str, language: str) -> ParsedFile:
    """Parse a source file using tree-sitter + lizard + framework heuristics."""
    raw_bytes = path.read_bytes()
    file_hash = compute_sha256_bytes(raw_bytes)
    text = raw_bytes.decode("utf-8", errors="replace")
    lines = text.splitlines()
    spec = LANGUAGE_SPECS[language]

    # Strip <style>...</style> contents (preserving line numbers) in SFCs (.astro/.vue/.svelte)
    # so CSS rules/gradients never pollute AST function or class extraction.
    parse_bytes = raw_bytes
    if path.suffix.lower() in (".astro", ".vue", ".svelte") and "<style" in text.lower():
        sanitized_text = re.sub(
            r"(<style\b[^>]*>)([\s\S]*?)(</style>)",
            lambda m: m.group(1) + ("\n" * m.group(2).count("\n")) + m.group(3),
            text,
            flags=re.IGNORECASE,
        )
        parse_bytes = sanitized_text.encode("utf-8")

    imports: list[str] = []
    classes: list[ClassInfo] = []
    functions: list[FunctionInfo] = []
    comments: list[str] = []

    parser = get_ts_parser(language)
    if parser is not None:
        tree = parser.parse(parse_bytes)
        for node in _walk_tree(tree.root_node):
            if node.type in spec.import_node_types:
                imports.append(_node_text(node, parse_bytes).strip()[:160])
            elif node.type in spec.comment_node_types:
                c_txt = _node_text(node, parse_bytes).strip()
                if c_txt:
                    comments.append(c_txt[:200])
            elif node.type in spec.class_node_types:
                cname = _extract_identifier(node, parse_bytes) or f"Class_{node.start_point[0] + 1}"
                classes.append(
                    ClassInfo(
                        name=cname,
                        qualified_name=f"{module_name}.{cname}",
                        file_path=rel_path,
                        start_line=node.start_point[0] + 1,
                        end_line=node.end_point[0] + 1,
                        kind=_infer_class_kind(node),
                        bases=_extract_class_bases(node, parse_bytes, language),
                        decorators=_extract_decorators(node, parse_bytes, lines),
                        docstring=_extract_docstring_near(node, parse_bytes, lines),
                        fields=_extract_class_fields(node, parse_bytes),
                    )
                )
            elif node.type in spec.function_node_types:
                fn_info = _analyze_function_body(node, parse_bytes, language, lines, rel_path=rel_path)
                fn_info.file_path = rel_path
                fn_info.qualified_name = f"{module_name}.{fn_info.name}"
                functions.append(fn_info)

    # Lizard cyclomatic complexity
    max_cc = 1
    avg_cc = 1.0
    if spec.lizard_supported:
        try:
            liz = lizard.analyze_file.analyze_source_code(str(path), text)
            if liz.function_list:
                cc_map = {f.start_line: f.cyclomatic_complexity for f in liz.function_list}
                for fn in functions:
                    if fn.start_line in cc_map:
                        fn.cyclomatic_complexity = cc_map[fn.start_line]
                ccs = [f.cyclomatic_complexity for f in liz.function_list]
                max_cc = max(ccs)
                avg_cc = round(sum(ccs) / len(ccs), 2)
        except Exception:
            pass

    # Attach methods to enclosing classes
    for fn in functions:
        for cls in classes:
            if cls.start_line <= fn.start_line <= cls.end_line:
                fn.qualified_name = f"{cls.qualified_name}.{fn.name}"
                cls.methods.append(fn)
                break

    frameworks, stereotypes, endpoints, topics, db_entities, infra_resources = _detect_frameworks_and_semantics(
        text, rel_path, language, classes, functions
    )
    dynamic_all = sorted({d for fn in functions for d in fn.dynamic_constructs})

    # Extract configuration entries for config/IaC files
    config_entries: list[ConfigEntryInfo] = []
    if language in ("json", "toml", "ini", "xml", "env") or (language == "yaml" and "Kubernetes" not in frameworks):
        config_entries = _extract_config_entries(text, language)
        if config_entries and "Configuration" not in stereotypes:
            stereotypes = sorted(set(stereotypes) | {"Configuration"})

    # Extract SQL read/write table references (SQLGlot AST when available, merged with regex fallback)
    sql_refs: list[SqlReferenceInfo] = _extract_sql_refs_from_text(text, rel_path, base_line=1)
    if language == "sql":
        from doc_engine.sql_analyzer import analyze_sql_with_sqlglot

        sg_res = analyze_sql_with_sqlglot(text, rel_path)
        if sg_res is not None:
            _, sg_refs = sg_res
            seen_sr = {(r.table_name, r.operation) for r in sql_refs}
            for sr in sg_refs:
                if (sr.table_name, sr.operation) not in seen_sr:
                    seen_sr.add((sr.table_name, sr.operation))
                    sql_refs.append(sr)

    # Extract referenced environment variables (names only, never values)
    env_vars_used: list[str] = []
    if language not in ("dockerfile", "docker_compose", "env", "json", "toml", "ini", "xml", "yaml"):
        found_env: set[str] = set()
        for em in ENV_VAR_USAGE_RE.finditer(text):
            var_name = em.group(1) or em.group(2) or em.group(3)
            if var_name:
                found_env.add(var_name)
        env_vars_used = sorted(found_env)

    return ParsedFile(
        file_path=str(path),
        relative_path=rel_path,
        module_name=module_name,
        language=language,
        sha256_hash=file_hash,
        line_count=len(lines),
        imports=sorted(set(imports)),
        classes=classes,
        functions=functions,
        endpoints=endpoints,
        message_topics=topics,
        database_entities=db_entities,
        infra_resources=infra_resources,
        config_entries=config_entries,
        sql_references=sql_refs,
        env_vars_used=env_vars_used,
        stereotypes=stereotypes,
        frameworks=frameworks,
        comments=comments[:30],
        dynamic_constructs=dynamic_all,
        max_cyclomatic_complexity=max_cc,
        avg_cyclomatic_complexity=avg_cc,
    )


def analyze_repository(repo_path: str | Path, repo_name_override: str | None = None) -> RepositoryAnalysis:
    """Ingest a local repository deterministically and return full AST, Docker & SHA-256 analysis."""
    root = Path(repo_path).resolve()
    if not root.exists():
        raise FileNotFoundError(f"Repository path does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Repository path is not a directory: {root}")
    gitignore = load_gitignore_spec(root)

    parsed_files: list[ParsedFile] = []
    dockerfiles: list[DockerfileInfo] = []
    compose_files: list[DockerComposeInfo] = []
    oci_manifests: list[OciImageManifestInfo] = []
    build_manifests: list[BuildManifestInfo] = []
    all_risks: list[str] = []

    all_paths = sorted(p for p in root.rglob("*") if p.is_file())
    for path in all_paths:
        rel = path.relative_to(root)
        if any(part.lower() in DEFAULT_IGNORE_DIRS for part in rel.parts):
            continue
        if _is_test_file(rel):
            continue
        if path.name.lower() in DEFAULT_IGNORE_FILENAMES:
            continue
        rel_str = rel.as_posix()
        if rel_str.lower().endswith(DEFAULT_IGNORE_SUFFIXES):
            continue
        if gitignore.match_file(rel_str):
            continue

        # OCI tarballs or manifest.json
        if path.suffix.lower() == ".tar" or path.name == "manifest.json":
            oci_manifests.extend(inspect_oci_manifest_or_tar(path, rel_str))

        # Build manifests
        bm = parse_build_manifest(path, rel_str)
        if bm is not None:
            build_manifests.append(bm)

        lang = detect_language(path)
        if lang is None:
            continue

        module_name = _infer_module_name(rel)
        if lang == "dockerfile" and path.name != ".dockerignore":
            df = parse_dockerfile(path, rel_str)
            dockerfiles.append(df)
            all_risks.extend(df.risk_findings)
            parsed_files.append(
                ParsedFile(
                    file_path=str(path),
                    relative_path=rel_str,
                    module_name=module_name,
                    language="dockerfile",
                    sha256_hash=df.sha256_hash,
                    line_count=len(path.read_text(encoding="utf-8", errors="replace").splitlines()),
                    stereotypes=["Container_Service"],
                    frameworks=["Docker"],
                )
            )
            continue

        if lang == "docker_compose":
            dc = parse_docker_compose(path, rel_str)
            compose_files.append(dc)
            all_risks.extend(dc.risk_findings)
            parsed_files.append(
                ParsedFile(
                    file_path=str(path),
                    relative_path=rel_str,
                    module_name=module_name,
                    language="docker_compose",
                    sha256_hash=dc.sha256_hash,
                    line_count=len(path.read_text(encoding="utf-8", errors="replace").splitlines()),
                    stereotypes=["Container_Service"],
                    frameworks=["Docker Compose"],
                )
            )
            continue

        parsed_files.append(_parse_code_file(path, rel_str, module_name, lang))

    # Build module summaries with Merkle SHA-256 hashes
    mod_buckets: dict[str, list[ParsedFile]] = {}
    for pf in parsed_files:
        mod_buckets.setdefault(pf.module_name, []).append(pf)

    modules: list[ModuleSummary] = []
    for mod_name in sorted(mod_buckets.keys()):
        mfiles = mod_buckets[mod_name]
        merkle = compute_merkle_hash([f.sha256_hash for f in mfiles])
        langs = sorted({f.language for f in mfiles})
        fws = sorted({fw for f in mfiles for fw in f.frameworks})
        mod_bms = [bm for bm in build_manifests if _infer_module_name(Path(bm.file_path)) == mod_name]
        mod_dfs = [df for df in dockerfiles if _infer_module_name(Path(df.file_path)) == mod_name]
        modules.append(
            ModuleSummary(
                name=mod_name,
                root_path=mod_name if mod_name != "root" else ".",
                merkle_sha256=merkle,
                languages=langs,
                frameworks=fws,
                file_count=len(mfiles),
                files=[f.relative_path for f in mfiles],
                build_manifests=mod_bms,
                dockerfiles=mod_dfs,
            )
        )

    master_sha256 = compute_merkle_hash([m.merkle_sha256 for m in modules])
    git_head = get_git_head_sha(root)

    # Extract project description from README.md or package.json (clean Markdown bullets)
    proj_desc = ""
    readme_path = root / "README.md"
    if readme_path.is_file():
        r_lines = [ln.strip() for ln in readme_path.read_text(encoding="utf-8", errors="replace").splitlines()]
        summary_lines = [
            re.sub(r"\*\*([^*]+)\*\*", r"\1", ln)
            for ln in r_lines
            if ln and not ln.startswith(("#", "![", "-", "*", ">", "|", "```"))
        ]
        if summary_lines:
            proj_desc = " ".join(summary_lines[:2])[:400]
    if not proj_desc:
        pkg_path = root / "package.json"
        if pkg_path.is_file():
            try:
                proj_desc = str(json.loads(pkg_path.read_text(encoding="utf-8")).get("description", ""))[:400]
            except Exception:
                pass

    return RepositoryAnalysis(
        repo_path=str(root),
        repo_name=(repo_name_override.strip() if repo_name_override and repo_name_override.strip() else root.name),
        git_head_sha=git_head,
        master_sha256=master_sha256,
        project_description=proj_desc,
        files=parsed_files,
        modules=modules,
        dockerfiles=dockerfiles,
        compose_files=compose_files,
        oci_manifests=oci_manifests,
        build_manifests=build_manifests,
        risk_findings=sorted(set(all_risks)),
    )
