"""Executive-Grade Markdown (.md) and Word (.docx) HLD & LLD Document Exporter."""

from __future__ import annotations

import base64
import json
from pathlib import Path
import re

_XML_INVALID_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def _xml_safe(text: object) -> str:
    """Strip XML 1.0 disallowed control characters so python-docx/lxml never fail."""
    return _XML_INVALID_RE.sub("", str(text))

from docx import Document
from docx.shared import Inches, Pt, RGBColor
import jinja2
import networkx as nx

from doc_engine.models import (
    BusinessUseCase,
    ConfidenceBreakdown,
    GraphMetrics,
    RepositoryAnalysis,
    UmlDiagramSet,
)
from doc_engine.narrative_synthesizer import DocumentationNarratives

HLD_MD_TEMPLATE = """# High-Level Design (HLD): {{ analysis.repo_name }}

## 1. Executive System Overview, Business Purpose & Layer Architecture
{{ narratives.hld.project_business_purpose }}

{{ narratives.hld.executive_overview }}

- **Architectural Style:** {{ narratives.hld.architectural_style }}
- **UI / Presentation Layer (Frontend):** {{ narratives.hld.ui_layer_summary }}
- **Middle Tier & API Layer:** {{ narratives.hld.middle_tier_summary }}
- **Business & Service Layer:** {{ narratives.hld.business_layer_summary }}
- **Data & Persistence Layer:** {{ narratives.hld.data_layer_summary }}
- **Security & Validation Posture:** {{ narratives.hld.security_and_validation_posture }}
- **Container & Supply-Chain Posture:** {{ narratives.hld.container_and_supply_chain_narrative }}

---

## 2. Repository Snapshot & Integrity Summary
| Attribute | Value |
| :--- | :--- |
| **Repository** | `{{ analysis.repo_name }}` |
| **Git HEAD Commit** | `{{ 'Non-Git Snapshot' if analysis.git_head_sha == 'UNTRACKED_OR_NO_GIT' else analysis.git_head_sha }}` |
{% if commit_delta -%}
| **Commit Timestamp (ISO)** | `{{ 'Non-Git Snapshot' if commit_delta.current_commit_time_iso == '1970-01-01T00:00:00Z' else commit_delta.current_commit_time_iso }}` |
| **Graph Update Mode** | `{{ commit_delta.mode }}` (Changed files: {{ commit_delta.added_or_modified_files | length }}, Deleted: {{ commit_delta.deleted_files | length }}, Reused cached: {{ commit_delta.unchanged_files | length }}) |
| **Affected Modules** | {{ commit_delta.affected_modules | join(', ') or 'None' }} |
{% endif -%}
{% if include_hashes -%}
| **Master SHA-256 Fingerprint** | `{{ analysis.master_sha256 }}` |
{% endif -%}
| **Overall Confidence Score** | **{{ repo_confidence.overall_score }}%** |
| **Knowledge Graph Size** | {{ metrics.node_count }} nodes / {{ metrics.edge_count }} edges |

{% if commit_delta and commit_delta.commit_sequence %}
### Commit Sequence Lineage (Checked-Out Repository)
| Seq | Commit SHA | Commit Timestamp | Author | Subject | Changed Files |
| :---: | :--- | :--- | :--- | :--- | :--- |
{% for c in commit_delta.commit_sequence -%}
| #{{ c.seq }} | `{{ c.commit_sha[:12] }}` | `{{ c.commit_time_iso }}` | {{ c.author }} | {{ c.subject }} | {{ c.changed_files[:5] | join(', ') }}{% if c.changed_files | length > 5 %} _(+{{ c.changed_files | length - 5 }} more)_{% endif %}{% if not c.changed_files %}-{% endif %} |
{% endfor %}
{% endif %}

{% if include_hashes %}
### Module SHA-256 Merkle Registry
| Module | Languages | Frameworks | Files | Merkle SHA-256 |
| :--- | :--- | :--- | :---: | :--- |
{% for m in analysis.modules -%}
| `{{ m.name }}` | {{ m.languages | join(', ') }} | {{ m.frameworks | join(', ') or 'Standard' }} | {{ m.file_count }} | `{{ m.merkle_sha256 }}` |
{% endfor %}
{% else %}
### Module Inventory
| Module | Languages | Frameworks | Files |
| :--- | :--- | :--- | :---: |
{% for m in analysis.modules -%}
| `{{ m.name }}` | {{ m.languages | join(', ') }} | {{ m.frameworks | join(', ') or 'Standard' }} | {{ m.file_count }} |
{% endfor %}
{% endif %}

---

## 3. Deterministic Confidence Score Breakdown
| Level / Target | Overall | Code→KG Line Coverage (50%) | KG→Doc Translation (50%) | Lines Captured | Hierarchy Translated |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Repository (`{{ repo_confidence.target_name }}`)** | **{{ repo_confidence.overall_score }}%** | {{ repo_confidence.traceability_score }}% | {{ repo_confidence.naming_clarity_score }}% | {{ repo_confidence.evidence_counts.get('captured_lines', 0) }} / {{ repo_confidence.evidence_counts.get('total_lines', 0) }} | {{ repo_confidence.evidence_counts.get('translated_hierarchy_nodes', 0) }} / {{ repo_confidence.evidence_counts.get('captured_hierarchy_nodes', 0) }} |
{% for mc in mod_confidences -%}
| Module: `{{ mc.target_name }}` | {{ mc.overall_score }}% | {{ mc.traceability_score }}% | {{ mc.naming_clarity_score }}% | {{ mc.evidence_counts.get('captured_lines', 0) }} / {{ mc.evidence_counts.get('total_lines', 0) }} | {{ mc.evidence_counts.get('translated_hierarchy_nodes', 0) }} / {{ mc.evidence_counts.get('captured_hierarchy_nodes', 0) }} |
{% endfor %}

### Verification Warnings & Supply-Chain Findings
{% if repo_confidence.warnings %}
{% for w in repo_confidence.warnings -%}
- **WARNING:** {{ w }}
{% endfor %}
{% else %}
- No verification warnings or supply-chain pinning risks detected.
{% endif %}

---

## 4. Knowledge Graph Hierarchy & 6-Layer Reverse Analysis
### Business, Data & Configuration Hierarchy (Captured from Knowledge Graph)
| Hierarchy Domain | Mapped Entities (Count) | Sample Mapped Nodes |
| :--- | :---: | :--- |
{% for domain, items in narratives.hld.graph_hierarchies.items() -%}
| **{{ domain }}** | {{ items | length }} | {{ items[:6] | join(', ') or 'None' }} |
{% endfor %}

### Architectural Layer Reverse-Analysis Matrix
| Architectural Layer | Mapped Components (Count) | Mapped Nodes |
| :--- | :---: | :--- |
{% for layer, items in narratives.hld.architectural_layers.items() -%}
| `{{ layer }}` | {{ items | length }} | {{ items[:6] | join(', ') or 'None' }} |
{% endfor %}

{% if glossary and (glossary.capabilities or glossary.terms or glossary.actors) %}
### Domain Glossary & Business Ownership (`domain_glossary.yaml`)
{% if glossary.capabilities %}
| Service / Module | Business Capability |
| :--- | :--- |
{% for mod_k, cap in glossary.capabilities.items() -%}
| `{{ mod_k }}` | {{ cap }} |
{% endfor %}
{% endif %}
{% if glossary.terms %}
| Technical Term | Business Name | Owner | SLA |
| :--- | :--- | :--- | :--- |
{% for tk, tv in glossary.terms.items() -%}
| `{{ tk }}` | {{ tv.business_name }} | {{ tv.owner }} | {{ tv.sla }} |
{% endfor %}
{% endif %}
{% endif %}

{% if rules_by_mod %}
### Lifted Business Rules & Decision Tables (Grouped by Module)
{% for mod_name, mod_rules in rules_by_mod.items() %}
#### Module: `{{ mod_name }}` ({{ mod_rules | length }} rule(s))
| Rule ID | Type | Business Rule (Plain English) | Source |
| :--- | :--- | :--- | :--- |
{% for br in mod_rules -%}
| `{{ br.rule_id }}` | {{ br.rule_type }} | {{ br.plain_english }} | `{{ br.source_file }}:{{ br.line }}` |
{% endfor %}
{% endfor %}
{% endif %}

### UML Use Case Diagram
```mermaid
{{ diagrams.usecase_mermaid }}
```

### UML ER / Database Table Diagram
```mermaid
{{ diagrams.er_mermaid }}
```

### Entity Lifecycle State Diagram
```mermaid
{{ diagrams.state_mermaid }}
```
{% if state_transitions %}
| Entity | From State | To State | Trigger |
| :--- | :--- | :--- | :--- |
{% for tr in state_transitions -%}
| `{{ tr.entity_name }}` | `{{ tr.from_state }}` | `{{ tr.to_state }}` | `{{ tr.trigger }}` |
{% endfor %}
{% endif %}

{% if diagrams.journey_sequence_mermaid %}
### Cross-Service Journey Sequence Diagrams
{% for uc_id, j_mmd in diagrams.journey_sequence_mermaid.items() %}
#### Journey: `{{ uc_id }}`
```mermaid
{{ j_mmd }}
```
{% endfor %}
{% endif %}

---

## 5. System Component Architecture
```mermaid
{{ diagrams.component_mermaid }}
```

---

## 6. Container & Deployment Topology
```mermaid
{{ diagrams.deployment_mermaid }}
```

### Dockerfile & Base Image Inventory
{% if include_hashes %}
| Dockerfile | Stage | Base Image | SHA-256 Digest | Pinned | Exposed Ports |
| :--- | :--- | :--- | :--- | :---: | :--- |
{% for df in analysis.dockerfiles -%}
{% for st in df.stages -%}
| `{{ df.file_path }}` | `{{ st.stage_name }}` | `{{ st.base_image }}` | `{{ st.sha256_digest or 'MISSING' }}` | {{ 'YES' if st.is_pinned else 'NO' }} | {{ st.exposed_ports | join(', ') or '-' }} |
{% endfor -%}
{% endfor %}
{% else %}
| Dockerfile | Stage | Base Image | Pinned | Exposed Ports |
| :--- | :--- | :--- | :---: | :--- |
{% for df in analysis.dockerfiles -%}
{% for st in df.stages -%}
| `{{ df.file_path }}` | `{{ st.stage_name }}` | `{{ st.base_image }}` | {{ 'YES' if st.is_pinned else 'NO' }} | {{ st.exposed_ports | join(', ') or '-' }} |
{% endfor -%}
{% endfor %}
{% endif %}

### Docker Compose Service Topology
{% for dc in analysis.compose_files %}
**Compose File:** `{{ dc.file_path }}`{% if include_hashes %} (SHA-256: `{{ dc.sha256_hash[:16] }}...`){% endif %}
| Service | Image / Build | Ports | Networks | Depends On | Pinned |
| :--- | :--- | :--- | :--- | :--- | :---: |
{% for svc in dc.services -%}
| `{{ svc.name }}` | `{{ svc.image or ('build:' + svc.build_context) }}` | {{ svc.ports | join(', ') or '-' }} | {{ svc.networks | join(', ') or '-' }} | {{ svc.depends_on | join(', ') or '-' }} | {{ 'YES' if svc.is_image_pinned else 'NO' }} |
{% endfor %}
{% endfor %}

---

## 7. End-to-End Business & Data Flow Walkthroughs
{% for flow in narratives.hld.end_to_end_flows -%}
- {{ flow }}
{% endfor %}

### Business Use-Case Catalog
| ID | Use Case | Module | Trigger | Actors | Confidence |
| :--- | :--- | :--- | :--- | :--- | :---: |
{% for uc in use_cases -%}
| `{{ uc.use_case_id }}` | {{ uc.name }} | `{{ uc.module_name }}` | `{{ uc.trigger_signature }}` | {{ uc.actors | join(', ') }} | {{ uc_score_map[uc.use_case_id] }}% |
{% endfor %}

---

## 8. Appendix — Managed Service Onboarding Metrics
### Top PageRank Centrality Nodes
| Node ID | PageRank Score |
| :--- | :---: |
{% for nid, score in metrics.pagerank_top -%}
| `{{ nid }}` | {{ score }} |
{% endfor %}

### Module Blast Radius & Average Complexity
| Module | Blast Radius (Nodes) | Avg Max Cyclomatic Complexity |
| :--- | :---: | :---: |
{% for m in analysis.modules -%}
| `{{ m.name }}` | {{ metrics.blast_radius.get(m.name, 0) }} | {{ metrics.module_complexity.get(m.name, 1.0) }} |
{% endfor %}
"""

