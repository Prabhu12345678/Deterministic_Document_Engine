"""Cross-service API contract importer (OpenAPI/Swagger, AsyncAPI, GraphQL, gRPC .proto)."""

from __future__ import annotations

import json
from pathlib import Path
import re
from typing import Any

import networkx as nx
import yaml


def _parse_yaml_or_json(path: Path) -> dict[str, Any] | None:
    try:
        raw = path.read_text(encoding="utf-8", errors="replace")
        data = json.loads(raw) if path.suffix.lower() == ".json" else yaml.safe_load(raw)
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def enrich_graph_with_api_specs(graph: nx.DiGraph, repo_path: str | Path) -> dict[str, int]:
    """Discover OpenAPI, AsyncAPI, GraphQL, and gRPC specs and link them into the Knowledge Graph."""
    root = Path(repo_path)
    stats = {"openapi_endpoints": 0, "asyncapi_channels": 0, "graphql_types": 0, "grpc_rpcs": 0}
    if not root.is_dir():
        return stats

    ignore_parts = {".git", "node_modules", ".venv", "venv", "dist", "build"}
    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(p in ignore_parts for p in path.parts):
            continue
        suffix = path.suffix.lower()
        rel = path.relative_to(root).as_posix()

        # OpenAPI / Swagger / AsyncAPI
        if suffix in (".yaml", ".yml", ".json"):
            data = _parse_yaml_or_json(path)
            if not data:
                continue
            if "openapi" in data or "swagger" in data:
                paths = data.get("paths") or {}
                if isinstance(paths, dict):
                    for route, methods in paths.items():
                        if not isinstance(methods, dict):
                            continue
                        for http_m in methods:
                            ml = str(http_m).upper()
                            if ml in ("GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"):
                                ep_id = f"endpoint:{ml}:{route}"
                                if not graph.has_node(ep_id):
                                    graph.add_node(ep_id, node_type="APIEndpoint", label=f"{ml} {route}", source="openapi")
                                spec_id = f"spec:openapi:{rel}"
                                if not graph.has_node(spec_id):
                                    graph.add_node(spec_id, node_type="APISpec", label=rel, kind="openapi")
                                graph.add_edge(spec_id, ep_id, edge_type="SPECIFIES_ENDPOINT", source="openapi")
                                stats["openapi_endpoints"] += 1
            elif "asyncapi" in data:
                channels = data.get("channels") or {}
                if isinstance(channels, dict):
                    for ch_name in channels:
                        tp_id = f"topic:{ch_name}"
                        if not graph.has_node(tp_id):
                            graph.add_node(tp_id, node_type="MessageTopic", label=str(ch_name), source="asyncapi")
                        spec_id = f"spec:asyncapi:{rel}"
                        if not graph.has_node(spec_id):
                            graph.add_node(spec_id, node_type="APISpec", label=rel, kind="asyncapi")
                        graph.add_edge(spec_id, tp_id, edge_type="SPECIFIES_CHANNEL", source="asyncapi")
                        stats["asyncapi_channels"] += 1

        # GraphQL schemas
        elif suffix in (".graphql", ".gql"):
            text = path.read_text(encoding="utf-8", errors="replace")
            spec_id = f"spec:graphql:{rel}"
            graph.add_node(spec_id, node_type="APISpec", label=rel, kind="graphql")
            for m in re.finditer(r"\b(type|input|interface|enum)\s+([A-Za-z_][A-Za-z0-9_]*)", text):
                t_id = f"graphql:{m.group(2)}"
                graph.add_node(t_id, node_type="GraphQLType", label=m.group(2), kind=m.group(1), source="graphql")
                graph.add_edge(spec_id, t_id, edge_type="SPECIFIES_SCHEMA", source="graphql")
                stats["graphql_types"] += 1

        # gRPC .proto definitions
        elif suffix == ".proto":
            text = path.read_text(encoding="utf-8", errors="replace")
            spec_id = f"spec:grpc:{rel}"
            graph.add_node(spec_id, node_type="APISpec", label=rel, kind="grpc")
            for m in re.finditer(r"\brpc\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(([^)]*)\)\s*returns\s*\(([^)]*)\)", text):
                rpc_id = f"grpc:{rel}:{m.group(1)}"
                graph.add_node(
                    rpc_id,
                    node_type="APIEndpoint",
                    label=f"gRPC {m.group(1)}",
                    request=m.group(2).strip(),
                    response=m.group(3).strip(),
                    source="grpc",
                )
                graph.add_edge(spec_id, rpc_id, edge_type="SPECIFIES_ENDPOINT", source="grpc")
                stats["grpc_rpcs"] += 1

    return stats
