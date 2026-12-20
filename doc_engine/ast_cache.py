"""SQLite-backed incremental AST cache (`.doc_engine_cache.db`) for large repositories."""

from __future__ import annotations

import json
import sqlite3
from dataclasses import asdict
from pathlib import Path
from typing import Any

from doc_engine.models import (
    ClassInfo,
    ConfigEntryInfo,
    DatabaseEntityInfo,
    EndpointInfo,
    FunctionInfo,
    InfraResourceInfo,
    MessageTopicInfo,
    ParameterInfo,
    ParsedFile,
    SqlReferenceInfo,
    StatementInfo,
)


def _deserialize_param(d: dict[str, Any]) -> ParameterInfo:
    return ParameterInfo(**d)


def _deserialize_stmt(d: dict[str, Any]) -> StatementInfo:
    return StatementInfo(**d)


def _deserialize_fn(d: dict[str, Any]) -> FunctionInfo:
    return FunctionInfo(
        name=d["name"],
        qualified_name=d["qualified_name"],
        file_path=d["file_path"],
        start_line=d["start_line"],
        end_line=d["end_line"],
        parameters=[_deserialize_param(p) for p in d.get("parameters", [])],
        return_type=d.get("return_type", ""),
        decorators=d.get("decorators", []),
        docstring=d.get("docstring", ""),
        comments=d.get("comments", []),
        calls=d.get("calls", []),
        ordered_calls=d.get("ordered_calls", []),
        statements=[_deserialize_stmt(s) for s in d.get("statements", [])],
        conditionals=d.get("conditionals", []),
        exception_handlers=d.get("exception_handlers", []),
        guard_clauses=d.get("guard_clauses", []),
        state_mutations=d.get("state_mutations", []),
        outbound_calls=d.get("outbound_calls", []),
        published_events=d.get("published_events", []),
        dynamic_constructs=d.get("dynamic_constructs", []),
        cyclomatic_complexity=d.get("cyclomatic_complexity", 1),
        is_async=d.get("is_async", False),
        visibility=d.get("visibility", "public"),
    )


def _deserialize_parsed_file(d: dict[str, Any]) -> ParsedFile:
    return ParsedFile(
        file_path=d["file_path"],
        relative_path=d["relative_path"],
        module_name=d["module_name"],
        language=d["language"],
        sha256_hash=d["sha256_hash"],
        line_count=d["line_count"],
        imports=d.get("imports", []),
        classes=[
            ClassInfo(
                name=c["name"],
                qualified_name=c["qualified_name"],
                file_path=c["file_path"],
                start_line=c["start_line"],
                end_line=c["end_line"],
                kind=c.get("kind", "class"),
                bases=c.get("bases", []),
                decorators=c.get("decorators", []),
                docstring=c.get("docstring", ""),
                fields=[_deserialize_param(p) for p in c.get("fields", [])],
                methods=[_deserialize_fn(m) for m in c.get("methods", [])],
                stereotypes=c.get("stereotypes", []),
                frameworks=c.get("frameworks", []),
            )
            for c in d.get("classes", [])
        ],
        functions=[_deserialize_fn(f) for f in d.get("functions", [])],
        endpoints=[EndpointInfo(**e) for e in d.get("endpoints", [])],
        message_topics=[MessageTopicInfo(**t) for t in d.get("message_topics", [])],
        database_entities=[
            DatabaseEntityInfo(
                name=db["name"],
                table_name=db["table_name"],
                kind=db["kind"],
                file_path=db["file_path"],
                columns=[_deserialize_param(p) for p in db.get("columns", [])],
                foreign_keys=db.get("foreign_keys", []),
                framework=db.get("framework", ""),
            )
            for db in d.get("database_entities", [])
        ],
        infra_resources=[InfraResourceInfo(**inf) for inf in d.get("infra_resources", [])],
        config_entries=[ConfigEntryInfo(**ce) for ce in d.get("config_entries", [])],
        sql_references=[SqlReferenceInfo(**sr) for sr in d.get("sql_references", [])],
        env_vars_used=d.get("env_vars_used", []),
        stereotypes=d.get("stereotypes", []),
        frameworks=d.get("frameworks", []),
        comments=d.get("comments", []),
        dynamic_constructs=d.get("dynamic_constructs", []),
        max_cyclomatic_complexity=d.get("max_cyclomatic_complexity", 1),
        avg_cyclomatic_complexity=d.get("avg_cyclomatic_complexity", 1.0),
    )


class AstCache:
    """SQLite cache mapping (relative_path, sha256_hash) -> serialized ParsedFile."""

    def __init__(self, db_path: str | Path) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(self.db_path))
        self._conn.execute(
            "CREATE TABLE IF NOT EXISTS ast_cache ("
            "relative_path TEXT PRIMARY KEY, "
            "sha256_hash TEXT NOT NULL, "
            "payload_json TEXT NOT NULL)"
        )
        self._conn.commit()

    def get(self, relative_path: str, sha256_hash: str) -> ParsedFile | None:
        row = self._conn.execute(
            "SELECT sha256_hash, payload_json FROM ast_cache WHERE relative_path = ?",
            (relative_path,),
        ).fetchone()
        if not row or row[0] != sha256_hash:
            return None
        try:
            return _deserialize_parsed_file(json.loads(row[1]))
        except Exception:
            return None

    def put(self, pf: ParsedFile) -> None:
        payload = json.dumps(asdict(pf), separators=(",", ":"))
        self._conn.execute(
            "INSERT OR REPLACE INTO ast_cache (relative_path, sha256_hash, payload_json) VALUES (?, ?, ?)",
            (pf.relative_path, pf.sha256_hash, payload),
        )

    def commit(self) -> None:
        self._conn.commit()

    def close(self) -> None:
        self._conn.commit()
        self._conn.close()