LLD_MD_TEMPLATE = """# Low-Level Design (LLD): {{ analysis.repo_name }}

- **Git HEAD Commit:** `{{ 'Non-Git Snapshot' if analysis.git_head_sha == 'UNTRACKED_OR_NO_GIT' else analysis.git_head_sha }}`
{% if include_hashes %}- **Repository Master SHA-256:** `{{ analysis.master_sha256 }}`{% endif %}

---

{% for m in analysis.modules %}
## Module: `{{ m.name }}`
{% set mn = narratives.modules.get(m.name) %}
{% if include_hashes %}- **Merkle SHA-256:** `{{ m.merkle_sha256 }}`{% endif %}
- **Languages:** {{ m.languages | join(', ') }}
- **Frameworks:** {{ m.frameworks | join(', ') or 'Standard' }}
- **Confidence Score:** **{{ mod_score_map[m.name].overall_score }}%**

{% if mn %}
### Module Architectural Narrative & Runtime
{{ mn.executive_summary }}

- **Dependencies:** {{ mn.dependencies_summary }}
{% if mn.container_walkthrough %}
- **Container Runtime & Build Stages:**
{% for cnote in mn.container_walkthrough %}
  - {{ cnote }}
{% endfor %}
{% endif %}
{% if mn.api_and_event_contract %}
- **Exposed APIs & Messaging Contracts:**
{% for ep in mn.api_and_event_contract %}
  - `{{ ep }}`
{% endfor %}
{% endif %}
{% endif %}

{% if diagrams.class_mermaid_by_module.get(m.name) %}
### Class Diagram
```mermaid
{{ diagrams.class_mermaid_by_module[m.name] }}
```
{% endif %}

{% if include_hashes %}
### File Inventory & SHA-256 Checksums
| File | Language | LOC | Max CC | SHA-256 |
| :--- | :--- | :---: | :---: | :--- |
{% for pf in files_by_mod.get(m.name, []) -%}
| `{{ pf.relative_path }}` | {{ pf.language }} | {{ pf.line_count }} | {{ pf.max_cyclomatic_complexity }} | `{{ pf.sha256_hash[:20] }}...` |
{% endfor %}
{% else %}
### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
{% for pf in files_by_mod.get(m.name, []) -%}
| `{{ pf.relative_path }}` | {{ pf.language }} | {{ pf.line_count }} | {{ pf.max_cyclomatic_complexity }} |
{% endfor %}
{% endif %}

{% set mod_ucs = ucs_by_mod.get(m.name, []) %}
{% if mod_ucs %}
### Detailed Business Use Cases
{% for uc in mod_ucs %}
#### {{ uc.use_case_id }}: {{ uc.name }}
- **Trigger:** `{{ uc.trigger_signature }}` (`{{ uc.file_path }}`)
- **Actors:** {{ uc.actors | join(', ') }}
- **Pre-Conditions:** {{ uc.pre_conditions | join('; ') }}
- **Main Flow:**
{% for step in uc.main_flow -%}
  1. {{ step }}
{% endfor %}
- **Alternate / Exception Flows:** {{ uc.alternate_flows | join('; ') }}
- **Post-Conditions:** {{ uc.post_conditions | join('; ') }}
- **Data Entities:** {{ uc.data_entities | join(', ') or 'None' }}
{% if uc.call_trace %}
- **End-to-End Call Trace (Entry → Leaf Statements):**
{% for step in uc.call_trace %}
  - {% for _ in range(step.depth) %}  {% endfor %}`{{ step.qualified_name }}` ({{ step.business_role }}, `{{ step.file_path }}:{{ step.start_line }}–{{ step.end_line }}`){% if step.is_leaf %} **[LEAF]**{% endif %}
{% if step.statements %}
{% for st in step.statements[:12] %}
    - {% for _ in range(step.depth) %}  {% endfor %}L{{ st.line }} [`{{ st.kind }}`] {{ st.summary }}
{% endfor %}
{% endif %}
{% endfor %}
{% endif %}
{% if uc.leaf_statements %}
- **Terminal / Side-Effect Statements Executed:**
{% for ls in uc.leaf_statements[:20] %}
  - {{ ls }}
{% endfor %}
{% endif %}

{% if diagrams.sequence_mermaid_by_usecase.get(uc.use_case_id) %}
```mermaid
{{ diagrams.sequence_mermaid_by_usecase[uc.use_case_id] }}
```
{% endif %}
{% endfor %}
{% endif %}

{% set mod_files_list = files_by_mod.get(m.name, []) %}
{% set mod_sql_refs = [] %}
{% set mod_configs = [] %}
{% set mod_inheritance = [] %}
{% for pf in mod_files_list %}
{% for sr in pf.sql_references %}{% set _ = mod_sql_refs.append(sr) %}{% endfor %}
{% for ce in pf.config_entries %}{% set _ = mod_configs.append((pf.relative_path, ce)) %}{% endfor %}
{% for cls in pf.classes %}{% if cls.bases %}{% set _ = mod_inheritance.append((pf.relative_path, cls)) %}{% endif %}{% endfor %}
{% endfor %}
{% if mod_inheritance %}
### Class Inheritance & Interface Implementation (`extends` / `implements`)
| File | Class / Type | Kind | Inherits / Implements |
| :--- | :--- | :--- | :--- |
{% for fpath, cls in mod_inheritance[:40] -%}
| `{{ fpath }}` | `{{ cls.name }}` | {{ cls.kind }} | `{{ cls.bases | join(', ') }}` |
{% endfor %}
{% endif %}
{% if mod_sql_refs %}
### SQL & Data Layer Table Lineage
| Table | Operation | File | Line |
| :--- | :--- | :--- | :---: |
{% for sr in mod_sql_refs[:50] -%}
| `{{ sr.table_name }}` | `{{ sr.operation }}` | `{{ sr.file_path }}` | {{ sr.line }} |
{% endfor %}
{% endif %}
{% if mod_configs %}
### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
{% for fpath, ce in mod_configs[:50] -%}
| `{{ fpath }}` | `{{ ce.key }}` | `{{ ce.value }}` | {{ ce.source_format }} |
{% endfor %}
{% endif %}

{% if mn and mn.file_explanations %}
### End-to-End Source Code & Snippet Walkthroughs
{% for fe in mn.file_explanations %}
#### File: `{{ fe.relative_path }}` ({{ fe.language }})
{{ fe.overview_prose }}

- {{ fe.imports_summary }}
{% for cs in fe.classes_summary %}
- {{ cs }}
{% endfor %}
{% for inf in fe.infra_or_db_notes %}
- {{ inf }}
{% endfor %}

{% for fn in fe.function_explanations %}
##### Function/Method: `{{ fn.qualified_name }}` (Lines {{ fn.start_line }}–{{ fn.end_line }}, CC={{ fn.cyclomatic_complexity }})
- **Business & Architectural Role:** {{ fn.business_role }}
- **Purpose:** {{ fn.purpose_text }}
- **Signature & Contract:** {{ fn.signature_summary }}
{% if fn.decorators_text %}- **Decorators / Annotations:** {{ fn.decorators_text }}{% endif %}
{% if fn.validation_text %}- **Input Validation & Guards:** {{ fn.validation_text }}{% endif %}
{% if fn.control_flow_text %}- **Control Flow & Calls:** {{ fn.control_flow_text }}{% endif %}
{% if fn.error_handling_text %}- **Error Handling:** {{ fn.error_handling_text }}{% endif %}
{% if fn.side_effects_text %}- **Side Effects & Post-Conditions:** {{ fn.side_effects_text }}{% endif %}

```{{ fe.language }}
{{ fn.snippet }}
```
{% endfor %}

{% if fe.raw_snippet %}
```{{ fe.language }}
{{ fe.raw_snippet }}
```
{% endif %}
{% endfor %}
{% endif %}

---
{% endfor %}
"""


