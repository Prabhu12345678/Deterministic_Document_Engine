"""100-case engineering rubric test suite covering edge cases and ambiguities across doc_engine.

10 rubrics × 10 test cases = 100 deterministic, fast unit tests.
"""

from __future__ import annotations

import json
from pathlib import Path

import networkx as nx
import pytest

from doc_engine.business_semantics import _cond_to_english
from doc_engine.confidence_scorer import _count_captured_lines
from doc_engine.graph_builder import build_knowledge_graph
from doc_engine.language_registry import detect_language
from doc_engine.llm_enhancer import (
    LLMConfig,
    _chunked,
    _extract_json_dict,
    _extract_response_text,
    _fmt_duration,
    _has_placeholder,
    _strip_reasoning_tags,
)
from doc_engine.models import (
    BusinessRule,
    BusinessUseCase,
    ClassInfo,
    DatabaseEntityInfo,
    EndpointInfo,
    FunctionInfo,
    ModuleSummary,
    ParsedFile,
    RepositoryAnalysis,
    SqlReferenceInfo,
    StatementInfo,
)
from doc_engine.parser_engine import (
    _classify_statement,
    _extract_class_bases,
    _extract_config_entries,
    _extract_sql_refs_from_text,
    _is_test_file,
    _join_route_path,
    compute_merkle_hash,
    compute_sha256_bytes,
)
from doc_engine.qa_verifier import run_qa_verification
from doc_engine.scip_importer import enrich_graph_with_scip, parse_scip_file
from doc_engine.semantic_analyzers import (
    enrich_graph_with_joern_cpg,
    enrich_graph_with_native_exports,
    enrich_graph_with_semgrep,
)
from doc_engine.sql_analyzer import _infer_sql_dialect


# =============================================================================
# RUBRIC 1: Language Detection, Config Formats & Test-File Filtering (10 cases)
# =============================================================================

@pytest.mark.parametrize(
    "filename,expected_lang",
    [
        ("service/app.py", "python"),
        ("web/Checkout.tsx", "tsx"),
        ("web/Page.astro", "tsx"),
        ("db/schema.sql", "sql"),
        ("deploy/Dockerfile.prod", "dockerfile"),
        ("docker-compose.override.yml", "docker_compose"),
        ("config/appsettings.json", "json"),
        ("config/settings.properties", "ini"),
        ("config/.env.example", "env"),
        ("config/web.xml", "xml"),
    ],
)
def test_r01_language_and_config_detection(filename: str, expected_lang: str) -> None:
    assert detect_language(Path(filename)) == expected_lang


# =============================================================================
# RUBRIC 2: Test/Script Filtering & Route Path Joining Ambiguities (10 cases)
# =============================================================================

@pytest.mark.parametrize(
    "rel_path,expected_is_test",
    [
        ("tests/test_api.py", True),
        ("scripts/test-admin-regression.js", True),
        ("scripts/run-e2e-checkout.js", True),
        ("src/login.spec.ts", True),
        ("src/OrderTests.java", True),
        ("src/BillingIT.cs", True),
        ("scripts/migrate-db.js", False),
        ("src/services/order_service.py", False),
        ("src/pages/api/orders.ts", False),
        ("src/components/BookingForm.tsx", False),
    ],
)
def test_r02_test_file_filtering(rel_path: str, expected_is_test: bool) -> None:
    assert _is_test_file(Path(rel_path)) is expected_is_test


# =============================================================================
# RUBRIC 3: Route Path Joining & Polyglot Inheritance Ambiguities (10 cases)
# =============================================================================

@pytest.mark.parametrize(
    "base,sub,expected",
    [
        ("/v1/orders", "/submit", "/v1/orders/submit"),
        ("/v1/orders/", "/submit/", "/v1/orders/submit"),
        ("api/billing", "invoice", "/api/billing/invoice"),
        ("", "/health", "/health"),
        ("/status", "", "/status"),
        ("", "", "/"),
        ("/api/v2/", "users/{id}", "/api/v2/users/{id}"),
        ("admin", "/reports/daily", "/admin/reports/daily"),
        ("/", "/", "/"),
        ("  /v1/auth/ ", " /login  ", "/v1/auth/login"),
    ],
)
def test_r03_route_path_joining(base: str, sub: str, expected: str) -> None:
    assert _join_route_path(base, sub) == expected


