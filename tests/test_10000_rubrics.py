"""10,000-case deterministic combinatorial rubric stress-test suite for doc_engine.

10 rubrics × 1,000 generated cases = 10,000 real invariant & edge-case tests.
Covers language detection, test filtering, route joining, config secret redaction,
SQL extraction/stopword immunity, statement classification, condition translation,
Merkle SHA-256 determinism, LLM JSON/placeholder/duration guards, and chunking/dialects.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path
import random

import pytest

from doc_engine.business_semantics import _cond_to_english
from doc_engine.language_registry import detect_language
from doc_engine.llm_enhancer import _chunked, _extract_json_dict, _fmt_duration, _has_placeholder
from doc_engine.parser_engine import (
    _classify_statement,
    _extract_config_entries,
    _extract_sql_refs_from_text,
    _is_test_file,
    _join_route_path,
    compute_merkle_hash,
    compute_sha256_bytes,
)
from doc_engine.sql_analyzer import _infer_sql_dialect

# =============================================================================
# RUBRIC 1: Language & Config Detection Matrix (1,000 cases = 20 × 50)
# =============================================================================

_R1_SPECS = [
    ("py", "python"), ("pyw", "python"), ("java", "java"), ("cs", "csharp"), ("go", "go"),
    ("php", "php"), ("rb", "ruby"), ("kt", "kotlin"), ("scala", "scala"), ("js", "javascript"),
    ("mjs", "javascript"), ("ts", "typescript"), ("tsx", "tsx"), ("astro", "tsx"), ("vue", "tsx"),
    ("sql", "sql"), ("tf", "hcl"), ("yml", "yaml"), ("json", "json"), ("toml", "toml"),
]
_R1_DIRS = [f"svc_{i}/sub_{i % 5}" for i in range(50)]
_R1_CASES = [
    (f"{d}/file_{j}.{ext}", lang)
    for j, d in enumerate(_R1_DIRS)
    for ext, lang in _R1_SPECS
]
assert len(_R1_CASES) == 1000


@pytest.mark.parametrize("rel_path,expected", _R1_CASES)
def test_r01_language_detection_1000(rel_path: str, expected: str) -> None:
    assert detect_language(Path(rel_path)) == expected


# =============================================================================
# RUBRIC 2: Test / E2E / Regression Filtering Matrix (1,000 cases = 20 × 50)
# =============================================================================

_R2_DIRS = [f"mod_{i}" for i in range(10)] + [f"scripts/s{i}" for i in range(10)]
_R2_FILES = (
    [f"test_unit_{i}.py" for i in range(10)]
    + [f"feature_{i}.spec.ts" for i in range(10)]
    + [f"run-e2e-flow-{i}.js" for i in range(5)]
    + [f"Service{i}Tests.java" for i in range(5)]
    + [f"order_service_{i}.py" for i in range(10)]
    + [f"Component{i}.tsx" for i in range(10)]
)
_R2_EXPECTED = [True] * 30 + [False] * 20
_R2_CASES = [
    (f"{d}/{fname}", exp)
    for d in _R2_DIRS
    for fname, exp in zip(_R2_FILES, _R2_EXPECTED)
]
assert len(_R2_CASES) == 1000


@pytest.mark.parametrize("rel_path,expected", _R2_CASES)
def test_r02_test_file_filtering_1000(rel_path: str, expected: bool) -> None:
    assert _is_test_file(Path(rel_path)) is expected


# =============================================================================
# RUBRIC 3: Route Path Joining Matrix (1,000 cases = 25 × 40)
# =============================================================================

_R3_BASES = [
    "", "/", "/api", "api/", "/api/v1", "/api/v1/", "v2/orders", "  /v3/billing/ ",
    "/admin", "admin/", "/webhooks", "/public/api", "/internal", "/auth", "/users",
    "/tours", "/camps", "/reviews", "/media", "/export", "/metrics", "/v4/a", "/v5/b/",
    "svc/x", "svc/y/",
]
_R3_SUBS = [
    "", "/", "/list", "list", "/create/", "update", "delete", "/{id}", "{slug}",
    "/:id", "/items/{id}", "status", "health", "ready", "login", "logout",
    "verify", "reset", "upload", "download", "search", "filter", "export", "import",
    "batch", "sync", "approve", "reject", "cancel", "refund", "submit", "preview",
    "summary", "stats", "audit", "config", "roles", "tokens", "keys", "ping",
]
_R3_CASES = list(itertools.product(_R3_BASES, _R3_SUBS))
assert len(_R3_CASES) == 1000


@pytest.mark.parametrize("base,sub", _R3_CASES)
def test_r03_route_path_joining_1000(base: str, sub: str) -> None:
    joined = _join_route_path(base, sub)
    assert joined.startswith("/")
    assert "//" not in joined
    if joined != "/":
        assert not joined.endswith("/")
    assert joined == joined.strip()


# =============================================================================
# RUBRIC 4: Config Parsing & Secret Redaction Matrix (1,000 cases = 10 × 100)
# =============================================================================

_R4_SECRET_KEYS = [
    "password", "db_password", "api_key", "API_KEY", "auth_token",
    "client_secret", "private_key", "access_key", "secret", "passwd",
]
_R4_SAFE_KEYS = [
    "host", "port", "region", "timeout", "log_level",
    "service_name", "environment", "base_url", "max_retries", "mode",
]
_R4_VALS = ["val_alpha_1", "val_beta_2", "val_gamma_3", "val_delta_4", "val_eps_5"]
_R4_CASES: list[tuple[str, str, str, bool]] = []
for fmt_idx in range(10):
    fmt = ("json", "toml", "env", "ini", "xml")[fmt_idx % 5]
    is_sec_group = fmt_idx < 5
    keys = _R4_SECRET_KEYS if is_sec_group else _R4_SAFE_KEYS
    for k in keys:
        for v in _R4_VALS:
            for rep in range(2):
                val = f"{v}_{rep}_{fmt_idx}"
                _R4_CASES.append((fmt, k, val, is_sec_group))
assert len(_R4_CASES) == 1000


@pytest.mark.parametrize("fmt,key,val,should_redact", _R4_CASES)
def test_r04_config_secret_redaction_1000(fmt: str, key: str, val: str, should_redact: bool) -> None:
    if fmt == "json":
        content = json.dumps({key: val})
    elif fmt == "toml":
        content = f'{key} = "{val}"\n'
    elif fmt == "env":
        content = f"{key}={val}\n"
    elif fmt == "ini":
        content = f"[sec]\n{key}={val}\n"
        key = f"sec.{key}"
    else:
        content = f"<cfg><{key}>{val}</{key}></cfg>"
    entries = {e.key: e for e in _extract_config_entries(content, fmt)}
    assert key in entries
    if should_redact:
        assert entries[key].value == "***REDACTED***"
        assert entries[key].is_redacted is True
    else:
        assert entries[key].value == val
        assert entries[key].is_redacted is False


# =============================================================================
# RUBRIC 5: SQL Reference Extraction Matrix (1,000 cases = 10 × 25 × 4)
# =============================================================================

_R5_TEMPLATES = [
    ("SELECT * FROM {t} WHERE id = 1", "SELECT"),
    ("SELECT a, b FROM {t} ORDER BY a", "SELECT"),
    ("INSERT INTO {t} (id) VALUES (1)", "INSERT"),
    ("INSERT OR REPLACE INTO {t} (id) VALUES (1)", "INSERT"),
    ("UPDATE {t} SET status = 'OK' WHERE id = 1", "UPDATE"),
    ("UPDATE {t} SET active = 1", "UPDATE"),
    ("DELETE FROM {t} WHERE id = 1", "DELETE"),
    ("ALTER TABLE {t} ADD COLUMN x INT", "ALTER"),
    ("CREATE TABLE child (pid INT REFERENCES {t}(id))", "REFERENCES"),
    ("SELECT COUNT(*) FROM {t}", "SELECT"),
]
_R5_TABLES = [f"domain_table_{i}" for i in range(25)]
_R5_PREFIXES = ["", "public.", "dbo.", "app_schema."]
_R5_CASES = [
    (tpl.format(t=f"{pref}{tbl}"), f"{pref}{tbl}", op)
    for tpl, op in _R5_TEMPLATES
    for tbl in _R5_TABLES
    for pref in _R5_PREFIXES
]
assert len(_R5_CASES) == 1000


@pytest.mark.parametrize("sql,expected_tbl,expected_op", _R5_CASES)
def test_r05_sql_references_1000(sql: str, expected_tbl: str, expected_op: str) -> None:
    refs = [(r.table_name, r.operation) for r in _extract_sql_refs_from_text(sql, "q.sql")]
    assert (expected_tbl, expected_op) in refs


# =============================================================================
# RUBRIC 6: Statement Classification Matrix (1,000 cases = 10 × 100)
# =============================================================================

_R6_SPECS = [
    ("return_statement", "return val_{i}", "", [], "return"),
    ("throw_statement", "throw new Error('err_{i}')", "", [], "throw"),
    ("try_statement", "try {{ step_{i}() }}", "", [], "try_catch"),
    ("for_statement", "for x_{i} in items:", "", [], "loop"),
    ("if_statement", "if x_{i} is None: raise ValueError('bad')", "", [], "validation"),
    ("if_statement", "if count_{i} > 10:", "", [], "conditional"),
    ("expression_statement", "db.query('SELECT * FROM tbl_{i}')", "db.query", ["tbl"], "db_query"),
    ("expression_statement", "fetch('/api/res_{i}')", "fetch", [], "http_call"),
    ("expression_statement", "kafka.publish('topic_{i}')", "kafka.publish", [], "event_publish"),
    ("expression_statement", "repo.save(entity_{i})", "repo.save", [], "state_mutation"),
]
_R6_CASES = [
    (nt, txt.format(i=i), callee, tbls, exp)
    for nt, txt, callee, tbls, exp in _R6_SPECS
    for i in range(100)
]
assert len(_R6_CASES) == 1000


@pytest.mark.parametrize("node_type,text,callee,sql_tables,expected_kind", _R6_CASES)
def test_r06_statement_classification_1000(
    node_type: str, text: str, callee: str, sql_tables: list[str], expected_kind: str
) -> None:
    assert _classify_statement(node_type, text, callee, sql_tables) == expected_kind


# =============================================================================
# RUBRIC 7: Condition-to-English Matrix (1,000 cases = 10 × 100)
# =============================================================================

_R7_OPS = [
    ("is None", "is missing"),
    ("is not None", "is present"),
    ("=== null", "is missing"),
    ("!== undefined", "is present"),
    ("<= 0", "is zero or negative"),
    ("< 0", "is negative"),
    (">= 18", "is at least 18"),
    ("> 99", "exceeds 99"),
    ("=== 0", "is zero"),
    ("in ('A', 'B')", "is one of ['A', 'B']"),
]
_R7_CASES = [
    (f"field_{i} {op}", frag)
    for op, frag in _R7_OPS
    for i in range(100)
]
assert len(_R7_CASES) == 1000


@pytest.mark.parametrize("cond,expected_fragment", _R7_CASES)
def test_r07_cond_to_english_1000(cond: str, expected_fragment: str) -> None:
    assert expected_fragment in _cond_to_english(cond)


# =============================================================================
# RUBRIC 8: Merkle SHA-256 Order-Independence & Determinism (1,000 cases)
# =============================================================================

_R8_RNG = random.Random(42)
_R8_CASES = []
for i in range(1000):
    base_hashes = [compute_sha256_bytes(f"doc-{i}-{k}".encode()) for k in range(3 + (i % 5))]
    shuffled = list(base_hashes)
    _R8_RNG.shuffle(shuffled)
    _R8_CASES.append((base_hashes, shuffled))
assert len(_R8_CASES) == 1000


@pytest.mark.parametrize("hashes,shuffled", _R8_CASES)
def test_r08_merkle_determinism_1000(hashes: list[str], shuffled: list[str]) -> None:
    m1 = compute_merkle_hash(hashes)
    m2 = compute_merkle_hash(shuffled)
    assert m1 == m2
    assert len(m1) == 64


# =============================================================================
# RUBRIC 9: LLM JSON, Placeholder & Duration Guardrails (1,000 cases)
# =============================================================================

_R9_JSON_CASES = [
    (f'prefix text ```json\n{{"k_{i}": "val_{i}"}}\n``` suffix', f"k_{i}", f"val_{i}")
    for i in range(500)
]
_R9_PH_CASES = [
    (f"Replace <placeholder_{i}> now", True) for i in range(250)
] + [
    (f"Valid summary #{i}: x < {i + 1} and y > 0.", False) for i in range(250)
]
assert len(_R9_JSON_CASES) == 500
assert len(_R9_PH_CASES) == 500


@pytest.mark.parametrize("raw,k,v", _R9_JSON_CASES)
def test_r09_llm_json_extract_500(raw: str, k: str, v: str) -> None:
    obj = _extract_json_dict(raw)
    assert obj is not None and obj.get(k) == v


@pytest.mark.parametrize("text,expected", _R9_PH_CASES)
def test_r09_placeholder_guard_500(text: str, expected: bool) -> None:
    assert _has_placeholder(text) is expected


# =============================================================================
# RUBRIC 10: Chunking Invariants & SQL Dialect Inference (1,000 cases)
# =============================================================================

_R10_CHUNK_CASES = [
    (n, sz)
    for n in range(0, 50)
    for sz in range(1, 11)
]
assert len(_R10_CHUNK_CASES) == 500

_R10_DIALECT_CASES = [
    (f"CREATE TABLE t{i} (id INTEGER PRIMARY KEY AUTOINCREMENT);", "sqlite") for i in range(125)
] + [
    (f"CREATE TABLE t{i} (id SERIAL PRIMARY KEY);", "postgres") for i in range(125)
] + [
    (f"CREATE TABLE t{i} (id INT AUTO_INCREMENT) ENGINE=InnoDB;", "mysql") for i in range(125)
] + [
    (f"CREATE TABLE t{i} (id INT IDENTITY(1,1), name NVARCHAR(40));", "tsql") for i in range(125)
]
assert len(_R10_DIALECT_CASES) == 500


@pytest.mark.parametrize("n,sz", _R10_CHUNK_CASES)
def test_r10_chunking_invariants_500(n: int, sz: int) -> None:
    items = list(range(n))
    chunks = _chunked(items, sz)
    flattened = [x for ch in chunks for x in ch]
    assert flattened == items
    assert all(1 <= len(ch) <= sz for ch in chunks)


@pytest.mark.parametrize("sql,expected", _R10_DIALECT_CASES)
def test_r10_sql_dialect_500(sql: str, expected: str) -> None:
    assert _infer_sql_dialect(sql) == expected