def _add_styled_table(doc: Document, headers: list[str], rows: list[list[str]]) -> None:
    """Create a clean, executive-styled Word table."""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = _xml_safe(h)
        for run in hdr_cells[i].paragraphs[0].runs:
            run.bold = True
            run.font.size = Pt(9)
    for r_idx, row in enumerate(rows, start=1):
        row_cells = table.rows[r_idx].cells
        for c_idx, val in enumerate(row):
            row_cells[c_idx].text = _xml_safe(val)
            for run in row_cells[c_idx].paragraphs[0].runs:
                run.font.size = Pt(8.5)


def _export_hld_docx(
    out_path: Path,
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    metrics: GraphMetrics,
    repo_conf: ConfidenceBreakdown,
    mod_confs: list[ConfidenceBreakdown],
    uc_score_map: dict[str, float],
    diagrams: UmlDiagramSet,
    narratives: DocumentationNarratives | None = None,
    include_hashes: bool = False,
) -> None:
    doc = Document()
    title = doc.add_heading(f"High-Level Design (HLD): {analysis.repo_name}", level=0)
    title.runs[0].font.color.rgb = RGBColor(15, 23, 42)

    if narratives is not None:
        doc.add_heading("Executive System Overview, Business Purpose & Layer Architecture", level=1)
        doc.add_paragraph(narratives.hld.project_business_purpose)
        doc.add_paragraph(narratives.hld.executive_overview)
        doc.add_paragraph(f"Architectural Style: {narratives.hld.architectural_style}")
        doc.add_paragraph(f"UI / Presentation Layer (Frontend): {narratives.hld.ui_layer_summary}")
        doc.add_paragraph(f"Middle Tier & API Layer: {narratives.hld.middle_tier_summary}")
        doc.add_paragraph(f"Business & Service Layer: {narratives.hld.business_layer_summary}")
        doc.add_paragraph(f"Data & Persistence Layer: {narratives.hld.data_layer_summary}")
        doc.add_paragraph(f"Security & Validation Posture: {narratives.hld.security_and_validation_posture}")
        doc.add_paragraph(f"Container & Supply-Chain Posture: {narratives.hld.container_and_supply_chain_narrative}")

        doc.add_heading("Knowledge Graph Hierarchy & 6-Layer Reverse Analysis", level=1)
        _add_styled_table(
            doc,
            ["Hierarchy Domain", "Count", "Mapped Entities"],
            [[dom, str(len(items)), ", ".join(items[:6]) or "None"] for dom, items in narratives.hld.graph_hierarchies.items()],
        )
        _add_styled_table(
            doc,
            ["Architectural Layer", "Count", "Mapped Components"],
            [[lay, str(len(items)), ", ".join(items[:6]) or "None"] for lay, items in narratives.hld.architectural_layers.items()],
        )

    doc.add_heading("1. Repository Snapshot & Coverage Summary", level=1)
    snap_rows = [
        ["Repository", analysis.repo_name],
        ["Git HEAD Commit", "Non-Git Snapshot" if analysis.git_head_sha == "UNTRACKED_OR_NO_GIT" else analysis.git_head_sha],
        ["Overall Confidence Score", f"{repo_conf.overall_score}%"],
        ["Knowledge Graph Size", f"{metrics.node_count} nodes / {metrics.edge_count} edges"],
    ]
    if include_hashes:
        snap_rows.append(["Master SHA-256 Fingerprint", analysis.master_sha256])
    _add_styled_table(doc, ["Attribute", "Value"], snap_rows)

    doc.add_heading("2. Module Inventory", level=1)
    if include_hashes:
        _add_styled_table(
            doc,
            ["Module", "Languages", "Frameworks", "Files", "Merkle SHA-256"],
            [
                [m.name, ", ".join(m.languages), ", ".join(m.frameworks) or "Standard", str(m.file_count), m.merkle_sha256[:24] + "..."]
                for m in analysis.modules
            ],
        )
    else:
        _add_styled_table(
            doc,
            ["Module", "Languages", "Frameworks", "Files"],
            [
                [m.name, ", ".join(m.languages), ", ".join(m.frameworks) or "Standard", str(m.file_count)]
                for m in analysis.modules
            ],
        )

    doc.add_heading("3. Deterministic Confidence Score Breakdown", level=1)
    conf_rows = [
        [
            f"Repository ({repo_conf.target_name})",
            f"{repo_conf.overall_score}%",
            f"{repo_conf.traceability_score}%",
            f"{repo_conf.naming_clarity_score}%",
            f"{repo_conf.evidence_counts.get('captured_lines', 0)} / {repo_conf.evidence_counts.get('total_lines', 0)}",
            f"{repo_conf.evidence_counts.get('translated_hierarchy_nodes', 0)} / {repo_conf.evidence_counts.get('captured_hierarchy_nodes', 0)}",
        ]
    ]
    for mc in mod_confs:
        conf_rows.append(
            [
                f"Module: {mc.target_name}",
                f"{mc.overall_score}%",
                f"{mc.traceability_score}%",
                f"{mc.naming_clarity_score}%",
                f"{mc.evidence_counts.get('captured_lines', 0)} / {mc.evidence_counts.get('total_lines', 0)}",
                f"{mc.evidence_counts.get('translated_hierarchy_nodes', 0)} / {mc.evidence_counts.get('captured_hierarchy_nodes', 0)}",
            ]
        )
    _add_styled_table(doc, ["Target", "Overall", "Code->KG (50%)", "KG->Doc (50%)", "Lines Captured", "Hierarchy Translated"], conf_rows)

    doc.add_heading("Verification Warnings & Supply-Chain Findings", level=2)
    if repo_conf.warnings:
        for w in repo_conf.warnings:
            doc.add_paragraph(w, style="List Bullet")
    else:
        doc.add_paragraph("No verification warnings or supply-chain pinning risks detected.")

    doc.add_heading("4. UML Use Case, ER/Table & Lifecycle State Diagrams", level=1)
    for key, caption in (
        ("use_case_diagram", "UML Use Case Diagram"),
        ("er_table_diagram", "UML ER / Database Table Diagram"),
        ("state_lifecycle_diagram", "UML Entity Lifecycle State Diagram"),
    ):
        img_p = diagrams.rendered_images.get(key)
        if img_p and Path(img_p).is_file():
            doc.add_heading(caption, level=2)
            doc.add_picture(img_p, width=Inches(6.4))

    doc.add_heading("5. System Component Architecture", level=1)
    comp_img = diagrams.rendered_images.get("component_architecture")
    if comp_img and Path(comp_img).is_file():
        doc.add_picture(comp_img, width=Inches(6.4))

    doc.add_heading("5. Container & Deployment Topology", level=1)
    dep_img = diagrams.rendered_images.get("deployment_topology")
    if dep_img and Path(dep_img).is_file():
        doc.add_picture(dep_img, width=Inches(6.4))

    if analysis.dockerfiles:
        df_rows = []
        for df in analysis.dockerfiles:
            for st in df.stages:
                row = [df.file_path, st.stage_name, st.base_image]
                if include_hashes:
                    row.append(st.sha256_digest[:22] + "..." if st.sha256_digest else "MISSING")
                row.append("YES" if st.is_pinned else "NO")
                df_rows.append(row)
        headers = ["Dockerfile", "Stage", "Base Image"] + (["SHA-256 Digest"] if include_hashes else []) + ["Pinned"]
        _add_styled_table(doc, headers, df_rows)

    doc.add_heading("6. Business Use-Case Catalog & End-to-End Flows", level=1)
    if narratives is not None:
        for flow in narratives.hld.end_to_end_flows:
            doc.add_paragraph(flow, style="List Bullet")
    _add_styled_table(
        doc,
        ["ID", "Use Case", "Module", "Trigger", "Confidence"],
        [
            [uc.use_case_id, uc.name, uc.module_name, uc.trigger_signature, f"{uc_score_map.get(uc.use_case_id, 0)}%"]
            for uc in use_cases
        ],
    )

    doc.save(str(out_path))