# =============================================================================
# RUBRIC 4: Configuration Parsing & Secret Redaction Edge Cases (10 cases)
# =============================================================================

@pytest.mark.parametrize(
    "lang,content,key,expected_val,expected_redacted",
    [
        ("json", '{"db":{"password":"s3cr3t"}}', "db.password", "***REDACTED***", True),
        ("json", '{"db":{"host":"localhost"}}', "db.host", "localhost", False),
        ("json", '{"api_key":"${ENV_KEY}"}', "api_key", "${ENV_KEY}", False),
        ("toml", '[auth]\ntoken = "tok_live_999"\n', "auth.token", "***REDACTED***", True),
        ("toml", '[app]\nport = 8080\n', "app.port", "8080", False),
        ("env", 'AUTH_TOKEN=abc123\n', "AUTH_TOKEN", "***REDACTED***", True),
        ("env", 'DATABASE_URL=postgres://localhost/db\n', "DATABASE_URL", "postgres://localhost/db", False),
        ("ini", '[smtp]\npassword=hunter2\n', "smtp.password", "***REDACTED***", True),
        ("ini", '[server]\nport=9090\n', "server.port", "9090", False),
        ("xml", '<cfg><secret>topsecret</secret></cfg>', "secret", "***REDACTED***", True),
    ],
)
def test_r04_config_parsing_and_secret_redaction(
    lang: str,
    content: str,
    key: str,
    expected_val: str,
    expected_redacted: bool,
) -> None:
    entries = {e.key: e for e in _extract_config_entries(content, lang)}
    assert key in entries
    assert entries[key].value == expected_val
    assert entries[key].is_redacted is expected_redacted


# =============================================================================
# RUBRIC 5: SQL Reference Extraction, Stopwords & Dialect Inference (10 cases)
# =============================================================================

@pytest.mark.parametrize(
    "sql,expected_pair",
    [
        ("SELECT * FROM orders WHERE id = 1", ("orders", "SELECT")),
        ("INSERT INTO audit_logs (msg) VALUES ('ok')", ("audit_logs", "INSERT")),
        ("UPDATE customers SET status = 'ACTIVE'", ("customers", "UPDATE")),
        ("DELETE FROM sessions WHERE expired = 1", ("sessions", "DELETE")),
        ("ALTER TABLE invoices ADD COLUMN tax INT", ("invoices", "ALTER")),
        ("CREATE TABLE items (user_id INT REFERENCES users(id))", ("users", "REFERENCES")),
        ("INSERT OR REPLACE INTO cache_entries VALUES (1, 'a')", ("cache_entries", "INSERT")),
        ("SELECT id FROM public.payments", ("public.payments", "SELECT")),
        ("SELECT 1 FROM dual", None),
        ("UPDATE orders SET status='X' FROM temp", ("orders", "UPDATE")),
    ],
)
def test_r05_sql_reference_extraction(sql: str, expected_pair: tuple[str, str] | None) -> None:
    refs = [(r.table_name, r.operation) for r in _extract_sql_refs_from_text(sql, "q.sql")]
    if expected_pair is None:
        assert refs == []
    else:
        assert expected_pair in refs


# =============================================================================
# RUBRIC 6: Statement Classification Semantics (10 cases)
# =============================================================================

@pytest.mark.parametrize(
    "node_type,text,callee,sql_tables,expected_kind",
    [
        ("return_statement", "return result", "", [], "return"),
        ("throw_statement", "throw new Error('bad')", "", [], "throw"),
        ("try_statement", "try {", "", [], "try_catch"),
        ("for_statement", "for x in items:", "", [], "loop"),
        ("if_statement", "if x is None: raise ValueError()", "", [], "validation"),
        ("if_statement", "if total > 100:", "", [], "conditional"),
        ("expression_statement", "db.query('SELECT * FROM orders')", "db.query", ["orders"], "db_query"),
        ("expression_statement", "fetch('/api/orders')", "fetch", [], "http_call"),
        ("expression_statement", "kafka.publish('orders')", "kafka.publish", [], "event_publish"),
        ("expression_statement", "repo.save(order)", "repo.save", [], "state_mutation"),
    ],
)
def test_r06_statement_classification(
    node_type: str,
    text: str,
    callee: str,
    sql_tables: list[str],
    expected_kind: str,
) -> None:
    assert _classify_statement(node_type, text, callee, sql_tables) == expected_kind


