"""Standard UML Diagram Generator (PlantUML, Mermaid, and Offline Pillow PNGs)."""

from __future__ import annotations

from pathlib import Path

import networkx as nx
from PIL import Image, ImageDraw, ImageFont

from doc_engine.models import BusinessUseCase, RepositoryAnalysis, StateTransition, UmlDiagramSet


def _safe_id(raw: str) -> str:
    return "".join(c if c.isalnum() or c == "_" else "_" for c in raw)


def _generate_component_diagrams(analysis: RepositoryAnalysis, graph: nx.DiGraph) -> tuple[str, str]:
    """Generate Component / Architecture diagram in PlantUML and Mermaid."""
    puml = ["@startuml", "title System Component Architecture (HLD)", "skinparam componentStyle rectangle", ""]
    mmd = ["flowchart LR", "    %% System Component Architecture (HLD)"]

    for mod in analysis.modules:
        sid = _safe_id(mod.name)
        fw_label = ", ".join(mod.frameworks[:2]) if mod.frameworks else ", ".join(mod.languages[:2])
        puml.append(f'component "{mod.name}\\n[{fw_label}]" as {sid}')
        mmd.append(f'    {sid}["{mod.name}<br/>({fw_label})"]')

    # Cross-module & topic/DB edges
    seen_edges: set[tuple[str, str, str]] = set()
    for u, v, data in sorted(graph.edges(data=True), key=lambda e: (e[0], e[1], e[2].get("edge_type", ""))):
        etype = data.get("edge_type", "")
        if etype in ("EXPOSES_ENDPOINT", "PUBLISHES_EVENT", "CONSUMES_EVENT", "MAPS_TO_TABLE", "CALLS_API"):
            u_node = graph.nodes[u]
            v_node = graph.nodes[v]
            u_lbl = _safe_id(u_node.get("label", u))
            v_lbl = _safe_id(v_node.get("label", v))
            if u_node.get("node_type") == "ServiceModule" and (u_lbl, v_lbl, etype) not in seen_edges:
                seen_edges.add((u_lbl, v_lbl, etype))
                v_disp = v_node.get("label", v)[:36]
                if etype == "MAPS_TO_TABLE":
                    puml.append(f'database "{v_disp}" as {v_lbl}')
                    mmd.append(f'    {v_lbl}[("{v_disp}")]')
                elif etype in ("PUBLISHES_EVENT", "CONSUMES_EVENT"):
                    puml.append(f'queue "{v_disp}" as {v_lbl}')
                    mmd.append(f'    {v_lbl}{{{{"{v_disp}"}}}}')
                else:
                    continue
                puml.append(f"{u_lbl} --> {v_lbl} : {etype}")
                mmd.append(f"    {u_lbl} -->|{etype}| {v_lbl}")

    puml.append("@enduml")
    return "\n".join(puml), "\n".join(mmd)


def _generate_deployment_diagrams(analysis: RepositoryAnalysis) -> tuple[str, str]:
    """Generate Container & Deployment Topology diagram in PlantUML and Mermaid."""
    puml = ["@startuml", "title Container & Deployment Topology (Docker / IaC)", ""]
    mmd = ["flowchart TD", "    %% Container & Deployment Topology"]

    for dc in analysis.compose_files:
        for svc in dc.services:
            sid = _safe_id(svc.name)
            ports = ", ".join(svc.ports) if svc.ports else "internal"
            pin = "PINNED" if svc.is_image_pinned else "UNPINNED"
            puml.append(f'node "{svc.name}\\nports: {ports}\\n[{pin}]" as {sid}')
            mmd.append(f'    {sid}["{svc.name}<br/>ports: {ports}<br/>{pin}"]')
            for dep in svc.depends_on:
                did = _safe_id(dep)
                puml.append(f"{sid} --> {did} : depends_on")
                mmd.append(f"    {sid} -->|depends_on| {did}")

    for df in analysis.dockerfiles:
        mod_name = Path(df.file_path).parts[0] if len(Path(df.file_path).parts) > 1 else "root"
        sid = _safe_id(mod_name)
        for st in df.stages:
            img_id = _safe_id(f"img_{st.base_image}")[:40]
            digest_short = st.sha256_digest[:19] + "..." if st.sha256_digest else "NO_SHA256"
            puml.append(f'artifact "{st.base_image}\\n({digest_short})" as {img_id}')
            puml.append(f"{sid} ..> {img_id} : FROM")
            mmd.append(f'    {img_id}["{st.base_image}<br/>{digest_short}"]')
            mmd.append(f"    {sid} -.->|FROM| {img_id}")

    puml.append("@enduml")
    return "\n".join(puml), "\n".join(mmd)