def _export_lld_docx(
    out_path: Path,
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    mod_score_map: dict[str, ConfidenceBreakdown],
    narratives: DocumentationNarratives | None = None,
    include_hashes: bool = False,
    diagrams: UmlDiagramSet | None = None,
) -> None:
    doc = Document()
    title = doc.add_heading(f"Low-Level Design (LLD): {analysis.repo_name}", level=0)
    title.runs[0].font.color.rgb = RGBColor(15, 23, 42)
    git_lbl = "Non-Git Snapshot" if analysis.git_head_sha == "UNTRACKED_OR_NO_GIT" else analysis.git_head_sha
    doc.add_paragraph(f"Git HEAD: {git_lbl}" + (f" | Master SHA-256: {analysis.master_sha256}" if include_hashes else ""))

    for m in analysis.modules:
        doc.add_heading(f"Module: {m.name}", level=1)
        mc = mod_score_map[m.name]
        prefix = f"Merkle SHA-256: {m.merkle_sha256} | " if include_hashes else ""
        doc.add_paragraph(
            f"{prefix}Confidence: {mc.overall_score}% | "
            f"Languages: {', '.join(m.languages)} | Frameworks: {', '.join(m.frameworks) or 'Standard'}"
        )

        mn = narratives.modules.get(m.name) if narratives is not None else None
        if mn is not None:
            doc.add_paragraph(mn.executive_summary)
            doc.add_paragraph(mn.dependencies_summary)
            for cnote in mn.container_walkthrough:
                doc.add_paragraph(cnote, style="List Bullet")

        if diagrams is not None:
            cls_png = diagrams.rendered_images.get(f"class:{m.name}")
            if cls_png and Path(cls_png).is_file():
                doc.add_heading("Class Diagram", level=2)
                doc.add_picture(cls_png, width=Inches(6.2))

        mod_files = [f for f in analysis.files if f.module_name == m.name]
        if include_hashes:
            _add_styled_table(
                doc,
                ["File", "Language", "LOC", "Max CC", "SHA-256"],
                [[f.relative_path, f.language, str(f.line_count), str(f.max_cyclomatic_complexity), f.sha256_hash[:20] + "..."] for f in mod_files],
            )
        else:
            _add_styled_table(
                doc,
                ["File", "Language", "LOC", "Max CC"],
                [[f.relative_path, f.language, str(f.line_count), str(f.max_cyclomatic_complexity)] for f in mod_files],
            )

        mod_ucs = [u for u in use_cases if u.module_name == m.name]
        if mod_ucs:
            doc.add_heading("Implemented Business Use Cases", level=2)
            for uc in mod_ucs:
                doc.add_heading(f"{uc.use_case_id}: {uc.name}", level=3)
                doc.add_paragraph(f"Trigger: {uc.trigger_signature} ({uc.file_path})")
                doc.add_paragraph(f"Actors: {', '.join(uc.actors)}")
                doc.add_paragraph(f"Pre-Conditions: {'; '.join(uc.pre_conditions)}")
                doc.add_paragraph(f"Main Flow: {' -> '.join(uc.main_flow)}")
                doc.add_paragraph(f"Post-Conditions: {'; '.join(uc.post_conditions)}")
                if uc.call_trace:
                    doc.add_paragraph("End-to-End Call Trace (Entry -> Leaf Statements):", style="Intense Quote")
                    for step in uc.call_trace[:20]:
                        indent = "  " * step.depth
                        leaf_tag = " [LEAF]" if step.is_leaf else ""
                        doc.add_paragraph(
                            _xml_safe(f"{indent}{step.qualified_name} ({step.business_role}, {step.file_path}:{step.start_line}-{step.end_line}){leaf_tag}"),
                            style="List Bullet",
                        )
                if uc.leaf_statements:
                    doc.add_paragraph(
                        _xml_safe(f"Terminal / Side-Effect Statements: {'; '.join(uc.leaf_statements[:10])}")
                    )
                if diagrams is not None:
                    seq_png = diagrams.rendered_images.get(f"sequence:{uc.use_case_id}")
                    if seq_png and Path(seq_png).is_file():
                        doc.add_picture(seq_png, width=Inches(6.0))

        mod_inh = [(f.relative_path, c) for f in mod_files for c in f.classes if c.bases]
        if mod_inh:
            doc.add_heading("Class Inheritance & Interface Implementation", level=2)
            _add_styled_table(
                doc,
                ["File", "Class / Type", "Kind", "Inherits / Implements"],
                [[fp, c.name, c.kind, ", ".join(c.bases)] for fp, c in mod_inh[:40]],
            )
        mod_sql = [sr for f in mod_files for sr in f.sql_references]
        if mod_sql:
            doc.add_heading("SQL & Data Layer Table Lineage", level=2)
            _add_styled_table(
                doc,
                ["Table", "Operation", "File", "Line"],
                [[sr.table_name, sr.operation, sr.file_path, str(sr.line)] for sr in mod_sql[:50]],
            )
        mod_cfg = [(f.relative_path, ce) for f in mod_files for ce in f.config_entries]
        if mod_cfg:
            doc.add_heading("Configuration Inventory (Secrets Redacted)", level=2)
            _add_styled_table(
                doc,
                ["File", "Key", "Value", "Format"],
                [[fp, ce.key, ce.value, ce.source_format] for fp, ce in mod_cfg[:50]],
            )

        if mn is not None and mn.file_explanations:
            doc.add_heading("End-to-End Source Code & Snippet Walkthroughs", level=2)
            for fe in mn.file_explanations:
                doc.add_heading(_xml_safe(f"File: {fe.relative_path} ({fe.language})"), level=3)
                doc.add_paragraph(_xml_safe(fe.overview_prose))
                doc.add_paragraph(_xml_safe(fe.imports_summary))
                for inf in fe.infra_or_db_notes:
                    doc.add_paragraph(_xml_safe(inf), style="List Bullet")
                for fn in fe.function_explanations:
                    if "Supporting Module" in fn.business_role and len(fe.function_explanations) > 6:
                        continue
                    doc.add_heading(_xml_safe(f"Function: {fn.qualified_name} (Lines {fn.start_line}-{fn.end_line})"), level=4)
                    doc.add_paragraph(_xml_safe(f"Business Role: {fn.business_role}"))
                    doc.add_paragraph(_xml_safe(f"Purpose: {fn.purpose_text}"))
                    doc.add_paragraph(_xml_safe(f"Signature: {fn.signature_summary}"))
                    if fn.decorators_text:
                        doc.add_paragraph(_xml_safe(f"Decorators: {fn.decorators_text}"))
                    if fn.validation_text:
                        doc.add_paragraph(_xml_safe(f"Validation: {fn.validation_text}"))
                    if fn.control_flow_text:
                        doc.add_paragraph(_xml_safe(f"Control Flow: {fn.control_flow_text}"))
                    if fn.error_handling_text:
                        doc.add_paragraph(_xml_safe(f"Error Handling: {fn.error_handling_text}"))
                    if fn.side_effects_text:
                        doc.add_paragraph(_xml_safe(f"Side Effects: {fn.side_effects_text}"))
                    if fn.snippet:
                        p_code = doc.add_paragraph()
                        run_code = p_code.add_run(_xml_safe(fn.snippet))
                        run_code.font.name = "Courier New"
                        run_code.font.size = Pt(8)
                if fe.raw_snippet:
                    p_raw = doc.add_paragraph()
                    run_raw = p_raw.add_run(_xml_safe(fe.raw_snippet))
                    run_raw.font.name = "Courier New"
                    run_raw.font.size = Pt(8)

    doc.save(str(out_path))


HTML_STYLE = """
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color: #0f172a; background: #f8fafc; margin: 0; padding: 32px; line-height: 1.6; }
.container { max-width: 1120px; margin: 0 auto; background: #ffffff; padding: 40px 48px; border-radius: 10px; box-shadow: 0 2px 12px rgba(15, 23, 42, 0.08); }
h1 { color: #0f172a; border-bottom: 2px solid #2563eb; padding-bottom: 10px; }
h2 { color: #1e293b; margin-top: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 6px; }
h3, h4 { color: #334155; }
code { background: #f1f5f9; padding: 2px 6px; border-radius: 4px; font-size: 0.9em; color: #0f172a; }
pre { background: #0f172a; color: #e2e8f0; padding: 14px; border-radius: 6px; overflow-x: auto; font-size: 0.85em; }
table { width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 0.92em; }
th { background: #1e293b; color: #ffffff; text-align: left; padding: 10px 12px; }
td { border: 1px solid #cbd5e1; padding: 8px 12px; vertical-align: top; }
tr:nth-child(even) td { background: #f8fafc; }
.badge-ok { background: #dcfce7; color: #166534; padding: 2px 8px; border-radius: 12px; font-weight: 600; font-size: 0.85em; }
.badge-warn { background: #fee2e2; color: #991b1b; padding: 2px 8px; border-radius: 12px; font-weight: 600; font-size: 0.85em; }
.warning-box { background: #fef2f2; border-left: 4px solid #dc2626; padding: 10px 16px; margin: 8px 0; border-radius: 4px; }
.diagram-img { max-width: 100%; height: auto; border: 1px solid #cbd5e1; border-radius: 6px; margin: 12px 0; }
"""

