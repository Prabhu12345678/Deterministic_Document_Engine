"""Deterministic End-User Manual Generator (Markdown, HTML, and Word DOCX)."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Any

from docx import Document
from docx.shared import Pt, RGBColor
import jinja2

from doc_engine.models import (
    BusinessRule,
    BusinessUseCase,
    RepositoryAnalysis,
    StateTransition,
)

_XML_INVALID_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def _xml_safe(text: object) -> str:
    return _XML_INVALID_RE.sub("", str(text))


UM_STYLE = """
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color: #0f172a; background: #f8fafc; margin: 0; padding: 32px; line-height: 1.65; }
.container { max-width: 1080px; margin: 0 auto; background: #ffffff; padding: 36px 44px; border-radius: 10px; box-shadow: 0 2px 12px rgba(15, 23, 42, 0.08); }
h1 { color: #0f172a; border-bottom: 3px solid #0f766e; padding-bottom: 10px; }
h2 { color: #0f766e; margin-top: 30px; border-bottom: 1px solid #e2e8f0; padding-bottom: 6px; }
h3 { color: #1e293b; margin-top: 18px; }
code { background: #f1f5f9; padding: 2px 6px; border-radius: 4px; font-size: 0.9em; }
table { width: 100%; border-collapse: collapse; margin: 14px 0; font-size: 0.92em; }
th { background: #0f766e; color: #ffffff; text-align: left; padding: 9px 12px; }
td { border: 1px solid #cbd5e1; padding: 8px 12px; vertical-align: top; }
.card { border: 1px solid #cbd5e1; border-left: 4px solid #0f766e; border-radius: 6px; padding: 14px 18px; margin: 14px 0; background: #f8fafc; }
.badge { display: inline-block; background: #ccfbf1; color: #115e59; padding: 2px 8px; border-radius: 12px; font-size: 0.85em; font-weight: 600; }
"""

USER_MANUAL_MD = """# End-User Manual: {{ analysis.repo_name }}

## 1. Welcome & Product Overview
{{ overview_text }}

- **Modules:** {{ analysis.modules | length }} | **User-Facing Workflows:** {{ workflows | length }} | **Validation Rules:** {{ business_rules | length }}

---

## 2. User Roles & Permissions
| Role / Actor | Workflows Accessible | Example Actions |
| :--- | :---: | :--- |
{% for r in roles_matrix -%}
| **{{ r.actor }}** | {{ r.count }} | {{ r.examples | join(', ') }} |
{% endfor %}

---

## 3. Getting Started & Environment Setup
{% if env_vars %}
Required/supported environment variable **names** (configure values securely; secrets are never shown here):
- {{ env_vars | join(', ') }}
{% else %}
No explicit environment variable references detected.
{% endif %}

{% if health_endpoints %}
**Health Check Endpoints:**
{% for ep in health_endpoints -%}
- `{{ ep }}`
{% endfor %}
{% endif %}

---

## 4. Feature & Workflow Guides
{% for wf in workflows %}
### {{ wf.use_case_id }}: {{ wf.name }}
- **Who can use this:** {{ wf.actors | join(', ') }}
- **How to start:** `{{ wf.trigger_signature }}`
- **Before you begin:** {{ wf.pre_conditions | join('; ') }}
- **Steps:**
{% for step in wf.main_flow[:8] -%}
  1. {{ step }}
{% endfor %}
- **Expected Result:** {{ wf.post_conditions | join('; ') }}
{% if wf.business_rules %}
- **Validation Rules to Know:**
{% for br in wf.business_rules[:6] -%}
  - {{ br.plain_english }}
{% endfor %}
{% endif %}
{% endfor %}

---

## 5. Status & Lifecycle Guide
{% if state_transitions %}
| Record / Entity | From Status | To Status | Triggered By |
| :--- | :--- | :--- | :--- |
{% for tr in state_transitions -%}
| `{{ tr.entity_name }}` | `{{ tr.from_state }}` | `{{ tr.to_state }}` | `{{ tr.trigger }}` |
{% endfor %}
{% else %}
No explicit status lifecycle transitions were detected in this codebase snapshot.
{% endif %}

---

## 6. Validation & Error Message Reference
{% if business_rules %}
| Rule ID | Condition | Message / Behavior | Module |
| :--- | :--- | :--- | :--- |
{% for br in business_rules[:40] -%}
| `{{ br.rule_id }}` | {{ br.plain_english }} | `{{ br.outcome_message }}` | `{{ br.module_name }}` |
{% endfor %}
{% else %}
No explicit validation error messages were extracted.
{% endif %}

---

## 7. Troubleshooting & FAQ
{% for faq in faqs %}
**Q: {{ faq.question }}**
A: {{ faq.answer }}
{% endfor %}
"""

USER_MANUAL_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>User Manual: {{ analysis.repo_name }}</title>
  <style>{{ style }}</style>
</head>
<body>
<div class="container">
  <h1>End-User Manual: {{ analysis.repo_name }}</h1>
  <p>
    <span class="badge">{{ workflows | length }} User Workflows</span>
    <span class="badge">{{ roles_matrix | length }} Roles</span>
    <span class="badge">{{ business_rules | length }} Validation Rules</span>
    &nbsp; <a href="index.html">&larr; Back to Documentation Portal</a>
  </p>

  <h2>1. Welcome &amp; Product Overview</h2>
  <p>{{ overview_text }}</p>

  <h2>2. User Roles &amp; Permissions</h2>
  <table>
    <tr><th>Role / Actor</th><th>Workflows</th><th>Example Actions</th></tr>
    {% for r in roles_matrix %}
    <tr><td><strong>{{ r.actor }}</strong></td><td>{{ r.count }}</td><td>{{ r.examples | join(', ') }}</td></tr>
    {% endfor %}
  </table>

  <h2>3. Getting Started &amp; Environment Setup</h2>
  {% if env_vars %}
  <p><strong>Environment Variables (names only; values managed securely outside docs):</strong></p>
  <p>{% for v in env_vars %}<code>{{ v }}</code> {% endfor %}</p>
  {% endif %}
  {% if health_endpoints %}
  <p><strong>Health Checks:</strong> {% for ep in health_endpoints %}<code>{{ ep }}</code> {% endfor %}</p>
  {% endif %}

  <h2>4. Feature &amp; Workflow Guides</h2>
  {% for wf in workflows %}
  <div class="card">
    <h3>{{ wf.use_case_id }}: {{ wf.name }}</h3>
    <p><strong>Role(s):</strong> {{ wf.actors | join(', ') }} &nbsp;|&nbsp; <strong>Trigger:</strong> <code>{{ wf.trigger_signature }}</code></p>
    <p><strong>Before you begin:</strong> {{ wf.pre_conditions | join('; ') }}</p>
    <ol>
      {% for step in wf.main_flow[:8] %}<li>{{ step }}</li>{% endfor %}
    </ol>
    <p><strong>Expected result:</strong> {{ wf.post_conditions | join('; ') }}</p>
    {% if wf.business_rules %}
    <p><strong>Validation rules:</strong></p>
    <ul>{% for br in wf.business_rules[:6] %}<li>{{ br.plain_english }}</li>{% endfor %}</ul>
    {% endif %}
  </div>
  {% endfor %}

  <h2>5. Status &amp; Lifecycle Guide</h2>
  {% if state_transitions %}
  <table>
    <tr><th>Entity</th><th>From</th><th>To</th><th>Trigger</th></tr>
    {% for tr in state_transitions %}
    <tr><td><code>{{ tr.entity_name }}</code></td><td><code>{{ tr.from_state }}</code></td><td><code>{{ tr.to_state }}</code></td><td><code>{{ tr.trigger }}</code></td></tr>
    {% endfor %}
  </table>
  {% else %}
  <p>No explicit status lifecycle transitions were detected.</p>
  {% endif %}

  <h2>6. Validation &amp; Error Message Reference</h2>
  {% if business_rules %}
  <table>
    <tr><th>Rule ID</th><th>Rule Description</th><th>Message / Outcome</th><th>Module</th></tr>
    {% for br in business_rules[:40] %}
    <tr><td><code>{{ br.rule_id }}</code></td><td>{{ br.plain_english }}</td><td><code>{{ br.outcome_message }}</code></td><td><code>{{ br.module_name }}</code></td></tr>
    {% endfor %}
  </table>
  {% else %}
  <p>No explicit validation error messages were extracted.</p>
  {% endif %}

  <h2>7. Troubleshooting &amp; FAQ</h2>
  {% for faq in faqs %}
  <div class="card">
    <strong>Q: {{ faq.question }}</strong>
    <p>A: {{ faq.answer }}</p>
  </div>
  {% endfor %}
</div>
</body>
</html>
"""


def _build_roles_matrix(workflows: list[BusinessUseCase]) -> list[dict[str, Any]]:
    role_map: dict[str, list[str]] = {}
    for wf in workflows:
        for actor in (wf.actors or ["End User"]):
            role_map.setdefault(actor, []).append(wf.name)
    return [
        {"actor": actor, "count": len(names), "examples": names[:4]}
        for actor, names in sorted(role_map.items(), key=lambda x: (-len(x[1]), x[0]))
    ]


def _build_faqs(
    analysis: RepositoryAnalysis,
    health_endpoints: list[str],
    business_rules: list[BusinessRule],
    env_vars: list[str],
) -> list[dict[str, str]]:
    faqs: list[dict[str, str]] = []
    if health_endpoints:
        faqs.append(
            {
                "question": "How do I verify the application is up and running?",
                "answer": f"Call the health check endpoint(s): {', '.join(health_endpoints)}.",
            }
        )
    if env_vars:
        faqs.append(
            {
                "question": "Why might startup or external integrations fail?",
                "answer": f"Verify all required environment variables are configured: {', '.join(env_vars[:10])}.",
            }
        )
    for br in business_rules[:4]:
        faqs.append(
            {
                "question": f"Why did I receive '{br.outcome_message}'?",
                "answer": f"This is enforced by business rule {br.rule_id}: {br.plain_english}",
            }
        )
    if not faqs:
        faqs.append(
            {
                "question": f"Where can developers inspect technical details for {analysis.repo_name}?",
                "answer": "See HLD.html for system architecture and LLD.html for module-level design and call traces.",
            }
        )
    return faqs


def export_user_manual(
    output_dir: str | Path,
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    business_rules: list[BusinessRule],
    state_transitions: list[StateTransition],
    overview_text: str,
) -> dict[str, str]:
    """Export USER_MANUAL.md, USER_MANUAL.html, and USER_MANUAL.docx."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    workflows = [u for u in use_cases if u.trigger_type in ("UI_Action", "HTTP_API", "Message_Consumer")] or use_cases
    roles_matrix = _build_roles_matrix(workflows)
    env_vars = sorted({v for pf in analysis.files for v in pf.env_vars_used})[:30]
    health_endpoints = sorted(
        {f"{ep.method} {ep.path}" for pf in analysis.files for ep in pf.endpoints if "health" in ep.path.lower() or "ready" in ep.path.lower()}
    )
    faqs = _build_faqs(analysis, health_endpoints, business_rules, env_vars)

    md_env = jinja2.Environment(autoescape=False, trim_blocks=False, lstrip_blocks=False)
    html_env = jinja2.Environment(autoescape=True, trim_blocks=False, lstrip_blocks=False)

    um_md = out / "USER_MANUAL.md"
    um_md.write_text(
        md_env.from_string(USER_MANUAL_MD).render(
            analysis=analysis,
            overview_text=overview_text,
            workflows=workflows,
            roles_matrix=roles_matrix,
            env_vars=env_vars,
            health_endpoints=health_endpoints,
            business_rules=business_rules,
            state_transitions=state_transitions,
            faqs=faqs,
        ),
        encoding="utf-8",
    )

    um_html = out / "USER_MANUAL.html"
    um_html.write_text(
        html_env.from_string(USER_MANUAL_HTML).render(
            style=UM_STYLE,
            analysis=analysis,
            overview_text=overview_text,
            workflows=workflows,
            roles_matrix=roles_matrix,
            env_vars=env_vars,
            health_endpoints=health_endpoints,
            business_rules=business_rules,
            state_transitions=state_transitions,
            faqs=faqs,
        ),
        encoding="utf-8",
    )

    # Word DOCX User Manual
    um_docx = out / "USER_MANUAL.docx"
    doc = Document()
    title = doc.add_heading(f"End-User Manual: {analysis.repo_name}", level=0)
    title.runs[0].font.color.rgb = RGBColor(15, 118, 110)
    doc.add_heading("1. Welcome & Product Overview", level=1)
    doc.add_paragraph(_xml_safe(overview_text))
    doc.add_heading("2. User Roles & Permissions", level=1)
    for r in roles_matrix:
        doc.add_paragraph(_xml_safe(f"{r['actor']}: {r['count']} workflow(s) — {', '.join(r['examples'])}"), style="List Bullet")
    doc.add_heading("3. Feature & Workflow Guides", level=1)
    for wf in workflows[:40]:
        doc.add_heading(_xml_safe(f"{wf.use_case_id}: {wf.name}"), level=2)
        p = doc.add_paragraph()
        run = p.add_run(_xml_safe(f"Trigger: {wf.trigger_signature} | Role(s): {', '.join(wf.actors)}"))
        run.bold = True
        run.font.size = Pt(9.5)
        for step in wf.main_flow[:8]:
            doc.add_paragraph(_xml_safe(step), style="List Number")
        doc.add_paragraph(_xml_safe(f"Expected Result: {'; '.join(wf.post_conditions)}"))
    if business_rules:
        doc.add_heading("4. Validation & Error Reference", level=1)
        for br in business_rules[:40]:
            doc.add_paragraph(_xml_safe(f"{br.rule_id} [{br.module_name}]: {br.plain_english} ({br.outcome_message})"), style="List Bullet")
    doc.save(um_docx)

    return {
        "user_manual_md": str(um_md),
        "user_manual_html": str(um_html),
        "user_manual_docx": str(um_docx),
    }
