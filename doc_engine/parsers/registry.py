"""Adapter discovery via built-ins, Python entry_points, and YAML rule packs."""

from __future__ import annotations

from importlib.metadata import entry_points
from pathlib import Path

from doc_engine.parsers.base import (
    DeclarativeYamlAdapter,
    FrameworkAdapter,
    get_builtin_adapters,
)


def load_declarative_yaml_adapters(rules_dir: str | Path) -> list[FrameworkAdapter]:
    """Load zero-code DeclarativeYamlAdapter specs from *.yaml files in rules_dir."""
    root = Path(rules_dir)
    if not root.is_dir():
        return []
    adapters: list[FrameworkAdapter] = []
    for path in sorted(root.glob("*.yaml")) + sorted(root.glob("*.yml")):
        try:
            adapters.append(DeclarativeYamlAdapter.from_yaml_file(path))
        except Exception:
            continue
    return adapters


def discover_adapters(extra_rules_dir: str | Path | None = None) -> list[FrameworkAdapter]:
    """Discover adapters from built-in registry, pip entry_points, and YAML rule packs."""
    adapters: list[FrameworkAdapter] = get_builtin_adapters()

    # Load external pip plugins registered under [project.entry-points."doc_engine.framework_adapters"]
    try:
        eps = entry_points(group="doc_engine.framework_adapters")
        for ep in eps:
            try:
                loaded = ep.load()
                instance = loaded() if isinstance(loaded, type) else loaded
                if isinstance(instance, FrameworkAdapter):
                    adapters.append(instance)
            except Exception:
                continue
    except Exception:
        pass

    if extra_rules_dir:
        adapters.extend(load_declarative_yaml_adapters(extra_rules_dir))

    return adapters