HLD_HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>High-Level Design (HLD): {{ analysis.repo_name }}</title>
  <style>{{ style }}</style>
</head>
<body>
<div class="container">
  <h1>High-Level Design (HLD): {{ analysis.repo_name }}</h1>

  <h2>Executive System Overview, Business Purpose &amp; Layer Architecture</h2>
  <p><strong>{{ narratives.hld.project_business_purpose }}</strong></p>
  <p>{{ narratives.hld.executive_overview }}</p>
  <ul>
    <li><strong>Architectural Style:</strong> {{ narratives.hld.architectural_style }}</li>
    <li><strong>UI / Presentation Layer (Frontend):</strong> {{ narratives.hld.ui_layer_summary }}</li>
    <li><strong>Middle Tier &amp; API Layer:</strong> {{ narratives.hld.middle_tier_summary }}</li>
    <li><strong>Business &amp; Service Layer:</strong> {{ narratives.hld.business_layer_summary }}</li>
    <li><strong>Data &amp; Persistence Layer:</strong> {{ narratives.hld.data_layer_summary }}</li>
    <li><strong>Security &amp; Validation Posture:</strong> {{ narratives.hld.security_and_validation_posture }}</li>
    <li><strong>Container &amp; Supply-Chain Posture:</strong> {{ narratives.hld.container_and_supply_chain_narrative }}</li>
  </ul>

  <h2>2. Repository Snapshot &amp; Integrity Summary</h2>
  <table>
    <tr><th>Attribute</th><th>Value</th></tr>
    <tr><td><strong>Repository</strong></td><td><code>{{ analysis.repo_name }}</code></td></tr>
    <tr><td><strong>Git HEAD Commit</strong></td><td><code>{{ 'Non-Git Snapshot' if analysis.git_head_sha == 'UNTRACKED_OR_NO_GIT' else analysis.git_head_sha }}</code></td></tr>
    {% if commit_delta %}
    <tr><td><strong>Commit Timestamp (ISO)</strong></td><td><code>{{ 'Non-Git Snapshot' if commit_delta.current_commit_time_iso == '1970-01-01T00:00:00Z' else commit_delta.current_commit_time_iso }}</code></td></tr>
    <tr><td><strong>Graph Update Mode</strong></td><td><code>{{ commit_delta.mode }}</code> (Updated: {{ commit_delta.added_or_modified_files | length }}, Deleted: {{ commit_delta.deleted_files | length }}, Cached: {{ commit_delta.unchanged_files | length }})</td></tr>
    <tr><td><strong>Affected Modules</strong></td><td>{{ commit_delta.affected_modules | join(', ') or 'None' }}</td></tr>
    {% endif %}
    {% if include_hashes %}
    <tr><td><strong>Master SHA-256 Fingerprint</strong></td><td><code>{{ analysis.master_sha256 }}</code></td></tr>
    {% endif %}
    <tr><td><strong>Overall Confidence Score</strong></td><td><strong>{{ repo_confidence.overall_score }}%</strong></td></tr>
    <tr><td><strong>Knowledge Graph Size</strong></td><td>{{ metrics.node_count }} nodes / {{ metrics.edge_count }} edges</td></tr>
  </table>

  {% if commit_delta and commit_delta.commit_sequence %}
  <h3>Commit Sequence Lineage (Checked-Out Repository)</h3>
  <table>
    <tr><th>Seq</th><th>Commit SHA</th><th>Commit Timestamp</th><th>Author</th><th>Subject</th><th>Changed Files</th></tr>
    {% for c in commit_delta.commit_sequence %}
    <tr>
      <td>#{{ c.seq }}</td>
      <td><code>{{ c.commit_sha[:12] }}</code></td>
      <td><code>{{ c.commit_time_iso }}</code></td>
      <td>{{ c.author }}</td>
      <td>{{ c.subject }}</td>
      <td>{{ c.changed_files | join(', ') or '-' }}</td>
    </tr>
    {% endfor %}
  </table>
  {% endif %}

  {% if include_hashes %}
  <h3>Module SHA-256 Merkle Registry</h3>
  <table>
    <tr><th>Module</th><th>Languages</th><th>Frameworks</th><th>Files</th><th>Merkle SHA-256</th></tr>
    {% for m in analysis.modules %}
    <tr>
      <td><code>{{ m.name }}</code></td>
      <td>{{ m.languages | join(', ') }}</td>
      <td>{{ m.frameworks | join(', ') or 'Standard' }}</td>
      <td>{{ m.file_count }}</td>
      <td><code>{{ m.merkle_sha256 }}</code></td>
    </tr>
    {% endfor %}
  </table>
  {% else %}
  <h3>Module Inventory</h3>
  <table>
    <tr><th>Module</th><th>Languages</th><th>Frameworks</th><th>Files</th></tr>
    {% for m in analysis.modules %}
    <tr>
      <td><code>{{ m.name }}</code></td>
      <td>{{ m.languages | join(', ') }}</td>
      <td>{{ m.frameworks | join(', ') or 'Standard' }}</td>
      <td>{{ m.file_count }}</td>
    </tr>
    {% endfor %}
  </table>
  {% endif %}

  <h2>3. Deterministic Confidence Score Breakdown</h2>
  <table>
    <tr><th>Level / Target</th><th>Overall</th><th>Code&rarr;KG Line Coverage (50%)</th><th>KG&rarr;Doc Translation (50%)</th><th>Lines Captured</th><th>Hierarchy Translated</th></tr>
    <tr>
      <td><strong>Repository ({{ repo_confidence.target_name }})</strong></td>
      <td><strong>{{ repo_confidence.overall_score }}%</strong></td>
      <td>{{ repo_confidence.traceability_score }}%</td>
      <td>{{ repo_confidence.naming_clarity_score }}%</td>
      <td>{{ repo_confidence.evidence_counts.get('captured_lines', 0) }} / {{ repo_confidence.evidence_counts.get('total_lines', 0) }}</td>
      <td>{{ repo_confidence.evidence_counts.get('translated_hierarchy_nodes', 0) }} / {{ repo_confidence.evidence_counts.get('captured_hierarchy_nodes', 0) }}</td>
    </tr>
    {% for mc in mod_confidences %}
    <tr>
      <td>Module: <code>{{ mc.target_name }}</code></td>
      <td>{{ mc.overall_score }}%</td>
      <td>{{ mc.traceability_score }}%</td>
      <td>{{ mc.naming_clarity_score }}%</td>
      <td>{{ mc.evidence_counts.get('captured_lines', 0) }} / {{ mc.evidence_counts.get('total_lines', 0) }}</td>
      <td>{{ mc.evidence_counts.get('translated_hierarchy_nodes', 0) }} / {{ mc.evidence_counts.get('captured_hierarchy_nodes', 0) }}</td>
    </tr>
    {% endfor %}
  </table>

  <h3>Verification Warnings &amp; Supply-Chain Findings</h3>
  {% if repo_confidence.warnings %}
    {% for w in repo_confidence.warnings %}
    <div class="warning-box"><strong>WARNING:</strong> {{ w }}</div>
    {% endfor %}
  {% else %}
    <p>No verification warnings or supply-chain pinning risks detected.</p>
  {% endif %}

  <h2>4. Knowledge Graph Hierarchy &amp; 6-Layer Reverse Analysis</h2>
  <h3>Business, Data &amp; Configuration Hierarchy</h3>
  <table>
    <tr><th>Hierarchy Domain</th><th>Mapped Entities</th><th>Sample Mapped Nodes</th></tr>
    {% for domain, items in narratives.hld.graph_hierarchies.items() %}
    <tr>
      <td><strong>{{ domain }}</strong></td>
      <td>{{ items | length }}</td>
      <td>{{ items[:8] | join(', ') or 'None' }}</td>
    </tr>
    {% endfor %}
  </table>

  <h3>Architectural Layer Reverse-Analysis Matrix</h3>
  <table>
    <tr><th>Architectural Layer</th><th>Mapped Components</th><th>Mapped Nodes</th></tr>
    {% for layer, items in narratives.hld.architectural_layers.items() %}
    <tr>
      <td><code>{{ layer }}</code></td>
      <td>{{ items | length }}</td>
      <td>{{ items[:8] | join(', ') or 'None' }}</td>
    </tr>
    {% endfor %}
  </table>

  {% if glossary and (glossary.capabilities or glossary.terms) %}
  <h3>Domain Glossary &amp; Business Ownership</h3>
  {% if glossary.capabilities %}
  <table>
    <tr><th>Service / Module</th><th>Business Capability</th></tr>
    {% for mod_k, cap in glossary.capabilities.items() %}
    <tr><td><code>{{ mod_k }}</code></td><td>{{ cap }}</td></tr>
    {% endfor %}
  </table>
  {% endif %}
  {% if glossary.terms %}
  <table>
    <tr><th>Technical Term</th><th>Business Name</th><th>Owner</th><th>SLA</th></tr>
    {% for tk, tv in glossary.terms.items() %}
    <tr><td><code>{{ tk }}</code></td><td>{{ tv.business_name }}</td><td>{{ tv.owner }}</td><td>{{ tv.sla }}</td></tr>
    {% endfor %}
  </table>
  {% endif %}
  {% endif %}

  {% if rules_by_mod %}
  <h3>Lifted Business Rules &amp; Decision Tables (Grouped by Module)</h3>
  {% for mod_name, mod_rules in rules_by_mod.items() %}
  <h4>Module: <code>{{ mod_name }}</code> ({{ mod_rules | length }} rule(s))</h4>
  <table>
    <tr><th>Rule ID</th><th>Type</th><th>Business Rule (Plain English)</th><th>Source</th></tr>
    {% for br in mod_rules %}
    <tr>
      <td><code>{{ br.rule_id }}</code></td>
      <td>{{ br.rule_type }}</td>
      <td>{{ br.plain_english }}</td>
      <td><code>{{ br.source_file }}:{{ br.line }}</code></td>
    </tr>
    {% endfor %}
  </table>
  {% endfor %}
  {% endif %}

  <h2>UML Use Case Diagram</h2>
  {% if uc_img_b64 %}
    <img class="diagram-img" src="data:image/png;base64,{{ uc_img_b64 }}" alt="UML Use Case Diagram" />
  {% endif %}
  <pre>{{ diagrams.usecase_mermaid }}</pre>

  <h2>UML ER / Database Table Diagram</h2>
  {% if er_img_b64 %}
    <img class="diagram-img" src="data:image/png;base64,{{ er_img_b64 }}" alt="UML ER / Database Table Diagram" />
  {% endif %}
  <pre>{{ diagrams.er_mermaid }}</pre>

  <h2>Entity Lifecycle State Diagram</h2>
  {% if st_img_b64 %}
    <img class="diagram-img" src="data:image/png;base64,{{ st_img_b64 }}" alt="UML Entity Lifecycle State Diagram" />
  {% endif %}
  <pre>{{ diagrams.state_mermaid }}</pre>

  {% if diagrams.journey_sequence_mermaid %}
  <h2>Cross-Service Journey Sequence Diagrams</h2>
  {% for uc_id, j_mmd in diagrams.journey_sequence_mermaid.items() %}
  <h3>Journey: <code>{{ uc_id }}</code></h3>
  <pre>{{ j_mmd }}</pre>
  {% endfor %}
  {% endif %}

  <h2>5. System Component Architecture</h2>
  {% if comp_img_b64 %}
    <img class="diagram-img" src="data:image/png;base64,{{ comp_img_b64 }}" alt="System Component Architecture" />
  {% endif %}
  <pre>{{ diagrams.component_mermaid }}</pre>

  <h2>6. Container &amp; Deployment Topology</h2>
  {% if dep_img_b64 %}
    <img class="diagram-img" src="data:image/png;base64,{{ dep_img_b64 }}" alt="Container Deployment Topology" />
  {% endif %}
  <pre>{{ diagrams.deployment_mermaid }}</pre>

  <h3>Dockerfile &amp; Base Image Inventory</h3>
  <table>
    <tr><th>Dockerfile</th><th>Stage</th><th>Base Image</th>{% if include_hashes %}<th>SHA-256 Digest</th>{% endif %}<th>Pinned</th><th>Exposed Ports</th></tr>
    {% for df in analysis.dockerfiles %}
      {% for st in df.stages %}
      <tr>
        <td><code>{{ df.file_path }}</code></td>
        <td><code>{{ st.stage_name }}</code></td>
        <td><code>{{ st.base_image }}</code></td>
        {% if include_hashes %}<td><code>{{ st.sha256_digest or 'MISSING' }}</code></td>{% endif %}
        <td><span class="{{ 'badge-ok' if st.is_pinned else 'badge-warn' }}">{{ 'YES' if st.is_pinned else 'NO' }}</span></td>
        <td>{{ st.exposed_ports | join(', ') or '-' }}</td>
      </tr>
      {% endfor %}
    {% endfor %}
  </table>

  <h3>Docker Compose Service Topology</h3>
  {% for dc in analysis.compose_files %}
  <p><strong>Compose File:</strong> <code>{{ dc.file_path }}</code>{% if include_hashes %} (SHA-256: <code>{{ dc.sha256_hash[:16] }}...</code>){% endif %}</p>
  <table>
    <tr><th>Service</th><th>Image / Build</th><th>Ports</th><th>Networks</th><th>Depends On</th><th>Pinned</th></tr>
    {% for svc in dc.services %}
    <tr>
      <td><code>{{ svc.name }}</code></td>
      <td><code>{{ svc.image or ('build:' + svc.build_context) }}</code></td>
      <td>{{ svc.ports | join(', ') or '-' }}</td>
      <td>{{ svc.networks | join(', ') or '-' }}</td>
      <td>{{ svc.depends_on | join(', ') or '-' }}</td>
      <td><span class="{{ 'badge-ok' if svc.is_image_pinned else 'badge-warn' }}">{{ 'YES' if svc.is_image_pinned else 'NO' }}</span></td>
    </tr>
    {% endfor %}
  </table>
  {% endfor %}

  <h2>7. End-to-End Business &amp; Data Flow Walkthroughs</h2>
  <ul>
    {% for flow in narratives.hld.end_to_end_flows %}
    <li>{{ flow }}</li>
    {% endfor %}
  </ul>

  <h3>Business Use-Case Catalog</h3>
  <table>
    <tr><th>ID</th><th>Use Case</th><th>Module</th><th>Trigger</th><th>Actors</th><th>Confidence</th></tr>
    {% for uc in use_cases %}
    <tr>
      <td><code>{{ uc.use_case_id }}</code></td>
      <td>{{ uc.name }}</td>
      <td><code>{{ uc.module_name }}</code></td>
      <td><code>{{ uc.trigger_signature }}</code></td>
      <td>{{ uc.actors | join(', ') }}</td>
      <td>{{ uc_score_map[uc.use_case_id] }}%</td>
    </tr>
    {% endfor %}
  </table>

  <h2>8. Appendix &mdash; Managed Service Onboarding Metrics</h2>
  <h3>Top PageRank Centrality Nodes</h3>
  <table>
    <tr><th>Node ID</th><th>PageRank Score</th></tr>
    {% for nid, score in metrics.pagerank_top %}
    <tr><td><code>{{ nid }}</code></td><td>{{ score }}</td></tr>
    {% endfor %}
  </table>

  <h3>Module Blast Radius &amp; Average Complexity</h3>
  <table>
    <tr><th>Module</th><th>Blast Radius (Nodes)</th><th>Avg Max Cyclomatic Complexity</th></tr>
    {% for m in analysis.modules %}
    <tr>
      <td><code>{{ m.name }}</code></td>
      <td>{{ metrics.blast_radius.get(m.name, 0) }}</td>
      <td>{{ metrics.module_complexity.get(m.name, 1.0) }}</td>
    </tr>
    {% endfor %}
  </table>
