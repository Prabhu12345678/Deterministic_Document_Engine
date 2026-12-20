"""Publication-grade offline diagram & chart renderer.

Uses Graphviz (`dot`) for hierarchical UML/ER/Architecture/State layouts (SVG + high-DPI PNG)
and Matplotlib for executive metrics charts whenever installed, with a crisp TrueType-font
high-DPI Pillow fallback so diagrams remain readable in zero-dependency environments.
"""

from __future__ import annotations

import html
from pathlib import Path
import shutil
import subprocess
from typing import Any

import networkx as nx
from PIL import Image, ImageDraw, ImageFont

from doc_engine.models import BusinessUseCase, GraphMetrics, RepositoryAnalysis, StateTransition

_FONT_PATHS_BOLD = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
)
_FONT_PATHS_REG = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
)


def _load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = _FONT_PATHS_BOLD if bold else _FONT_PATHS_REG
    for fp in candidates:
        if Path(fp).is_file():
            try:
                return ImageFont.truetype(fp, size=size)
            except Exception:
                pass
    return ImageFont.load_default()


def has_graphviz() -> bool:
    return shutil.which("dot") is not None


def _render_dot(dot_src: str, out_png: Path, out_svg: Path | None = None, dpi: int = 180) -> bool:
    """Render Graphviz DOT source to high-DPI PNG (and optional SVG)."""
    if not has_graphviz():
        return False
    out_png.parent.mkdir(parents=True, exist_ok=True)
    try:
        subprocess.run(
            ["dot", f"-Gdpi={dpi}", "-Tpng", "-o", str(out_png)],
            input=dot_src.encode("utf-8"),
            check=True,
            capture_output=True,
            timeout=30,
        )
        if out_svg is not None:
            subprocess.run(
                ["dot", "-Tsvg", "-o", str(out_svg)],
                input=dot_src.encode("utf-8"),
                check=True,
                capture_output=True,
                timeout=30,
            )
        return out_png.is_file() and out_png.stat().st_size > 0
    except Exception:
        return False


def _esc(val: str) -> str:
    return html.escape(str(val), quote=True)