# =============================================================================
# RUBRIC 7: Condition-to-English Business Rule Translation (10 cases)
# =============================================================================

@pytest.mark.parametrize(
    "cond,expected_fragment",
    [
        ("user is None", "is missing"),
        ("user is not None", "is present"),
        ("token === null", "is missing"),
        ("token !== undefined", "is present"),
        ("amount <= 0", "is zero or negative"),
        ("balance < 0", "is negative"),
        ("age >= 18", "is at least 18"),
        ("retries > 5", "exceeds 5"),
        ("count === 0", "is zero"),
        ("role in ('ADMIN', 'OWNER')", "is one of ['ADMIN', 'OWNER']"),
    ],
)
def test_r07_cond_to_english(cond: str, expected_fragment: str) -> None:
    assert expected_fragment in _cond_to_english(cond)


# =============================================================================
# RUBRIC 8: SQL Dialect Inference, Merkle Hash & Line Coverage (10 cases)
# =============================================================================

@pytest.mark.parametrize(
    "sql,expected_dialect",
    [
        ("CREATE TABLE t (id INTEGER PRIMARY KEY AUTOINCREMENT);", "sqlite"),
        ("PRAGMA journal_mode = WAL;", "sqlite"),
        ("CREATE TABLE t (id SERIAL PRIMARY KEY);", "postgres"),
        ("SELECT name::text FROM users WHERE name ILIKE 'a%';", "postgres"),
        ("CREATE TABLE t (id INT AUTO_INCREMENT PRIMARY KEY) ENGINE=InnoDB;", "mysql"),
        ("CREATE TABLE t (name NVARCHAR(50));", "tsql"),
        ("CREATE TABLE t (id INT IDENTITY(1,1));", "tsql"),
        ("CREATE TABLE t (id INT);", None),
    ],
)
def test_r08_sql_dialect_inference(sql: str, expected_dialect: str | None) -> None:
    assert _infer_sql_dialect(sql) == expected_dialect


def test_r08_merkle_hash_order_independence() -> None:
    h1 = compute_merkle_hash(["aaa", "bbb", "ccc"])
    h2 = compute_merkle_hash(["ccc", "aaa", "bbb"])
    assert h1 == h2
    assert h1 != compute_merkle_hash([])


def test_r08_config_file_line_coverage_is_100pct() -> None:
    pf = ParsedFile(
        file_path="/x/app.json",
        relative_path="app.json",
        module_name="root",
        language="json",
        sha256_hash=compute_sha256_bytes(b"{}"),
        line_count=20,
    )
    assert _count_captured_lines(pf) == 20


# =============================================================================
# RUBRIC 9: LLM Parsing, Placeholder Detection & Progress Helpers (10 cases)
# =============================================================================

@pytest.mark.parametrize(
    "raw,expected_key",
    [
        ('{"a": "ok"}', "a"),
        ('```json\n{"b": "fenced"}\n```', "b"),
        ('Here is JSON:\n{"c": "wrapped"}\nDone.', "c"),
        ("not json at all", None),
        ("[1, 2, 3]", None),
    ],
)
def test_r09_extract_json_dict(raw: str, expected_key: str | None) -> None:
    res = _extract_json_dict(raw)
    if expected_key is None:
        assert res is None
    else:
        assert res is not None and expected_key in res


@pytest.mark.parametrize(
    "text,expected_flag",
    [
        ("Update <exact_entity_name> in YAML", True),
        ("Use <Human Readable Name> here", True),
        ("If x < 5 and y > 10 then allow", False),
        ("Clean architecture summary with no placeholders.", False),
        ("<think>internal thoughts</think>Final answer", True),
    ],
)
def test_r09_placeholder_detection(text: str, expected_flag: bool) -> None:
    assert _has_placeholder(text) is expected_flag


# =============================================================================
# RUBRIC 10: Duration Formatting, Chunking, Knowledge Graph & QA Gate (10 cases)
# =============================================================================