</div>
</body>
</html>
"""

LLD_HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Low-Level Design (LLD): {{ analysis.repo_name }}</title>
  <style>{{ style }}</style>
</head>
<body>
<div class="container">
  <h1>Low-Level Design (LLD): {{ analysis.repo_name }}</h1>
  <p><strong>Git HEAD:</strong> <code>{{ 'Non-Git Snapshot' if analysis.git_head_sha == 'UNTRACKED_OR_NO_GIT' else analysis.git_head_sha }}</code>{% if include_hashes %} | <strong>Master SHA-256:</strong> <code>{{ analysis.master_sha256 }}</code>{% endif %}</p>

  <nav style="background:#f1f5f9; border:1px solid #cbd5e1; border-radius:6px; padding:12px 16px; margin:16px 0; position:sticky; top:0; z-index:10;">
    <strong>Modules:</strong>
    {% for m in analysis.modules %}
      <a href="#mod-{{ m.name | replace('.', '_') }}" style="margin-right:12px; color:#2563eb; text-decoration:none; font-weight:600;">{{ m.name }}</a>
    {% endfor %}
  </nav>

  {% for m in analysis.modules %}
  {% set mn = narratives.modules.get(m.name) %}
  <h2 id="mod-{{ m.name | replace('.', '_') }}">Module: <code>{{ m.name }}</code></h2>
  <p>
    {% if include_hashes %}<strong>Merkle SHA-256:</strong> <code>{{ m.merkle_sha256 }}</code> |{% endif %}
    <strong>Languages:</strong> {{ m.languages | join(', ') }} |
    <strong>Frameworks:</strong> {{ m.frameworks | join(', ') or 'Standard' }} |
    <strong>Confidence Score:</strong> <strong>{{ mod_score_map[m.name].overall_score }}%</strong>
  </p>

  {% if mn %}
  <h3>Module Architectural Narrative &amp; Runtime</h3>
  <p>{{ mn.executive_summary }}</p>
  <ul>
    <li><strong>Dependencies:</strong> {{ mn.dependencies_summary }}</li>
    {% for cnote in mn.container_walkthrough %}
    <li><strong>Container Stage:</strong> {{ cnote }}</li>
    {% endfor %}
    {% for ep in mn.api_and_event_contract %}
    <li><strong>Contract:</strong> <code>{{ ep }}</code></li>
    {% endfor %}
  </ul>
  {% endif %}

  {% if class_imgs_b64.get(m.name) or diagrams.class_mermaid_by_module.get(m.name) %}
  <h3>Class Diagram</h3>
  {% if class_imgs_b64.get(m.name) %}
    <img class="diagram-img" src="data:image/png;base64,{{ class_imgs_b64[m.name] }}" alt="Class Diagram {{ m.name }}" />
  {% endif %}
  {% if diagrams.class_mermaid_by_module.get(m.name) %}
    <pre>{{ diagrams.class_mermaid_by_module[m.name] }}</pre>
  {% endif %}
  {% endif %}

  {% if include_hashes %}
  <h3>File Inventory &amp; SHA-256 Checksums</h3>
  <table>
    <tr><th>File</th><th>Language</th><th>LOC</th><th>Max CC</th><th>SHA-256</th></tr>
    {% for pf in files_by_mod.get(m.name, []) %}
    <tr>
      <td><code>{{ pf.relative_path }}</code></td>
      <td>{{ pf.language }}</td>
      <td>{{ pf.line_count }}</td>
      <td>{{ pf.max_cyclomatic_complexity }}</td>
      <td><code>{{ pf.sha256_hash[:20] }}...</code></td>
    </tr>
    {% endfor %}
  </table>
  {% else %}
  <h3>File Inventory</h3>
  <table>
    <tr><th>File</th><th>Language</th><th>LOC</th><th>Max CC</th></tr>
    {% for pf in files_by_mod.get(m.name, []) %}
    <tr>
      <td><code>{{ pf.relative_path }}</code></td>
      <td>{{ pf.language }}</td>
      <td>{{ pf.line_count }}</td>
      <td>{{ pf.max_cyclomatic_complexity }}</td>
    </tr>
    {% endfor %}
  </table>
  {% endif %}

  {% set mod_ucs = ucs_by_mod.get(m.name, []) %}
  {% if mod_ucs %}
  <h3>Detailed Business Use Cases</h3>
  {% for uc in mod_ucs %}
  <h4>{{ uc.use_case_id }}: {{ uc.name }}</h4>
  <ul>
    <li><strong>Trigger:</strong> <code>{{ uc.trigger_signature }}</code> (<code>{{ uc.file_path }}</code>)</li>
    <li><strong>Actors:</strong> {{ uc.actors | join(', ') }}</li>
    <li><strong>Pre-Conditions:</strong> {{ uc.pre_conditions | join('; ') }}</li>
    <li><strong>Main Flow:</strong>
      <ol>
        {% for step in uc.main_flow %}<li>{{ step }}</li>{% endfor %}
      </ol>
    </li>
    <li><strong>Alternate / Exception Flows:</strong> {{ uc.alternate_flows | join('; ') }}</li>
    <li><strong>Post-Conditions:</strong> {{ uc.post_conditions | join('; ') }}</li>
    <li><strong>Data Entities:</strong> {{ uc.data_entities | join(', ') or 'None' }}</li>
  </ul>
  {% if uc.call_trace %}
  <details style="margin:8px 0 12px 0; padding:8px 12px; border:1px solid #cbd5e1; border-radius:6px; background:#f8fafc;">
    <summary><strong>End-to-End Call Trace ({{ uc.call_trace | length }} frame(s), down to leaf statements)</strong></summary>
    <ul style="margin-top:8px;">
      {% for step in uc.call_trace %}
      <li style="margin-left:{{ step.depth * 18 }}px;">
        <code>{{ step.qualified_name }}</code> ({{ step.business_role }}, <code>{{ step.file_path }}:{{ step.start_line }}&ndash;{{ step.end_line }}</code>)
        {% if step.is_leaf %}<strong>[LEAF]</strong>{% endif %}
        {% if step.statements %}
        <ul>
          {% for st in step.statements[:12] %}
          <li>L{{ st.line }} [<code>{{ st.kind }}</code>] {{ st.summary }}</li>
          {% endfor %}
        </ul>
        {% endif %}
      </li>
      {% endfor %}
    </ul>
  </details>
  {% endif %}
  {% if seq_imgs_b64.get(uc.use_case_id) %}
  <img class="diagram-img" src="data:image/png;base64,{{ seq_imgs_b64[uc.use_case_id] }}" alt="Sequence Diagram {{ uc.use_case_id }}" />
  {% endif %}
  {% if diagrams.sequence_mermaid_by_usecase.get(uc.use_case_id) %}
  <pre>{{ diagrams.sequence_mermaid_by_usecase[uc.use_case_id] }}</pre>
  {% endif %}
  {% endfor %}
  {% endif %}

  {% set mod_files_list = files_by_mod.get(m.name, []) %}
{% set mod_sql_refs = [] %}
{% set mod_configs = [] %}
{% set mod_inheritance = [] %}
{% for pf in mod_files_list %}
{% for sr in pf.sql_references %}{% set _ = mod_sql_refs.append(sr) %}{% endfor %}
{% for ce in pf.config_entries %}{% set _ = mod_configs.append((pf.relative_path, ce)) %}{% endfor %}
{% for cls in pf.classes %}{% if cls.bases %}{% set _ = mod_inheritance.append((pf.relative_path, cls)) %}{% endif %}{% endfor %}
{% endfor %}
{% if mod_inheritance %}
### Class Inheritance & Interface Implementation (`extends` / `implements`)
| File | Class / Type | Kind | Inherits / Implements |
| :--- | :--- | :--- | :--- |
{% for fpath, cls in mod_inheritance[:40] -%}
| `{{ fpath }}` | `{{ cls.name }}` | {{ cls.kind }} | `{{ cls.bases | join(', ') }}` |
{% endfor %}
{% endif %}
{% if mod_sql_refs %}
### SQL & Data Layer Table Lineage
| Table | Operation | File | Line |
| :--- | :--- | :--- | :---: |
{% for sr in mod_sql_refs[:50] -%}
| `{{ sr.table_name }}` | `{{ sr.operation }}` | `{{ sr.file_path }}` | {{ sr.line }} |
{% endfor %}
{% endif %}
{% if mod_configs %}
### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
{% for fpath, ce in mod_configs[:50] -%}
| `{{ fpath }}` | `{{ ce.key }}` | `{{ ce.value }}` | {{ ce.source_format }} |
{% endfor %}
{% endif %}

{% if mn and mn.file_explanations %}
  <h3>End-to-End Source Code &amp; Snippet Walkthroughs</h3>
  {% for fe in mn.file_explanations %}
  <div style="border:1px solid #cbd5e1; border-radius:8px; padding:16px 20px; margin:16px 0; background:#f8fafc;">
    <h4>File: <code>{{ fe.relative_path }}</code> ({{ fe.language }})</h4>
    <p>{{ fe.overview_prose }}</p>
    <p><em>{{ fe.imports_summary }}</em></p>
    {% if fe.classes_summary or fe.infra_or_db_notes %}
    <ul>
      {% for cs in fe.classes_summary %}<li>{{ cs }}</li>{% endfor %}
      {% for inf in fe.infra_or_db_notes %}<li>{{ inf }}</li>{% endfor %}
    </ul>
    {% endif %}

    {% for fn in fe.function_explanations %}
    <div style="background:#ffffff; border:1px solid #e2e8f0; border-radius:6px; padding:12px 16px; margin:12px 0;">
      <h4 style="margin-top:0;"><code>{{ fn.qualified_name }}</code> (Lines {{ fn.start_line }}&ndash;{{ fn.end_line }}, CC={{ fn.cyclomatic_complexity }})</h4>
      <ul>
        <li><strong>Business &amp; Architectural Role:</strong> {{ fn.business_role }}</li>
        <li><strong>Purpose:</strong> {{ fn.purpose_text }}</li>
        <li><strong>Signature &amp; Contract:</strong> {{ fn.signature_summary }}</li>
        {% if fn.decorators_text %}<li><strong>Decorators / Annotations:</strong> {{ fn.decorators_text }}</li>{% endif %}
        {% if fn.validation_text %}<li><strong>Input Validation &amp; Guards:</strong> {{ fn.validation_text }}</li>{% endif %}
        {% if fn.control_flow_text %}<li><strong>Control Flow &amp; Calls:</strong> {{ fn.control_flow_text }}</li>{% endif %}
        {% if fn.error_handling_text %}<li><strong>Error Handling:</strong> {{ fn.error_handling_text }}</li>{% endif %}
        {% if fn.side_effects_text %}<li><strong>Side Effects &amp; Post-Conditions:</strong> {{ fn.side_effects_text }}</li>{% endif %}
      </ul>
      {% if fn.snippet %}
    <details style="margin-top:8px;">
      <summary style="cursor:pointer; color:#1d4ed8; font-size:0.9em;"><strong>View Source Snippet</strong> (Lines {{ fn.start_line }}&ndash;{{ fn.end_line }})</summary>
      <pre>{{ fn.snippet }}</pre>
    </details>
      {% endif %}
    </div>
    {% endfor %}

    {% if fe.raw_snippet %}
    <pre>{{ fe.raw_snippet }}</pre>
    {% endif %}
  </div>
  {% endfor %}
  {% endif %}
  {% endfor %}
</div>
</body>
</html>
"""