def render_component_architecture_graphviz(
    analysis: RepositoryAnalysis,
    graph: nx.DiGraph,
    out_png: Path,
) -> bool:
    """Render layered System Component Architecture with swimlanes, arrows, and legend."""
    lines = [
        "digraph Architecture {",
        '  graph [rankdir=LR, bgcolor="#f8fafc", fontname="DejaVu Sans", fontsize=11, pad="0.4", nodesep="0.5", ranksep="0.9", splines=ortho, label=<<b>System Component Architecture: '
        + _esc(analysis.repo_name)
        + '</b><br/><font point-size="9" color="#64748b">'
        + _esc(f"{len(analysis.modules)} modules · {len(analysis.files)} files · {graph.number_of_nodes()} KG nodes · {graph.number_of_edges()} edges")
        + "</font>>, labelloc=t];",
        '  node [fontname="DejaVu Sans", fontsize=10, style="rounded,filled", margin="0.16,0.10"];',
        '  edge [fontname="DejaVu Sans", fontsize=8, color="#475569", arrowsize=0.8];',
    ]

    # Cluster modules
    lines.append('  subgraph cluster_modules { label="Service Modules & Applications"; color="#2563eb"; style="rounded,dashed"; bgcolor="#eff6ff";')
    mod_ids: set[str] = set()
    for mod in analysis.modules:
        mid = "mod_" + "".join(c if c.isalnum() else "_" for c in mod.name)
        mod_ids.add(mid)
        fws = ", ".join(mod.frameworks[:2]) or ", ".join(mod.languages[:2]) or "Core"
        has_risk = any(not st.is_pinned for df in mod.dockerfiles for st in df.stages)
        border = "#dc2626" if has_risk else "#1d4ed8"
        badge = "⚠ UNPINNED" if has_risk else "✓ VERIFIED"
        badge_col = "#dc2626" if has_risk else "#15803d"
        lbl = (
            f'<<table border="0" cellborder="0" cellspacing="2">'
            f'<tr><td><b>{_esc(mod.name)}</b></td></tr>'
            f'<tr><td><font point-size="8" color="#334155">{_esc(fws[:34])}</font></td></tr>'
            f'<tr><td><font point-size="8" color="#64748b">{mod.file_count} files</font> '
            f'<font point-size="7" color="{badge_col}"><b>{badge}</b></font></td></tr>'
            f"</table>>"
        )
        lines.append(f'    {mid} [shape=box, fillcolor="#ffffff", color="{border}", penwidth=1.6, label={lbl}];')
    lines.append("  }")

    # Cluster Data Persistence (domain tables/views/entities only)
    real_dbs = sorted(
        {db.name: db for f in analysis.files for db in f.database_entities if db.kind in ("table", "entity", "view", "procedure")}.values(),
        key=lambda d: d.name,
    )[:18]
    if real_dbs:
        lines.append('  subgraph cluster_data { label="Data & Persistence Layer"; color="#0f766e"; style="rounded,dashed"; bgcolor="#f0fdfa";')
        for db in real_dbs:
            did = "db_" + "".join(c if c.isalnum() else "_" for c in db.name)
            lines.append(
                f'    {did} [shape=cylinder, fillcolor="#ffffff", color="#0f766e", penwidth=1.4, '
                f'label=<<font point-size="9"><b>{_esc(db.name[:24])}</b></font><br/><font point-size="7" color="#64748b">{_esc(db.kind)}</font>>];'
            )
        lines.append("  }")

    # Cluster Messaging Topics
    topics = sorted({t.topic for f in analysis.files for t in f.message_topics})[:10]
    if topics:
        lines.append('  subgraph cluster_msg { label="Async Messaging"; color="#7c3aed"; style="rounded,dashed"; bgcolor="#f5f3ff";')
        for tp in topics:
            tid = "tp_" + "".join(c if c.isalnum() else "_" for c in tp)
            lines.append(f'    {tid} [shape=component, fillcolor="#ffffff", color="#7c3aed", label="{_esc(tp[:24])}"];')
        lines.append("  }")

    # Add real KG edges between modules, DBs, and topics
    seen_e: set[tuple[str, str, str]] = set()
    real_db_names = {d.name for d in real_dbs}
    for u, v, d in graph.edges(data=True):
        et = d.get("edge_type", "")
        u_lbl = graph.nodes[u].get("label", "")
        v_lbl = graph.nodes[v].get("label", "")
        if graph.nodes[u].get("node_type") == "ServiceModule" and et == "MAPS_TO_TABLE" and v_lbl in real_db_names:
            mid = "mod_" + "".join(c if c.isalnum() else "_" for c in u_lbl)
            did = "db_" + "".join(c if c.isalnum() else "_" for c in v_lbl)
            if (mid, did, et) not in seen_e:
                seen_e.add((mid, did, et))
                lines.append(f'  {mid} -> {did} [color="#0f766e", label="SQL/ORM"];')
        elif graph.nodes[u].get("node_type") == "ServiceModule" and et in ("PUBLISHES_EVENT", "CONSUMES_EVENT"):
            mid = "mod_" + "".join(c if c.isalnum() else "_" for c in u_lbl)
            tid = "tp_" + "".join(c if c.isalnum() else "_" for c in v_lbl)
            if (mid, tid, et) not in seen_e and v_lbl in topics:
                seen_e.add((mid, tid, et))
                elbl = "pub" if et == "PUBLISHES_EVENT" else "sub"
                lines.append(f'  {mid} -> {tid} [color="#7c3aed", style=dashed, label="{elbl}"];')

    lines.append("}")
    return _render_dot("\n".join(lines), out_png, out_png.with_suffix(".svg"))