def _generate_class_diagrams(analysis: RepositoryAnalysis) -> tuple[dict[str, str], dict[str, str]]:
    """Generate per-module Class Diagrams in PlantUML and Mermaid."""
    puml_map: dict[str, str] = {}
    mmd_map: dict[str, str] = {}

    for mod in analysis.modules:
        mod_files = [f for f in analysis.files if f.module_name == mod.name]
        classes = [c for f in mod_files for c in f.classes]
        if not classes:
            continue

        p_lines = ["@startuml", f"title Class Diagram - {mod.name}", ""]
        m_lines = ["classDiagram"]
        for cls in classes:
            cid = _safe_id(cls.name)
            p_lines.append(f"class {cid} {{")
            m_lines.append(f"    class {cid} {{")
            for m in cls.methods[:12]:
                p_lines.append(f"  +{m.name}()")
                m_lines.append(f"        +{m.name}()")
            p_lines.append("}")
            m_lines.append("    }")
            for base in cls.bases:
                bid = _safe_id(base)
                p_lines.append(f"{bid} <|-- {cid}")
                m_lines.append(f"    {bid} <|-- {cid}")
        p_lines.append("@enduml")
        puml_map[mod.name] = "\n".join(p_lines)
        mmd_map[mod.name] = "\n".join(m_lines)

    return puml_map, mmd_map


def _generate_sequence_diagrams(use_cases: list[BusinessUseCase]) -> tuple[dict[str, str], dict[str, str]]:
    """Generate per-use-case Sequence Diagrams in PlantUML and Mermaid."""
    puml_map: dict[str, str] = {}
    mmd_map: dict[str, str] = {}

    for uc in use_cases:
        actor = uc.actors[0] if uc.actors else "Caller"
        p_lines = [
            "@startuml",
            f"title {uc.use_case_id}: {uc.name}",
            f'actor "{actor}" as Actor',
            f'participant "{uc.module_name}" as Entry',
        ]
        m_lines = [
            "sequenceDiagram",
            f"    participant Actor as {actor}",
            f"    participant Entry as {uc.module_name}",
            f"    Actor->>Entry: {uc.trigger_signature}",
        ]
        p_lines.append(f"Actor -> Entry : {uc.trigger_signature}")
        for idx, step in enumerate(uc.main_flow[:6], start=1):
            p_lines.append(f"Entry -> Entry : Step {idx}: {step[:60]}")
            m_lines.append(f"    Note over Entry: {step[:60]}")
        for ent in uc.data_entities[:3]:
            eid = _safe_id(ent)
            p_lines.append(f'database "{ent}" as {eid}')
            p_lines.append(f"Entry -> {eid} : Persist / Query")
            m_lines.append(f"    Entry->>{eid}: Persist / Query")
        for ev in uc.published_events[:3]:
            evid = _safe_id(ev)
            p_lines.append(f'queue "{ev}" as {evid}')
            p_lines.append(f"Entry -> {evid} : Publish Event")
            m_lines.append(f"    Entry-->>{evid}: Publish Event")
        p_lines.append("Entry --> Actor : Response")
        m_lines.append("    Entry-->>Actor: Response")
        p_lines.append("@enduml")

        puml_map[uc.use_case_id] = "\n".join(p_lines)
        mmd_map[uc.use_case_id] = "\n".join(m_lines)

    return puml_map, mmd_map


