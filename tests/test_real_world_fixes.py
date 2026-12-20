"""Regression tests for real-world edge-case fixes discovered on production repos."""

from __future__ import annotations

from pathlib import Path
import re

from doc_engine.llm_enhancer import _deduplicate_sentences
from doc_engine.parser_engine import _clean_fn_identifier, _parse_code_file


def test_astro_style_block_does_not_leak_css_into_functions(tmp_path: Path) -> None:
    astro_file = tmp_path / "Card.astro"
    astro_file.write_text(
        """---
export const formatTitle = (t: string) => t.trim();
---
<div class="card">{formatTitle("Hello")}</div>
<style>
  .card {
    background: linear-gradient(135deg, #0369a1 0%, #075985 100%);
    box-shadow: 0 6px 16px rgba(0,0,0,0.2);
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  }
</style>
""",
        encoding="utf-8",
    )
    pf = _parse_code_file(astro_file, "src/components/Card.astro", "src", "tsx")
    fn_names = [f.name for f in pf.functions]
    assert "formatTitle" in fn_names
    for name in fn_names:
        assert re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", name), f"Invalid function name leaked: {name!r}"


def test_clean_fn_identifier_rejects_css_and_garbage() -> None:
    assert _clean_fn_identifier("135deg, #0369a1 0%, #075985 100%);\n    box-shadow", 42) == "anon_42"
    assert _clean_fn_identifier("display: grid;", 10) == "anon_10"
    assert _clean_fn_identifier("validHandler_2", 10) == "validHandler_2"
    assert _clean_fn_identifier("bad{name}", 7) == "anon_7"


def test_malformed_sql_and_ts_generics_and_csharp_record(tmp_path: Path) -> None:
    bad_sql = tmp_path / "broken.sql"
    bad_sql.write_text("CREATE TABLE ((( BROKEN SYNTAX ;;; SELECT FROM WHERE", encoding="utf-8")
    pf_sql = _parse_code_file(bad_sql, "db/broken.sql", "db", "sql")
    assert pf_sql.language == "sql"

    ts_gen = tmp_path / "Repo.ts"
    ts_gen.write_text(
        "export class OrderRepo<T extends BaseEntity> extends GenericRepo<T> implements IRepo<T> {\n"
        "  async save(item: T): Promise<T> { return item; }\n"
        "}\n",
        encoding="utf-8",
    )
    pf_ts = _parse_code_file(ts_gen, "src/Repo.ts", "src", "typescript")
    assert pf_ts.classes[0].name == "OrderRepo"
    assert "GenericRepo" in pf_ts.classes[0].bases
    assert "IRepo" in pf_ts.classes[0].bases

    cs_rec = tmp_path / "Invoice.cs"
    cs_rec.write_text(
        "public record InvoiceDto(string Id, decimal Total) : BaseDto, IAuditable;\n",
        encoding="utf-8",
    )
    pf_cs = _parse_code_file(cs_rec, "billing/Invoice.cs", "billing", "csharp")
    assert any(c.name == "InvoiceDto" for c in pf_cs.classes)


def test_deduplicate_sentences_removes_small_llm_loops() -> None:
    repeated = (
        "The system uses SQLite for persistence. "
        "The system is secure and validated. "
        "The system uses SQLite for persistence. "
        "The system is secure and validated. "
        "The system is containerized with Docker."
    )
    cleaned = _deduplicate_sentences(repeated)
    assert cleaned == (
        "The system uses SQLite for persistence. "
        "The system is secure and validated. "
        "The system is containerized with Docker."
    )
