"""Base protocols and declarative YAML adapter for pluggable parsers."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re
from typing import Protocol, runtime_checkable

import yaml

from doc_engine.models import (
    ClassInfo,
    DatabaseEntityInfo,
    EndpointInfo,
    FunctionInfo,
    InfraResourceInfo,
    MessageTopicInfo,
)


@dataclass
class AdapterContext:
    """Mutable enrichment context passed to each matching FrameworkAdapter."""

    rel_path: str
    language: str
    text: str
    classes: list[ClassInfo]
    functions: list[FunctionInfo]
    frameworks: set[str] = field(default_factory=set)
    stereotypes: set[str] = field(default_factory=set)
    endpoints: list[EndpointInfo] = field(default_factory=list)
    message_topics: list[MessageTopicInfo] = field(default_factory=list)
    database_entities: list[DatabaseEntityInfo] = field(default_factory=list)
    infra_resources: list[InfraResourceInfo] = field(default_factory=list)


@runtime_checkable
class FrameworkAdapter(Protocol):
    """Protocol implemented by every built-in or third-party framework adapter."""

    name: str
    languages: tuple[str, ...]

    def detect(self, ctx: AdapterContext) -> bool:
        """Return True when this adapter applies to the file context."""
        ...

    def enrich(self, ctx: AdapterContext) -> None:
        """Populate frameworks, stereotypes, endpoints, topics, DB entities, or infra."""
        ...


_BUILTIN_ADAPTERS: list[FrameworkAdapter] = []


def register_framework(cls):
    """Class decorator registering a built-in FrameworkAdapter."""
    instance = cls()
    _BUILTIN_ADAPTERS.append(instance)
    return cls


def get_builtin_adapters() -> list[FrameworkAdapter]:
    return list(_BUILTIN_ADAPTERS)


class DeclarativeYamlAdapter:
    """Zero-code framework adapter loaded from a YAML rule pack file."""

    def __init__(self, spec: dict):
        self.name = str(spec.get("name", "CustomFramework"))
        self.languages = tuple(str(l) for l in (spec.get("languages") or ()))
        self.match_contains = [str(s) for s in (spec.get("match_contains") or ())]
        self.stereotypes = [str(s) for s in (spec.get("stereotypes") or ())]
        self.endpoint_regex = str(spec.get("endpoint_regex", "") or "")
        self.endpoint_method = str(spec.get("endpoint_method", "GET")).upper()
        self._ep_pat = re.compile(self.endpoint_regex) if self.endpoint_regex else None

    @classmethod
    def from_yaml_file(cls, path: Path) -> "DeclarativeYamlAdapter":
        data = yaml.safe_load(path.read_text(encoding="utf-8", errors="replace")) or {}
        return cls(data)

    def detect(self, ctx: AdapterContext) -> bool:
        if self.languages and ctx.language not in self.languages:
            return False
        if not self.match_contains:
            return False
        return any(token in ctx.text for token in self.match_contains)

    def enrich(self, ctx: AdapterContext) -> None:
        ctx.frameworks.add(self.name)
        for st in self.stereotypes:
            ctx.stereotypes.add(st)
        if self._ep_pat is not None:
            for m in self._ep_pat.finditer(ctx.text):
                line_no = ctx.text[: m.start()].count("\n") + 1
                if m.lastindex and m.lastindex >= 2:
                    method, route = m.group(1).upper(), m.group(2)
                else:
                    method, route = self.endpoint_method, (m.group(1) if m.lastindex else "/")
                ctx.endpoints.append(
                    EndpointInfo(
                        method=method,
                        path=route,
                        handler_name=f"handler_L{line_no}",
                        qualified_handler="",
                        file_path=ctx.rel_path,
                        line=line_no,
                        framework=self.name,
                    )
                )