def _read_png_b64(path_str: str | None) -> str:
    if path_str and Path(path_str).is_file():
        return base64.b64encode(Path(path_str).read_bytes()).decode("ascii")
    return ""


def export_documentation(
    output_dir: str | Path,
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    graph: nx.DiGraph,
    metrics: GraphMetrics,
    repo_conf: ConfidenceBreakdown,
    mod_confs: list[ConfidenceBreakdown],
    uc_confs: list[ConfidenceBreakdown],
    diagrams: UmlDiagramSet,
    narratives: DocumentationNarratives | None = None,
    commit_delta: Any = None,
    business_rules: list[Any] | None = None,
    state_transitions: list[Any] | None = None,
    glossary: dict[str, Any] | None = None,
    include_hashes: bool = False,
) -> dict[str, str]:
    """Export HLD.md, HLD.docx, HLD.html, LLD.md, LLD.docx, LLD.html, and knowledge_graph.json deterministically."""
    if narratives is None:
        from doc_engine.narrative_synthesizer import synthesize_narratives
        narratives = synthesize_narratives(analysis, use_cases, graph, metrics)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    uc_score_map = {s.target_id: s.overall_score for s in uc_confs}
    mod_score_map = {s.target_name: s for s in mod_confs}
    files_by_mod: dict[str, list] = {}
    for pf in analysis.files:
        files_by_mod.setdefault(pf.module_name, []).append(pf)
    ucs_by_mod: dict[str, list[BusinessUseCase]] = {}
    for uc in use_cases:
        ucs_by_mod.setdefault(uc.module_name, []).append(uc)
    rules_by_mod: dict[str, list[Any]] = {}
    for br in (business_rules or []):
        rules_by_mod.setdefault(br.module_name, []).append(br)
    rules_by_mod = dict(sorted(rules_by_mod.items()))

    env = jinja2.Environment(autoescape=False, trim_blocks=True, lstrip_blocks=True)

    hld_md_path = out / "HLD.md"
    hld_md_text = env.from_string(HLD_MD_TEMPLATE).render(
        analysis=analysis,
        use_cases=use_cases,
        metrics=metrics,
        repo_confidence=repo_conf,
        mod_confidences=mod_confs,
        uc_score_map=uc_score_map,
        diagrams=diagrams,
        narratives=narratives,
        commit_delta=commit_delta,
        business_rules=business_rules or [],
        rules_by_mod=rules_by_mod,
        state_transitions=state_transitions or [],
        glossary=glossary or {},
        include_hashes=include_hashes,
    )
    hld_md_path.write_text(hld_md_text, encoding="utf-8")

    lld_md_path = out / "LLD.md"
    lld_md_text = env.from_string(LLD_MD_TEMPLATE).render(
        analysis=analysis,
        mod_score_map=mod_score_map,
        files_by_mod=files_by_mod,
        ucs_by_mod=ucs_by_mod,
        diagrams=diagrams,
        narratives=narratives,
        include_hashes=include_hashes,
    )
    lld_md_path.write_text(lld_md_text, encoding="utf-8")

    hld_docx_path = out / "HLD.docx"
    _export_hld_docx(hld_docx_path, analysis, use_cases, metrics, repo_conf, mod_confs, uc_score_map, diagrams, narratives, include_hashes=include_hashes)

    lld_docx_path = out / "LLD.docx"
    _export_lld_docx(lld_docx_path, analysis, use_cases, mod_score_map, narratives, include_hashes=include_hashes, diagrams=diagrams)

    html_env = jinja2.Environment(autoescape=True, trim_blocks=True, lstrip_blocks=True)
    comp_b64 = _read_png_b64(diagrams.rendered_images.get("component_architecture"))
    dep_b64 = _read_png_b64(diagrams.rendered_images.get("deployment_topology"))
    uc_b64 = _read_png_b64(diagrams.rendered_images.get("use_case_diagram"))
    er_b64 = _read_png_b64(diagrams.rendered_images.get("er_table_diagram"))
    st_b64 = _read_png_b64(diagrams.rendered_images.get("state_lifecycle_diagram"))
    class_imgs_b64 = {
        m.name: _read_png_b64(diagrams.rendered_images.get(f"class:{m.name}"))
        for m in analysis.modules
        if diagrams.rendered_images.get(f"class:{m.name}")
    }
    seq_imgs_b64 = {
        uc.use_case_id: _read_png_b64(diagrams.rendered_images.get(f"sequence:{uc.use_case_id}"))
        for uc in use_cases
        if diagrams.rendered_images.get(f"sequence:{uc.use_case_id}")
    }

    hld_html_path = out / "HLD.html"
    hld_html_path.write_text(
        html_env.from_string(HLD_HTML_TEMPLATE).render(
            style=HTML_STYLE,
            analysis=analysis,
            use_cases=use_cases,
            metrics=metrics,
            repo_confidence=repo_conf,
            mod_confidences=mod_confs,
            uc_score_map=uc_score_map,
            diagrams=diagrams,
            narratives=narratives,
            commit_delta=commit_delta,
            business_rules=business_rules or [],
            rules_by_mod=rules_by_mod,
            state_transitions=state_transitions or [],
            glossary=glossary or {},
            include_hashes=include_hashes,
            comp_img_b64=comp_b64,
            dep_img_b64=dep_b64,
            uc_img_b64=uc_b64,
            er_img_b64=er_b64,
            st_img_b64=st_b64,
        ),
        encoding="utf-8",
    )

    lld_html_path = out / "LLD.html"
    lld_html_path.write_text(
        html_env.from_string(LLD_HTML_TEMPLATE).render(
            style=HTML_STYLE,
            analysis=analysis,
            mod_score_map=mod_score_map,
            files_by_mod=files_by_mod,
            ucs_by_mod=ucs_by_mod,
            diagrams=diagrams,
            narratives=narratives,
            include_hashes=include_hashes,
            class_imgs_b64=class_imgs_b64,
            seq_imgs_b64=seq_imgs_b64,
        ),
        encoding="utf-8",
    )

    # Export per-module split LLDs for fast browsing on large repositories
    modules_dir = out / "modules"
    modules_dir.mkdir(parents=True, exist_ok=True)
    for m in analysis.modules:
        safe_mod = re.sub(r"[^a-zA-Z0-9_-]", "_", m.name)
        single_analysis = type(analysis)(
            repo_path=analysis.repo_path,
            repo_name=f"{analysis.repo_name} ({m.name})",
            git_head_sha=analysis.git_head_sha,
            master_sha256=analysis.master_sha256,
            project_description=analysis.project_description,
            files=files_by_mod.get(m.name, []),
            modules=[m],
        )
        (modules_dir / f"LLD_{safe_mod}.md").write_text(
            env.from_string(LLD_MD_TEMPLATE).render(
                analysis=single_analysis,
                mod_score_map=mod_score_map,
                files_by_mod=files_by_mod,
                ucs_by_mod=ucs_by_mod,
                diagrams=diagrams,
                narratives=narratives,
                include_hashes=include_hashes,
            ),
            encoding="utf-8",
        )
        (modules_dir / f"LLD_{safe_mod}.html").write_text(
            html_env.from_string(LLD_HTML_TEMPLATE).render(
                style=HTML_STYLE,
                analysis=single_analysis,
                mod_score_map=mod_score_map,
                files_by_mod=files_by_mod,
                ucs_by_mod=ucs_by_mod,
                diagrams=diagrams,
                narratives=narratives,
                include_hashes=include_hashes,
                class_imgs_b64=class_imgs_b64,
                seq_imgs_b64=seq_imgs_b64,
            ),
            encoding="utf-8",
        )

    graph_json_path = out / "knowledge_graph.json"
    graph_payload = {
        "master_sha256": analysis.master_sha256,
        "git_head_sha": analysis.git_head_sha,
        "commit_time_iso": commit_delta.current_commit_time_iso if commit_delta else "",
        "update_mode": commit_delta.mode if commit_delta else "FULL_INITIAL_BUILD",
        "affected_modules": commit_delta.affected_modules if commit_delta else [],
        "commit_sequence": [
            {
                "seq": c.seq,
                "commit_sha": c.commit_sha,
                "commit_time_iso": c.commit_time_iso,
                "author": c.author,
                "subject": c.subject,
                "changed_files": c.changed_files,
            }
            for c in (commit_delta.commit_sequence if commit_delta else [])
        ],
        "nodes": sorted(
            [{"id": n, **data} for n, data in graph.nodes(data=True)],
            key=lambda x: x["id"],
        ),
        "edges": sorted(
            [{"source": u, "target": v, **data} for u, v, data in graph.edges(data=True)],
            key=lambda x: (x["source"], x["target"], x.get("edge_type", "")),
        ),
    }
    graph_json_path.write_text(json.dumps(graph_payload, indent=2, sort_keys=True), encoding="utf-8")

    return {
        "hld_md": str(hld_md_path),
        "lld_md": str(lld_md_path),
        "hld_docx": str(hld_docx_path),
        "lld_docx": str(lld_docx_path),
        "hld_html": str(hld_html_path),
        "lld_html": str(lld_html_path),
        "knowledge_graph_json": str(graph_json_path),
    }