@pytest.mark.parametrize(
    "seconds,expected",
    [
        (0, "0s"),
        (45, "45s"),
        (130, "2m10s"),
        (3665, "1h01m"),
    ],
)
def test_r10_fmt_duration(seconds: float, expected: str) -> None:
    assert _fmt_duration(seconds) == expected


@pytest.mark.parametrize(
    "items,size,expected_chunks",
    [
        ([1, 2, 3, 4, 5], 2, [[1, 2], [3, 4], [5]]),
        ([], 5, []),
        ([1, 2], 10, [[1, 2]]),
    ],
)
def test_r10_chunked(items: list[int], size: int, expected_chunks: list[list[int]]) -> None:
    assert _chunked(items, size) == expected_chunks


def test_r10_qa_verifier_detects_missing_broken_link_and_secret(tmp_path: Path) -> None:
    html_file = tmp_path / "index.html"
    html_file.write_text('<a href="does_not_exist.html">Bad</a> sk-1234567890abcdefghijklmnop', encoding="utf-8")
    analysis = RepositoryAnalysis(repo_path=str(tmp_path), repo_name="qa_test", git_head_sha="HEAD", master_sha256="0" * 64)
    report = run_qa_verification(tmp_path, analysis, {"missing": str(tmp_path / "nope.md"), "index": str(html_file)})
    assert report["passed"] is False
    assert len(report["missing_artifacts"]) == 1
    assert len(report["broken_links"]) == 1
    assert len(report["secret_findings"]) == 1


def test_r10_qa_verifier_passes_clean_output(tmp_path: Path) -> None:
    target = tmp_path / "HLD.html"
    target.write_text("<h1>OK</h1>", encoding="utf-8")
    index = tmp_path / "index.html"
    index.write_text('<a href="HLD.html">HLD</a>', encoding="utf-8")
    analysis = RepositoryAnalysis(repo_path=str(tmp_path), repo_name="clean_repo", git_head_sha="HEAD", master_sha256="0" * 64)
    report = run_qa_verification(tmp_path, analysis, {"hld": str(target), "index": str(index)})
    assert report["passed"] is True
    assert report["broken_links"] == []
    assert report["secret_findings"] == []


def test_r10_kg_handles_parallel_fk_and_rule_edges() -> None:
    pf = ParsedFile(
        file_path="/repo/db.sql",
        relative_path="db.sql",
        module_name="db",
        language="sql",
        sha256_hash="a" * 64,
        line_count=10,
        database_entities=[
            DatabaseEntityInfo(
                name="orders",
                table_name="orders",
                kind="table",
                file_path="db.sql",
                foreign_keys=[{"column": "customer_id", "ref_table": "customers", "ref_column": "id"}],
            )
        ],
        env_vars_used=["DB_HOST"],
        sql_references=[SqlReferenceInfo(table_name="orders", operation="INSERT", file_path="db.sql", line=5)],
        functions=[
            FunctionInfo(
                name="save_order",
                qualified_name="db.save_order",
                file_path="db.sql",
                start_line=1,
                end_line=5,
                statements=[StatementInfo(line=2, kind="state_mutation", code="INSERT INTO orders", sql_tables=["orders"])],
            )
        ],
    )
    analysis = RepositoryAnalysis(
        repo_path="/repo",
        repo_name="kg_test",
        git_head_sha="HEAD",
        master_sha256="b" * 64,
        files=[pf],
        modules=[ModuleSummary(name="db", root_path="db", merkle_sha256="c" * 64, languages=["sql"], file_count=1, files=["db.sql"])],
    )
    uc = BusinessUseCase(
        use_case_id="UC-001",
        name="Save Order",
        module_name="db",
        trigger_type="HTTP_API",
        trigger_signature="POST /orders",
        entry_point="save_order",
        file_path="db.sql",
    )
    br = BusinessRule(
        rule_id="BR-001",
        use_case_id="UC-001",
        module_name="db",
        source_file="db.sql",
        line=2,
        condition="amount <= 0",
        outcome_message="Invalid amount",
        plain_english="Amount must be positive",
    )
    g, _ = build_knowledge_graph(analysis, [uc], business_rules=[br])
    etypes = {d.get("edge_type") for _, _, d in g.edges(data=True)}
    assert {"FOREIGN_KEY_TO", "USES_CONFIG", "ENFORCES_RULE", "HAS_STATEMENT", "WRITES_TABLE"}.issubset(etypes)