def render_er_diagram_graphviz(analysis: RepositoryAnalysis, out_png: Path) -> bool:
    """Render true HTML-table ER diagram with columns and FOREIGN_KEY_TO edges."""
    tables = {
        db.name: db
        for f in analysis.files
        for db in f.database_entities
        if db.kind in ("table", "entity", "view")
    }
    if not tables:
        return False
    lines = [
        "digraph ER {",
        '  graph [rankdir=LR, bgcolor="#f8fafc", fontname="DejaVu Sans", pad="0.4", nodesep="0.5", ranksep="0.8", label=<<b>Entity-Relationship (ER) Schema: '
        + _esc(analysis.repo_name)
        + "</b>>, labelloc=t];",
        '  node [shape=plain, fontname="DejaVu Sans", fontsize=9];',
        '  edge [fontname="DejaVu Sans", fontsize=8, color="#334155", arrowhead=crow];',
    ]
    for tname, db in sorted(tables.items())[:22]:
        tid = "t_" + "".join(c if c.isalnum() else "_" for c in tname)
        rows = [
            f'<tr><td bgcolor="#0f766e" colspan="2" align="left"><font color="#ffffff"><b>{_esc(tname)}</b></font></td></tr>'
        ]
        if db.columns:
            for col in db.columns[:10]:
                rows.append(
                    f'<tr><td align="left" bgcolor="#ffffff">{_esc(col.name)}</td>'
                    f'<td align="right" bgcolor="#f8fafc"><font color="#64748b">{_esc(col.type_annotation[:16])}</font></td></tr>'
                )
            if len(db.columns) > 10:
                rows.append(
                    f'<tr><td colspan="2" bgcolor="#f1f5f9"><font color="#64748b">+{len(db.columns) - 10} more column(s)</font></td></tr>'
                )
        else:
            rows.append(f'<tr><td colspan="2" bgcolor="#ffffff"><font color="#64748b">{_esc(db.kind)}</font></td></tr>')
        tbl_html = f'<<table border="1" cellborder="0" cellspacing="0" cellpadding="4" color="#0f766e">{"".join(rows)}</table>>'
        lines.append(f"  {tid} [label={tbl_html}];")

    seen_fk: set[tuple[str, str, str]] = set()
    for tname, db in sorted(tables.items())[:22]:
        src = "t_" + "".join(c if c.isalnum() else "_" for c in tname)
        for fk in db.foreign_keys:
            rt = fk.get("ref_table", "")
            if rt in tables:
                dst = "t_" + "".join(c if c.isalnum() else "_" for c in rt)
                key = (src, dst, fk.get("column", ""))
                if key not in seen_fk:
                    seen_fk.add(key)
                    lines.append(f'  {src} -> {dst} [label="{_esc(fk.get("column", "fk"))}"];')
    lines.append("}")
    return _render_dot("\n".join(lines), out_png, out_png.with_suffix(".svg"))


def render_state_diagram_graphviz(transitions: list[StateTransition], repo_name: str, out_png: Path) -> bool:
    if not transitions:
        return False
    lines = [
        "digraph State {",
        '  graph [rankdir=LR, bgcolor="#f8fafc", fontname="DejaVu Sans", pad="0.4", label=<<b>Entity Lifecycle State Transitions: '
        + _esc(repo_name)
        + "</b>>, labelloc=t];",
        '  node [shape=box, style="rounded,filled", fillcolor="#ffffff", color="#2563eb", fontname="DejaVu Sans", fontsize=9];',
        '  edge [fontname="DejaVu Sans", fontsize=8, color="#475569"];',
    ]
    for tr in transitions[:30]:
        s1 = "st_" + "".join(c if c.isalnum() else "_" for c in f"{tr.entity_name}_{tr.from_state}")
        s2 = "st_" + "".join(c if c.isalnum() else "_" for c in f"{tr.entity_name}_{tr.to_state}")
        lines.append(f'  {s1} [label="{_esc(tr.entity_name)}\\n{_esc(tr.from_state)}"];')
        lines.append(f'  {s2} [label="{_esc(tr.entity_name)}\\n{_esc(tr.to_state)}"];')
        lines.append(f'  {s1} -> {s2} [label="{_esc(tr.trigger[:28])}"];')
    lines.append("}")
    return _render_dot("\n".join(lines), out_png, out_png.with_suffix(".svg"))


