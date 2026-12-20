"""Official @astrojs/compiler sidecar runner & Knowledge Graph enricher."""

from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess

import networkx as nx


def run_astro_exporter_if_available(repo_path: str | Path, output_dir: str | Path | None = None) -> Path | None:
    """Invoke `tools/astro-exporter/export-astro.mjs` if Node.js & @astrojs/compiler are installed."""
    if shutil.which("node") is None or output_dir is None:
        return None
    root = Path(repo_path)
    if not root.is_dir() or not any(root.rglob("*.astro")):
        return None
    exporter_dir = Path(__file__).resolve().parent.parent / "tools" / "astro-exporter"
    script = exporter_dir / "export-astro.mjs"
    if not script.is_file() or not (exporter_dir / "node_modules" / "@astrojs" / "compiler").is_dir():
        return None
    out_json = Path(output_dir) / "astro_export.json"
    out_json.parent.mkdir(parents=True, exist_ok=True)
    try:
        proc = subprocess.run(
            ["node", str(script), str(root), str(out_json)],
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
        if proc.returncode == 0 and out_json.is_file():
            return out_json
    except Exception:
        pass
    return None


def enrich_graph_with_astro_compiler(
    graph: nx.DiGraph,
    repo_path: str | Path,
    output_dir: str | Path | None = None,
) -> dict[str, int]:
    """Import `astro_export.json` (pre-generated or from live @astrojs/compiler) into the KG."""
    root = Path(repo_path)
    stats = {"files": 0, "ssr_pages": 0, "component_edges": 0, "directives": 0}
    if not root.is_dir():
        return stats

    candidates = sorted(p for p in root.rglob("astro_export.json") if p.is_file() and ".git" not in p.parts)
    live_out = run_astro_exporter_if_available(root, output_dir=output_dir)
    if live_out is not None:
        candidates.append(live_out)

    for path in candidates:
        try:
            payload = json.loads(path.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            continue
        for entry in payload.get("files") or []:
            rel = str(entry.get("relative_path", "")).replace("\\", "/")
            if not rel:
                continue
            file_id = f"file:{rel}"
            is_ssr = entry.get("is_ssr")
            directives = list(entry.get("directives") or [])
            if not graph.has_node(file_id):
                graph.add_node(file_id, node_type="File", label=rel, language="astro", source="astro_compiler")
            graph.nodes[file_id]["astro_ssr"] = is_ssr
            graph.nodes[file_id]["astro_directives"] = directives
            graph.nodes[file_id]["astro_scripts"] = int(entry.get("script_count", 0))
            graph.nodes[file_id]["astro_styles"] = int(entry.get("style_count", 0))
            stats["files"] += 1
            if is_ssr is True:
                stats["ssr_pages"] += 1
            stats["directives"] += len(directives)
            for comp in entry.get("components") or []:
                comp_id = f"astro:component:{comp}"
                if not graph.has_node(comp_id):
                    graph.add_node(comp_id, node_type="ClassOrComponent", label=str(comp), kind="astro_component", source="astro_compiler")
                graph.add_edge(file_id, comp_id, edge_type="ASTRO_RENDERS_COMPONENT", resolved=True, source="astro_compiler")
                stats["component_edges"] += 1
    return stats
