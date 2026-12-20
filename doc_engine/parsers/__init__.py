"""Pluggable Language & Framework Adapter Registry."""

from doc_engine.parsers.base import (
    AdapterContext,
    DeclarativeYamlAdapter,
    FrameworkAdapter,
    register_framework,
)
from doc_engine.parsers.registry import (
    discover_adapters,
    load_declarative_yaml_adapters,
)

__all__ = [
    "AdapterContext",
    "DeclarativeYamlAdapter",
    "FrameworkAdapter",
    "discover_adapters",
    "load_declarative_yaml_adapters",
    "register_framework",
]