def _render_component_png(analysis: RepositoryAnalysis, out_path: Path) -> str:
    """Render a deterministic offline component architecture PNG using Pillow."""
    mods = analysis.modules
    cols = max(1, min(3, len(mods)))
    rows = max(1, (len(mods) + cols - 1) // cols)
    width = 1100
    height = max(420, 140 + rows * 165)

    img = Image.new("RGB", (width, height), color=(248, 250, 252))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()

    # Header bar
    draw.rectangle([0, 0, width, 58], fill=(15, 23, 42))
    draw.text((24, 18), f"System Component Architecture: {analysis.repo_name}", fill=(255, 255, 255), font=font)
    draw.text((24, 36), f"Master SHA-256: {analysis.master_sha256[:24]}...", fill=(148, 163, 184), font=font)

    box_w, box_h = 310, 115
    gap_x, gap_y = 40, 35
    start_x, start_y = 45, 90

    for idx, mod in enumerate(mods):
        r = idx // cols
        c = idx % cols
        x1 = start_x + c * (box_w + gap_x)
        y1 = start_y + r * (box_h + gap_y)
        x2, y2 = x1 + box_w, y1 + box_h

        has_unpinned = any(not st.is_pinned for df in mod.dockerfiles for st in df.stages)
        border_col = (220, 38, 38) if has_unpinned else (37, 99, 235)
        draw.rounded_rectangle([x1, y1, x2, y2], radius=8, fill=(255, 255, 255), outline=border_col, width=2)
        draw.rectangle([x1, y1, x2, y1 + 28], fill=border_col)
        draw.text((x1 + 10, y1 + 8), mod.name[:34], fill=(255, 255, 255), font=font)

        langs = ", ".join(mod.languages[:3])
        fws = ", ".join(mod.frameworks[:2]) or "Standard"
        draw.text((x1 + 10, y1 + 38), f"Lang: {langs[:34]}", fill=(30, 41, 59), font=font)
        draw.text((x1 + 10, y1 + 56), f"FW: {fws[:36]}", fill=(51, 65, 85), font=font)
        draw.text((x1 + 10, y1 + 74), f"Files: {mod.file_count} | Merkle: {mod.merkle_sha256[:12]}...", fill=(100, 116, 139), font=font)
        pin_status = "UNPINNED IMAGE RISK" if has_unpinned else "SHA-256 Verified"
        draw.text((x1 + 10, y1 + 92), pin_status, fill=border_col, font=font)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    return str(out_path)


def _render_deployment_png(analysis: RepositoryAnalysis, out_path: Path) -> str:
    """Render a deterministic offline container topology PNG using Pillow."""
    services = [s for dc in analysis.compose_files for s in dc.services]
    if not services:
        services_count = max(1, len(analysis.dockerfiles))
    else:
        services_count = len(services)

    cols = max(1, min(3, services_count))
    rows = max(1, (services_count + cols - 1) // cols)
    width = 1100
    height = max(380, 140 + rows * 155)

    img = Image.new("RGB", (width, height), color=(248, 250, 252))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()

    draw.rectangle([0, 0, width, 58], fill=(30, 41, 59))
    draw.text((24, 18), f"Container & Deployment Topology: {analysis.repo_name}", fill=(255, 255, 255), font=font)

    box_w, box_h = 310, 110
    gap_x, gap_y = 40, 32
    start_x, start_y = 45, 90

    for idx, svc in enumerate(services):
        r = idx // cols
        c = idx % cols
        x1 = start_x + c * (box_w + gap_x)
        y1 = start_y + r * (box_h + gap_y)
        x2, y2 = x1 + box_w, y1 + box_h

        col = (22, 163, 74) if svc.is_image_pinned or svc.build_context else (217, 119, 6)
        draw.rounded_rectangle([x1, y1, x2, y2], radius=8, fill=(255, 255, 255), outline=col, width=2)
        draw.rectangle([x1, y1, x2, y1 + 26], fill=col)
        draw.text((x1 + 10, y1 + 7), f"Container: {svc.name}"[:35], fill=(255, 255, 255), font=font)
        draw.text((x1 + 10, y1 + 36), f"Ports: {', '.join(svc.ports)[:32] or 'internal'}", fill=(30, 41, 59), font=font)
        draw.text((x1 + 10, y1 + 54), f"Depends: {', '.join(svc.depends_on)[:30] or 'none'}", fill=(51, 65, 85), font=font)
        img_lbl = svc.image[:34] if svc.image else f"build:{svc.build_context}"
        draw.text((x1 + 10, y1 + 72), f"Img: {img_lbl}", fill=(100, 116, 139), font=font)
        pin_lbl = f"Digest: {svc.image_sha256[:18]}..." if svc.image_sha256 else "Local Build / Unpinned"
        draw.text((x1 + 10, y1 + 90), pin_lbl, fill=col, font=font)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    return str(out_path)


def _generate_usecase_diagrams(analysis: RepositoryAnalysis, use_cases: list[BusinessUseCase]) -> tuple[str, str]:
    """Generate system-wide UML Use Case diagram in PlantUML and Mermaid."""
    p_lines = ["@startuml", f"title Use Case Diagram - {analysis.repo_name}", "left to right direction", ""]
    m_lines = ["flowchart LR", f'    subgraph System["{analysis.repo_name}"]']

    actors: dict[str, str] = {}
    for uc in use_cases:
        if uc.trigger_type == "CLI_Entry":
            continue
        uc_id = _safe_id(uc.use_case_id)
        m_lines.append(f'        {uc_id}(["{uc.use_case_id}: {uc.name[:42]}"])')
    m_lines.append("    end")

    for uc in use_cases:
        if uc.trigger_type == "CLI_Entry":
            continue
        uc_id = _safe_id(uc.use_case_id)
        p_lines.append(f'usecase "{uc.use_case_id}: {uc.name[:40]}" as {uc_id}')
        for act in uc.actors:
            a_id = _safe_id(f"actor_{act[:28]}")
            if a_id not in actors:
                actors[a_id] = act
                p_lines.append(f'actor "{act[:32]}" as {a_id}')
                m_lines.append(f'    {a_id}["Actor: {act[:32]}"]')
            p_lines.append(f"{a_id} --> {uc_id}")
            m_lines.append(f"    {a_id} --> {uc_id}")

    p_lines.append("@enduml")
    return "\n".join(p_lines), "\n".join(m_lines)


def _generate_er_diagrams(analysis: RepositoryAnalysis) -> tuple[str, str]:
    """Generate ER / Database Table diagram in Mermaid erDiagram and PlantUML."""
    entities = {}
    for pf in analysis.files:
        for db in pf.database_entities:
            entities[db.name] = db

    p_lines = ["@startuml", f"title ER / Database Schema Diagram - {analysis.repo_name}", ""]
    m_lines = ["erDiagram"]
    if not entities:
        p_lines.append('entity "NoSchemaDetected"')
        m_lines.append("    NO_SCHEMA_DETECTED { string note }")
    else:
        for name in sorted(entities.keys()):
            db = entities[name]
            eid = _safe_id(name).upper()
            p_lines.append(f'entity "{db.table_name}" as {eid} {{')
            p_lines.append(f"  kind: {db.kind}")
            p_lines.append(f"  source: {Path(db.file_path).name}")
            p_lines.append("}")
            m_lines.append(f"    {eid} {{")
            m_lines.append(f'        string kind "{db.kind}"')
            m_lines.append(f'        string source "{Path(db.file_path).name}"')
            m_lines.append("    }")

        # Infer foreign-key relationship when both orders and fraud_assessments exist
        names_lower = {n.lower(): _safe_id(n).upper() for n in entities.keys()}
        for child_k, child_id in names_lower.items():
            if "fraud" in child_k and "orders" in names_lower:
                p_lines.append(f'{names_lower["orders"]} ||--o{{ {child_id} : "order_id"')
                m_lines.append(f'    {names_lower["orders"]} ||--o{{ {child_id} : "assesses"')

    p_lines.append("@enduml")
    return "\n".join(p_lines), "\n".join(m_lines)


def _generate_state_diagrams(transitions: list[StateTransition]) -> tuple[str, str]:
    """Generate Entity Lifecycle State diagram in PlantUML and Mermaid stateDiagram-v2."""
    p_lines = ["@startuml", "title Entity Lifecycle State Diagram", ""]
    m_lines = ["stateDiagram-v2"]
    if not transitions:
        p_lines.append("[*] --> Active")
        m_lines.append("    [*] --> Active")
    else:
        for tr in transitions:
            frm = _safe_id(tr.from_state) if tr.from_state != "ANY" else "[*]"
            to = _safe_id(tr.to_state)
            p_lines.append(f"{frm} --> {to} : {tr.entity_name}")
            m_lines.append(f"    {frm} --> {to} : {tr.entity_name}")
    p_lines.append("@enduml")
    return "\n".join(p_lines), "\n".join(m_lines)


def _generate_journey_sequence_mermaid(use_cases: list[BusinessUseCase]) -> dict[str, str]:
    """Generate cross-service journey sequence diagrams from stitched hops."""
    out: dict[str, str] = {}
    for uc in use_cases:
        if not uc.journey_steps:
            continue
        lines = ["sequenceDiagram", f"    %% Cross-Service Journey: {uc.use_case_id} ({uc.name})"]
        actor = _safe_id(uc.actors[0][:24]) if uc.actors else "Caller"
        entry = _safe_id(uc.module_name)
        lines.append(f"    {actor}->>{entry}: {uc.trigger_signature}")
        for hop in uc.journey_steps:
            # Parse format: src --[LABEL]--> dst
            if "--[" in hop and "]-->" in hop:
                left, rest = hop.split("--[", 1)
                lbl, right = rest.split("]-->", 1)
                src = _safe_id(left.strip())
                dst = _safe_id(right.strip().split(".")[0])
                lines.append(f"    {src}->>{dst}: {lbl.strip()}")
        out[uc.use_case_id] = "\n".join(lines)
    return out


def _render_usecase_png(analysis: RepositoryAnalysis, use_cases: list[BusinessUseCase], out_path: Path) -> str:
    """Render an offline UML Use Case Diagram PNG (actors + system boundary + ovals)."""
    shown_ucs = [u for u in use_cases if u.trigger_type != "CLI_Entry"][:12]
    actors = sorted({a[:26] for u in shown_ucs for a in u.actors}) or ["External Caller"]
    width = 1120
    height = max(460, 130 + max(len(shown_ucs), len(actors)) * 56)

    img = Image.new("RGB", (width, height), color=(248, 250, 252))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()

    draw.rectangle([0, 0, width, 54], fill=(15, 23, 42))
    draw.text((24, 18), f"UML Use Case Diagram: {analysis.repo_name}", fill=(255, 255, 255), font=font)

    # System boundary
    bx1, by1, bx2, by2 = 340, 82, 1070, height - 30
    draw.rounded_rectangle([bx1, by1, bx2, by2], radius=10, fill=(255, 255, 255), outline=(37, 99, 235), width=2)
    draw.text((bx1 + 16, by1 + 10), f"System: {analysis.repo_name}", fill=(37, 99, 235), font=font)

    # Actor positions (stick figures on left)
    actor_pos: dict[str, tuple[int, int]] = {}
    step_a = max(62, (height - 140) // max(len(actors), 1))
    for i, act in enumerate(actors):
        ax, ay = 135, 130 + i * step_a
        actor_pos[act] = (ax + 40, ay)
        draw.ellipse([ax - 10, ay - 22, ax + 10, ay - 2], outline=(30, 41, 59), width=2)
        draw.line([(ax, ay - 2), (ax, ay + 20)], fill=(30, 41, 59), width=2)
        draw.line([(ax - 14, ay + 6), (ax + 14, ay + 6)], fill=(30, 41, 59), width=2)
        draw.line([(ax, ay + 20), (ax - 10, ay + 34)], fill=(30, 41, 59), width=2)
        draw.line([(ax, ay + 20), (ax + 10, ay + 34)], fill=(30, 41, 59), width=2)
        draw.text((22, ay + 38), act[:28], fill=(15, 23, 42), font=font)

    # Use Case ovals
    uc_count = max(len(shown_ucs), 1)
    step_u = max(46, (by2 - by1 - 60) // uc_count)
    for idx, uc in enumerate(shown_ucs):
        cy = by1 + 52 + idx * step_u
        ox1, oy1, ox2, oy2 = bx1 + 48, cy - 18, bx2 - 48, cy + 18
        draw.ellipse([ox1, oy1, ox2, oy2], fill=(239, 246, 255), outline=(37, 99, 235), width=2)
        lbl = f"{uc.use_case_id}: {uc.name}"[:58]
        draw.text((ox1 + 22, cy - 6), lbl, fill=(15, 23, 42), font=font)
        for act in uc.actors:
            ap = actor_pos.get(act[:26])
            if ap:
                draw.line([ap, (ox1, cy)], fill=(100, 116, 139), width=1)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    return str(out_path)


def _render_er_png(analysis: RepositoryAnalysis, out_path: Path) -> str:
    """Render an offline UML ER / Database Table Diagram PNG."""
    entities = {}
    for pf in analysis.files:
        for db in pf.database_entities:
            entities[db.name] = db
    items = sorted(entities.values(), key=lambda d: d.name)[:12]

    cols = max(1, min(3, len(items) or 1))
    rows = max(1, ((len(items) or 1) + cols - 1) // cols)
    width = 1120
    height = max(360, 130 + rows * 155)

    img = Image.new("RGB", (width, height), color=(248, 250, 252))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()
    draw.rectangle([0, 0, width, 54], fill=(15, 23, 42))
    draw.text((24, 18), f"UML ER / Database Table Diagram: {analysis.repo_name}", fill=(255, 255, 255), font=font)

    if not items:
        draw.rounded_rectangle([380, 150, 740, 230], radius=8, fill=(255, 255, 255), outline=(148, 163, 184), width=2)
        draw.text((430, 184), "No database tables/entities detected", fill=(71, 85, 105), font=font)
    else:
        bw, bh, gx, gy = 310, 115, 42, 32
        sx, sy = 45, 92
        centers: dict[str, tuple[int, int]] = {}
        for idx, db in enumerate(items):
            r, c = idx // cols, idx % cols
            x1, y1 = sx + c * (bw + gx), sy + r * (bh + gy)
            x2, y2 = x1 + bw, y1 + bh
            centers[db.name.lower()] = ((x1 + x2) // 2, (y1 + y2) // 2)
            draw.rounded_rectangle([x1, y1, x2, y2], radius=6, fill=(255, 255, 255), outline=(15, 118, 110), width=2)
            draw.rectangle([x1, y1, x2, y1 + 28], fill=(15, 118, 110))
            draw.text((x1 + 10, y1 + 8), f"TABLE: {db.table_name}"[:36], fill=(255, 255, 255), font=font)
            draw.text((x1 + 10, y1 + 40), f"Entity: {db.name}"[:38], fill=(30, 41, 59), font=font)
            draw.text((x1 + 10, y1 + 60), f"Kind: {db.kind} | FW: {db.framework or 'SQL'}"[:38], fill=(71, 85, 105), font=font)
            draw.text((x1 + 10, y1 + 80), f"Source: {Path(db.file_path).name}"[:38], fill=(100, 116, 139), font=font)

        if "orders" in centers:
            for k, pt in centers.items():
                if "fraud" in k:
                    draw.line([centers["orders"], pt], fill=(15, 118, 110), width=2)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    return str(out_path)


def _render_state_png(transitions: list[StateTransition], out_path: Path) -> str:
    """Render an offline UML Entity Lifecycle State Diagram PNG."""
    width, height = 1040, max(280, 120 + max(len(transitions), 1) * 70)
    img = Image.new("RGB", (width, height), color=(248, 250, 252))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()
    draw.rectangle([0, 0, width, 54], fill=(15, 23, 42))
    draw.text((24, 18), "UML Entity Lifecycle State Diagram", fill=(255, 255, 255), font=font)

    if not transitions:
        draw.rounded_rectangle([140, 120, 320, 175], radius=24, fill=(224, 242, 254), outline=(3, 105, 161), width=2)
        draw.text((195, 142), "Active", fill=(12, 74, 110), font=font)
    else:
        for idx, tr in enumerate(transitions[:8]):
            y = 115 + idx * 68
            draw.rounded_rectangle([90, y - 20, 310, y + 20], radius=18, fill=(254, 243, 199), outline=(180, 83, 9), width=2)
            draw.text((118, y - 6), f"{tr.from_state}"[:24], fill=(120, 53, 15), font=font)
            draw.line([(310, y), (640, y)], fill=(51, 65, 85), width=2)
            draw.polygon([(640, y), (628, y - 6), (628, y + 6)], fill=(51, 65, 85))
            draw.text((390, y - 18), f"{tr.entity_name} ({Path(tr.source_file).name})", fill=(30, 41, 59), font=font)
            draw.rounded_rectangle([640, y - 20, 900, y + 20], radius=18, fill=(220, 252, 231), outline=(22, 163, 74), width=2)
            draw.text((668, y - 6), f"{tr.to_state}"[:24], fill=(20, 83, 45), font=font)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    return str(out_path)


def _render_class_png(mod_name: str, analysis: RepositoryAnalysis, out_path: Path) -> str | None:
    """Render an offline UML Class Diagram PNG for a module."""
    classes = [c for f in analysis.files if f.module_name == mod_name for c in f.classes][:9]
    if not classes:
        return None
    cols = max(1, min(3, len(classes)))
    rows = max(1, (len(classes) + cols - 1) // cols)
    width = 1120
    height = max(320, 120 + rows * 175)

    img = Image.new("RGB", (width, height), color=(248, 250, 252))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()
    draw.rectangle([0, 0, width, 50], fill=(30, 41, 59))
    draw.text((24, 16), f"UML Class Diagram: {mod_name}", fill=(255, 255, 255), font=font)

    bw, bh, gx, gy = 315, 145, 38, 26
    sx, sy = 45, 80
    for idx, cls in enumerate(classes):
        r, c = idx // cols, idx % cols
        x1, y1 = sx + c * (bw + gx), sy + r * (bh + gy)
        x2, y2 = x1 + bw, y1 + bh
        draw.rectangle([x1, y1, x2, y2], fill=(255, 255, 255), outline=(51, 65, 85), width=2)
        draw.rectangle([x1, y1, x2, y1 + 30], fill=(219, 234, 254), outline=(51, 65, 85), width=1)
        draw.text((x1 + 10, y1 + 8), cls.name[:34], fill=(15, 23, 42), font=font)
        st_lbl = f"<<{', '.join(cls.stereotypes[:2])}>>" if cls.stereotypes else f"<<{cls.kind}>>"
        draw.text((x1 + 10, y1 + 36), st_lbl[:38], fill=(71, 85, 105), font=font)
        draw.line([(x1, y1 + 54), (x2, y1 + 54)], fill=(148, 163, 184), width=1)
        for m_i, m in enumerate(cls.methods[:4]):
            draw.text((x1 + 10, y1 + 60 + m_i * 18), f"+ {m.name}()"[:38], fill=(15, 23, 42), font=font)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    return str(out_path)


def _render_sequence_png(uc: BusinessUseCase, out_path: Path) -> str:
    """Render an offline UML Sequence Diagram PNG for a Business Use Case."""
    participants = [uc.actors[0][:20] if uc.actors else "Caller", uc.module_name[:22]]
    for ent in uc.data_entities[:2]:
        participants.append(f"DB:{ent[:16]}")
    for ev in uc.published_events[:1]:
        participants.append(f"EVT:{ev[:16]}")

    steps = [(0, 1, uc.trigger_signature[:42])]
    for s in uc.main_flow[:3]:
        steps.append((1, 1, s[:46]))
    for idx_e, ent in enumerate(uc.data_entities[:2]):
        steps.append((1, 2 + idx_e, f"Query / Save {ent[:20]}"))
    if uc.published_events:
        steps.append((1, len(participants) - 1, f"Publish {uc.published_events[0][:20]}"))
    steps.append((1, 0, "Response / Ack"))

    width = max(920, 140 + len(participants) * 210)
    height = max(320, 140 + len(steps) * 44)
    img = Image.new("RGB", (width, height), color=(248, 250, 252))
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()
    draw.rectangle([0, 0, width, 48], fill=(15, 23, 42))
    draw.text((20, 16), f"UML Sequence Diagram: {uc.use_case_id} - {uc.name[:56]}", fill=(255, 255, 255), font=font)

    xs = [120 + i * ((width - 240) // max(len(participants) - 1, 1)) for i in range(len(participants))]
    for i, pname in enumerate(participants):
        px = xs[i]
        draw.rounded_rectangle([px - 75, 68, px + 75, 102], radius=6, fill=(239, 246, 255), outline=(37, 99, 235), width=2)
        draw.text((px - 66, 80), pname[:22], fill=(15, 23, 42), font=font)
        draw.line([(px, 102), (px, height - 24)], fill=(148, 163, 184), width=1)

    for s_idx, (src, dst, label) in enumerate(steps):
        y = 132 + s_idx * 44
        sx, dx = xs[src], xs[dst]
        if sx == dx:
            draw.line([(sx, y), (sx + 36, y), (sx + 36, y + 18), (sx, y + 18)], fill=(30, 41, 59), width=2)
            draw.text((sx + 42, y + 2), label, fill=(30, 41, 59), font=font)
        else:
            draw.line([(sx, y), (dx, y)], fill=(37, 99, 235), width=2)
            tip = dx - 8 if dx > sx else dx + 8
            draw.polygon([(dx, y), (tip, y - 5), (tip, y + 5)], fill=(37, 99, 235))
            tx = min(sx, dx) + 12
            draw.text((tx, y - 16), label, fill=(15, 23, 42), font=font)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="PNG")
    return str(out_path)


def generate_uml_diagrams(
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    graph: nx.DiGraph,
    assets_dir: str | Path,
    state_transitions: list[StateTransition] | None = None,
) -> UmlDiagramSet:
    """Generate all PlantUML, Mermaid, and offline PNG UML diagrams."""
    assets = Path(assets_dir)
    comp_puml, comp_mmd = _generate_component_diagrams(analysis, graph)
    dep_puml, dep_mmd = _generate_deployment_diagrams(analysis)
    uc_puml, uc_mmd = _generate_usecase_diagrams(analysis, use_cases)
    er_puml, er_mmd = _generate_er_diagrams(analysis)
    st_puml, st_mmd = _generate_state_diagrams(state_transitions or [])
    cls_puml, cls_mmd = _generate_class_diagrams(analysis)
    seq_puml, seq_mmd = _generate_sequence_diagrams(use_cases)
    journey_mmd = _generate_journey_sequence_mermaid(use_cases)

    from doc_engine.diagram_renderer import (
        render_component_png_hd,
        render_er_diagram_graphviz,
        render_metrics_charts,
        render_state_diagram_graphviz,
    )
    from doc_engine.models import GraphMetrics

    comp_png = render_component_png_hd(analysis, assets / "component_architecture.png", graph=graph)
    er_png_path = assets / "er_table_diagram.png"
    if not render_er_diagram_graphviz(analysis, er_png_path):
        _render_er_png(analysis, er_png_path)
    st_png_path = assets / "state_lifecycle_diagram.png"
    if not render_state_diagram_graphviz(state_transitions or [], analysis.repo_name, st_png_path):
        _render_state_png(state_transitions or [], st_png_path)

    rendered: dict[str, str] = {
        "component_architecture": comp_png,
        "deployment_topology": _render_deployment_png(analysis, assets / "deployment_topology.png"),
        "use_case_diagram": _render_usecase_png(analysis, use_cases, assets / "use_case_diagram.png"),
        "er_table_diagram": str(er_png_path),
        "state_lifecycle_diagram": str(st_png_path),
    }
    # Add executive Matplotlib / high-DPI Pillow charts
    blast_dict: dict[str, int] = {}
    cc_dict: dict[str, float] = {}
    for mod in analysis.modules:
        mid = f"module:{mod.name}"
        blast_dict[mod.name] = len(nx.descendants(graph, mid)) if graph.has_node(mid) else 0
        mfiles = [f for f in analysis.files if f.module_name == mod.name]
        ccs = [f.max_cyclomatic_complexity for f in mfiles]
        cc_dict[mod.name] = round(sum(ccs) / len(ccs), 2) if ccs else 1.0
    chart_metrics = GraphMetrics(
        node_count=graph.number_of_nodes(),
        edge_count=graph.number_of_edges(),
        blast_radius=blast_dict,
        module_complexity=cc_dict,
    )
    rendered.update(render_metrics_charts(analysis, chart_metrics, assets))

    for mod in analysis.modules:
        cpath = _render_class_png(mod.name, analysis, assets / f"class_{_safe_id(mod.name)}.png")
        if cpath:
            rendered[f"class:{mod.name}"] = cpath
    for uc in use_cases[:15]:
        spath = _render_sequence_png(uc, assets / f"sequence_{_safe_id(uc.use_case_id)}.png")
        rendered[f"sequence:{uc.use_case_id}"] = spath

    return UmlDiagramSet(
        component_puml=comp_puml,
        component_mermaid=comp_mmd,
        deployment_puml=dep_puml,
        deployment_mermaid=dep_mmd,
        usecase_puml=uc_puml,
        usecase_mermaid=uc_mmd,
        er_puml=er_puml,
        er_mermaid=er_mmd,
        state_puml=st_puml,
        state_mermaid=st_mmd,
        class_puml_by_module=cls_puml,
        class_mermaid_by_module=cls_mmd,
        sequence_puml_by_usecase=seq_puml,
        sequence_mermaid_by_usecase=seq_mmd,
        journey_sequence_mermaid=journey_mmd,
        rendered_images=rendered,
    )