def render_metrics_charts(analysis: RepositoryAnalysis, metrics: GraphMetrics, out_dir: Path) -> dict[str, str]:
    """Render executive Blast-Radius & Layer Composition charts using Matplotlib (or crisp Pillow)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    rendered: dict[str, str] = {}
    blast_path = out_dir / "metrics_blast_radius.png"
    layer_path = out_dir / "metrics_layer_composition.png"

    mods = sorted(analysis.modules, key=lambda m: (-metrics.blast_radius.get(m.name, 0), m.name))[:10]
    labels = [m.name for m in mods] or ["repo"]
    blast_vals = [metrics.blast_radius.get(m.name, 0) for m in mods] or [0]
    cc_vals = [metrics.module_complexity.get(m.name, 1.0) for m in mods] or [1.0]

    # File count by language
    lang_counts: dict[str, int] = {}
    for pf in analysis.files:
        lang_counts[pf.language] = lang_counts.get(pf.language, 0) + 1
    top_langs = sorted(lang_counts.items(), key=lambda x: (-x[1], x[0]))[:8]

    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        # Chart 1: Blast Radius & Avg Max Complexity
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2), facecolor="#f8fafc")
        y_pos = range(len(labels))
        ax1.barh(y_pos, blast_vals, color="#2563eb", edgecolor="#1e3a8a")
        ax1.set_yticks(list(y_pos))
        ax1.set_yticklabels(labels, fontsize=9)
        ax1.invert_yaxis()
        ax1.set_title("Module Blast Radius (KG Nodes)", fontsize=11, fontweight="bold", color="#0f172a")
        ax1.set_xlabel("Connected Nodes")
        ax1.grid(axis="x", linestyle="--", alpha=0.4)

        ax2.barh(y_pos, cc_vals, color="#d97706", edgecolor="#92400e")
        ax2.set_yticks(list(y_pos))
        ax2.set_yticklabels(labels, fontsize=9)
        ax2.invert_yaxis()
        ax2.set_title("Avg Max Cyclomatic Complexity", fontsize=11, fontweight="bold", color="#0f172a")
        ax2.set_xlabel("Cyclomatic Complexity")
        ax2.grid(axis="x", linestyle="--", alpha=0.4)

        fig.suptitle(f"Engineering Risk & Impact Profile — {analysis.repo_name}", fontsize=13, fontweight="bold", color="#0f172a")
        plt.tight_layout(rect=[0, 0, 1, 0.93])
        fig.savefig(blast_path, dpi=180, facecolor="#f8fafc")
        plt.close(fig)
        rendered["metrics_blast_radius"] = str(blast_path)

        # Chart 2: Language Composition
        if top_langs:
            fig, ax = plt.subplots(figsize=(7.2, 4.2), facecolor="#f8fafc")
            l_names = [k for k, _ in top_langs]
            l_vals = [v for _, v in top_langs]
            colors = ["#2563eb", "#0f766e", "#7c3aed", "#d97706", "#dc2626", "#0284c7", "#4f46e5", "#64748b"]
            wedges, texts, autotexts = ax.pie(
                l_vals,
                labels=l_names,
                autopct="%1.0f%%",
                startangle=140,
                colors=colors[: len(l_vals)],
                pctdistance=0.78,
            )
            centre = plt.Circle((0, 0), 0.55, fc="#f8fafc")
            ax.add_artist(centre)
            ax.set_title(f"Repository Language Breakdown ({len(analysis.files)} files)", fontsize=12, fontweight="bold", color="#0f172a")
            plt.tight_layout()
            fig.savefig(layer_path, dpi=180, facecolor="#f8fafc")
            plt.close(fig)
            rendered["metrics_layer_composition"] = str(layer_path)
    except Exception:
        # High-DPI TrueType Pillow fallback chart
        img = Image.new("RGB", (1200, 480), color=(248, 250, 252))
        draw = ImageDraw.Draw(img)
        f_title = _load_font(22, bold=True)
        f_sub = _load_font(15, bold=True)
        f_lbl = _load_font(13, bold=False)
        draw.rectangle([0, 0, 1200, 62], fill=(15, 23, 42))
        draw.text((28, 18), f"Module Blast Radius & Complexity — {analysis.repo_name}", fill=(255, 255, 255), font=f_title)
        max_b = max(blast_vals) or 1
        y = 100
        draw.text((32, 74), "Blast Radius (KG Nodes)", fill=(30, 41, 59), font=f_sub)
        for lbl, val in zip(labels[:9], blast_vals[:9]):
            bar_w = int((val / max_b) * 420)
            draw.text((32, y + 4), lbl[:20], fill=(15, 23, 42), font=f_lbl)
            draw.rounded_rectangle([200, y, 200 + max(bar_w, 4), y + 26], radius=4, fill=(37, 99, 235))
            draw.text((210 + max(bar_w, 4), y + 4), str(val), fill=(30, 41, 59), font=f_lbl)
            y += 38
        max_c = max(cc_vals) or 1.0
        y = 100
        draw.text((660, 74), "Avg Max Complexity", fill=(30, 41, 59), font=f_sub)
        for lbl, val in zip(labels[:9], cc_vals[:9]):
            bar_w = int((val / max_c) * 360)
            draw.rounded_rectangle([660, y, 660 + max(bar_w, 4), y + 26], radius=4, fill=(217, 119, 6))
            draw.text((670 + max(bar_w, 4), y + 4), f"{val:.1f}", fill=(30, 41, 59), font=f_lbl)
            y += 38
        img.save(blast_path, format="PNG")
        rendered["metrics_blast_radius"] = str(blast_path)

    return rendered


def render_component_png_hd(analysis: RepositoryAnalysis, out_path: Path, graph: nx.DiGraph | None = None) -> str:
    """High-DPI TrueType component architecture fallback with clear arrows and legend."""
    if graph is not None and render_component_architecture_graphviz(analysis, graph, out_path):
        return str(out_path)

    mods = analysis.modules
    cols = max(1, min(3, len(mods)))
    rows = max(1, (len(mods) + cols - 1) // cols)
    width = 1480
    height = max(540, 210 + rows * 215)

    img = Image.new("RGB", (width, height), color=(248, 250, 252))
    draw = ImageDraw.Draw(img)
    f_title = _load_font(26, bold=True)
    f_sub = _load_font(14, bold=False)
    f_card_t = _load_font(18, bold=True)
    f_body = _load_font(14, bold=False)
    f_badge = _load_font(13, bold=True)

    draw.rectangle([0, 0, width, 86], fill=(15, 23, 42))
    draw.text((34, 18), f"System Component Architecture: {analysis.repo_name}", fill=(255, 255, 255), font=f_title)
    draw.text(
        (34, 54),
        f"{len(mods)} Module(s)  ·  {len(analysis.files)} File(s)  ·  Master SHA-256: {analysis.master_sha256[:24]}...",
        fill=(148, 163, 184),
        font=f_sub,
    )

    box_w, box_h = 420, 160
    gap_x, gap_y = 55, 48
    start_x, start_y = 55, 120

    for idx, mod in enumerate(mods):
        r = idx // cols
        c = idx % cols
        x1 = start_x + c * (box_w + gap_x)
        y1 = start_y + r * (box_h + gap_y)
        x2, y2 = x1 + box_w, y1 + box_h

        has_unpinned = any(not st.is_pinned for df in mod.dockerfiles for st in df.stages)
        border_col = (220, 38, 38) if has_unpinned else (37, 99, 235)
        # Drop shadow
        draw.rounded_rectangle([x1 + 4, y1 + 5, x2 + 4, y2 + 5], radius=12, fill=(226, 232, 240))
        draw.rounded_rectangle([x1, y1, x2, y2], radius=12, fill=(255, 255, 255), outline=border_col, width=3)
        draw.rounded_rectangle([x1, y1, x2, y1 + 42], radius=12, fill=border_col)
        draw.rectangle([x1, y1 + 24, x2, y1 + 42], fill=border_col)
        draw.text((x1 + 16, y1 + 10), mod.name[:30], fill=(255, 255, 255), font=f_card_t)

        langs = ", ".join(mod.languages[:4])
        fws = ", ".join(mod.frameworks[:3]) or "Standard"
        draw.text((x1 + 16, y1 + 54), f"Languages: {langs[:34]}", fill=(30, 41, 59), font=f_body)
        draw.text((x1 + 16, y1 + 78), f"Frameworks: {fws[:34]}", fill=(51, 65, 85), font=f_body)
        draw.text((x1 + 16, y1 + 102), f"Files: {mod.file_count}  ·  Merkle: {mod.merkle_sha256[:14]}...", fill=(100, 116, 139), font=f_body)
        badge_txt = "⚠ UNPINNED BASE IMAGE RISK" if has_unpinned else "✓ Supply-Chain Verified"
        badge_col = (220, 38, 38) if has_unpinned else (22, 163, 74)
        draw.text((x1 + 16, y1 + 128), badge_txt, fill=badge_col, font=f_badge)

    # Legend bar
    ly = height - 42
    draw.text((55, ly), "Legend:", fill=(15, 23, 42), font=f_badge)
    draw.rectangle([125, ly + 2, 145, ly + 18], fill=(37, 99, 235))
    draw.text((152, ly + 1), "Verified Module", fill=(51, 65, 85), font=f_body)
    draw.rectangle([295, ly + 2, 315, ly + 18], fill=(220, 38, 38))
    draw.text((322, ly + 1), "Unpinned Container Risk", fill=(51, 65, 85), font=f_body)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    return str(out_path)
