"""Semantic SQL AST & lineage analyzer powered by SQLGlot (with graceful fallback).

Replaces fragile regex-only SQL DDL/DML parsing when `sqlglot` is installed,
extracting tables, columns, primary/foreign keys, views, and exact read/write
table lineage across SQLite, Postgres, MySQL, T-SQL, Oracle, and Snowflake.
"""

from __future__ import annotations

from typing import Any

from doc_engine.models import DatabaseEntityInfo, ParameterInfo, SqlReferenceInfo


def is_sqlglot_available() -> bool:
    try:
        import sqlglot  # noqa: F401

        return True
    except ImportError:
        return False


def _infer_sql_dialect(text: str) -> str | None:
    low = text.lower()
    if "autoincrement" in low or "pragma " in low or "without rowid" in low:
        return "sqlite"
    if "serial" in low or "ilike" in low or "returning " in low or "::" in low:
        return "postgres"
    if "auto_increment" in low or "engine=innodb" in low or "`" in text:
        return "mysql"
    if "nvarchar" in low or "identity(" in low or "go\n" in low:
        return "tsql"
    return None


def analyze_sql_with_sqlglot(
    text: str,
    rel_path: str,
    base_line: int = 1,
    fn_name: str = "",
) -> tuple[list[DatabaseEntityInfo], list[SqlReferenceInfo]] | None:
    """Parse SQL text with sqlglot AST and return (entities, references).

    Returns None if sqlglot is unavailable so callers can fall back to regex parsing.
    """
    try:
        import sqlglot
        from sqlglot import exp
    except ImportError:
        return None

    dialect = _infer_sql_dialect(text)
    entities: list[DatabaseEntityInfo] = []
    refs: list[SqlReferenceInfo] = []
    seen_entities: set[tuple[str, str]] = set()
    seen_refs: set[tuple[str, str, int]] = set()

    try:
        statements = sqlglot.parse(text, read=dialect, error_level=sqlglot.ErrorLevel.IGNORE)
    except Exception:
        return None

    for stmt in statements:
        if stmt is None:
            continue

        # CREATE TABLE / CREATE VIEW / CREATE INDEX
        if isinstance(stmt, exp.Create):
            kind_raw = str(stmt.args.get("kind") or "").lower()
            target = stmt.this
            if target is None:
                continue

            table_node = target.this if isinstance(target, exp.Schema) else target
            name = ""
            if isinstance(table_node, exp.Table):
                name = ".".join(p for p in (table_node.catalog, table_node.db, table_node.name) if p)
            elif hasattr(table_node, "name") and table_node.name:
                name = str(table_node.name)
            if not name:
                continue

            kind = "table"
            if "view" in kind_raw:
                kind = "view"
            elif "index" in kind_raw:
                kind = "index"
            elif "trigger" in kind_raw:
                kind = "trigger"
            elif "procedure" in kind_raw or "function" in kind_raw:
                kind = "procedure"

            cols: list[ParameterInfo] = []
            fks: list[dict[str, str]] = []
            if isinstance(target, exp.Schema):
                for expr in target.expressions:
                    if isinstance(expr, exp.ColumnDef):
                        col_name = expr.name
                        col_type = expr.kind.sql(dialect=dialect) if expr.kind is not None else ""
                        if col_name:
                            cols.append(ParameterInfo(name=col_name, type_annotation=col_type))
                        # Inline column REFERENCES constraint
                        for ref in expr.find_all(exp.Reference):
                            ref_tbl_node = ref.find(exp.Table)
                            if ref_tbl_node and ref_tbl_node.name:
                                ref_col_node = ref.find(exp.Identifier)
                                fks.append(
                                    {
                                        "column": col_name,
                                        "ref_table": ref_tbl_node.name,
                                        "ref_column": ref_col_node.name if ref_col_node else "id",
                                    }
                                )
                    elif isinstance(expr, exp.ForeignKey):
                        local_cols = [c.name for c in (expr.args.get("expressions") or []) if hasattr(c, "name")]
                        ref_obj = expr.args.get("reference")
                        if ref_obj is not None:
                            ref_tbl = ref_obj.find(exp.Table)
                            ref_cols = [c.name for c in ref_obj.find_all(exp.Identifier) if ref_tbl is None or c.name != ref_tbl.name]
                            if ref_tbl and ref_tbl.name:
                                fks.append(
                                    {
                                        "column": local_cols[0] if local_cols else "",
                                        "ref_table": ref_tbl.name,
                                        "ref_column": ref_cols[0] if ref_cols else "id",
                                    }
                                )

            key = (name, kind)
            if key not in seen_entities:
                seen_entities.add(key)
                entities.append(
                    DatabaseEntityInfo(
                        name=name,
                        table_name=name,
                        kind=kind,
                        file_path=rel_path,
                        columns=cols[:40],
                        foreign_keys=fks,
                        framework=f"SQLGlot ({dialect or 'generic'})",
                    )
                )

            # Record REFERENCES lineage for FK targets
            for fk in fks:
                rk = (fk["ref_table"], "REFERENCES", base_line)
                if fk["ref_table"] and rk not in seen_refs:
                    seen_refs.add(rk)
                    refs.append(
                        SqlReferenceInfo(
                            table_name=fk["ref_table"],
                            operation="REFERENCES",
                            file_path=rel_path,
                            line=base_line,
                            function_name=fn_name,
                        )
                    )
            continue

        # DML statements: SELECT, INSERT, UPDATE, DELETE, ALTER
        op = "SELECT"
        write_table: str | None = None
        if isinstance(stmt, exp.Insert):
            op = "INSERT"
            t = stmt.this.this if isinstance(stmt.this, exp.Schema) else stmt.this
            if isinstance(t, exp.Table) and t.name:
                write_table = t.name
        elif isinstance(stmt, exp.Update):
            op = "UPDATE"
            if isinstance(stmt.this, exp.Table) and stmt.this.name:
                write_table = stmt.this.name
        elif isinstance(stmt, exp.Delete):
            op = "DELETE"
            if isinstance(stmt.this, exp.Table) and stmt.this.name:
                write_table = stmt.this.name
        elif isinstance(stmt, exp.Alter):
            op = "ALTER"
            if isinstance(stmt.this, exp.Table) and stmt.this.name:
                write_table = stmt.this.name

        if write_table:
            rk = (write_table, op, base_line)
            if rk not in seen_refs:
                seen_refs.add(rk)
                refs.append(
                    SqlReferenceInfo(
                        table_name=write_table,
                        operation=op,
                        file_path=rel_path,
                        line=base_line,
                        function_name=fn_name,
                    )
                )

        # Read table references (including CTEs excluded)
        cte_names = {cte.alias_or_name.lower() for cte in stmt.find_all(exp.CTE) if cte.alias_or_name}
        for tbl in stmt.find_all(exp.Table):
            tname = tbl.name
            if not tname or tname.lower() in cte_names:
                continue
            if write_table and tname == write_table and op in ("INSERT", "UPDATE", "DELETE", "ALTER"):
                continue
            rk = (tname, "SELECT", base_line)
            if rk not in seen_refs:
                seen_refs.add(rk)
                refs.append(
                    SqlReferenceInfo(
                        table_name=tname,
                        operation="SELECT",
                        file_path=rel_path,
                        line=base_line,
                        function_name=fn_name,
                    )
                )

    return entities, refs


def extract_sql_column_lineage(sql_text: str, dialect: str | None = None) -> list[dict[str, Any]]:
    """Extract output-column -> source-table.column lineage for SELECT queries using sqlglot."""
    try:
        from sqlglot.lineage import lineage
    except ImportError:
        return []

    results: list[dict[str, Any]] = []
    try:
        import sqlglot
        from sqlglot import exp

        parsed = sqlglot.parse_one(sql_text, read=dialect or _infer_sql_dialect(sql_text))
        if not isinstance(parsed, exp.Select):
            return []
        for proj in parsed.expressions:
            out_col = proj.alias_or_name
            if not out_col:
                continue
            node = lineage(out_col, sql_text, dialect=dialect or _infer_sql_dialect(sql_text))
            sources = [w.name for w in node.walk() if not w.downstream]
            results.append({"output_column": out_col, "sources": sorted(set(sources))})
    except Exception:
        return []
    return results
