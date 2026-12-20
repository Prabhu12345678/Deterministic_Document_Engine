"""Deterministic Developer Onboarding & Training Guide Generator (+ index.html Portal)."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Any

import jinja2

from doc_engine.models import (
    BusinessRule,
    BusinessUseCase,
    ConfidenceBreakdown,
    GraphMetrics,
    RepositoryAnalysis,
    StateTransition,
)

PORTAL_STYLE = """
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color: #0f172a; background: #f8fafc; margin: 0; padding: 32px; line-height: 1.6; }
.container { max-width: 1080px; margin: 0 auto; background: #ffffff; padding: 36px 44px; border-radius: 10px; box-shadow: 0 2px 12px rgba(15, 23, 42, 0.08); }
h1 { color: #0f172a; border-bottom: 2px solid #2563eb; padding-bottom: 10px; }
h2 { color: #1e293b; margin-top: 28px; border-bottom: 1px solid #e2e8f0; padding-bottom: 6px; }
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px; margin: 20px 0; }
.card { border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px; background: #f8fafc; text-decoration: none; color: #0f172a; display: block; }
.card:hover { border-color: #2563eb; background: #eff6ff; }
.card h3 { margin: 0 0 6px 0; color: #1d4ed8; }
code { background: #f1f5f9; padding: 2px 6px; border-radius: 4px; font-size: 0.9em; }
table { width: 100%; border-collapse: collapse; margin: 14px 0; font-size: 0.92em; }
th { background: #1e293b; color: #ffffff; text-align: left; padding: 9px 12px; }
td { border: 1px solid #cbd5e1; padding: 8px 12px; vertical-align: top; }
details { background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; padding: 10px 14px; margin: 10px 0; }
summary { cursor: pointer; font-weight: 600; color: #1e293b; }
.badge { display: inline-block; background: #dbeafe; color: #1e40af; padding: 2px 8px; border-radius: 12px; font-size: 0.85em; font-weight: 600; }
"""

TRAINING_MD_TEMPLATE = """# Developer Training & Onboarding Guide: {{ analysis.repo_name }}

- **Modules:** {{ analysis.modules | length }} | **Source Files:** {{ analysis.files | length }} | **Business Use Cases:** {{ use_cases | length }} | **Confidence Score:** **{{ repo_conf.overall_score }}%**

---

## 1. Recommended Day-1 Reading Order
1. **Architecture Big Picture:** Read `HLD.html` (or `HLD.md`) for the system overview, UML Use Case, ER/Table, and Component diagrams.
2. **Core Entry Points & APIs:** Start with these highest-impact modules (ranked by Knowledge Graph centrality & blast radius):
{% for m in reading_order -%}
   - **`{{ m.name }}`** ({{ m.languages | join(', ') }} · {{ m.frameworks | join(', ') or 'Standard' }} · {{ m.file_count }} files · Blast Radius: {{ metrics.blast_radius.get(m.name, 0) }})
{% endfor %}
3. **Data Model & Lifecycles:** Inspect the ER diagram and database entities: {{ db_names | join(', ') or 'No explicit DB schema detected' }}.
4. **Module Deep Dives:** Open the individual module LLDs under `modules/`.

---

## 2. Core Business Rules Every Engineer Must Know
{% if business_rules %}
| Rule ID | Module | Plain-English Policy | Source |
| :--- | :--- | :--- | :--- |
{% for br in business_rules[:15] -%}
| `{{ br.rule_id }}` | `{{ br.module_name }}` | {{ br.plain_english }} | `{{ br.source_file }}:{{ br.line }}` |
{% endfor %}
{% else %}
No explicit guard/threshold rules were extracted from this snapshot.
{% endif %}

---

## 3. Complexity & Risk Hotspots (Handle With Extra Care)
{% if hotspots %}
{% for h in hotspots -%}
- {{ h }}
{% endfor %}
{% else %}
- No high-complexity or unpinned container hotspots detected.
{% endif %}

---

## 4. Role-Based Onboarding Tracks
{% for track in role_tracks %}
### {{ track.role }}
{% for step in track.steps -%}
- {{ step }}
{% endfor %}
{% endfor %}

{% if guided_labs %}
---

## 5. Guided Call-Trace Labs (Entry → Leaf Statement)
{% for lab in guided_labs %}
### Lab {{ loop.index }}: {{ lab.title }}
- **Trigger:** `{{ lab.trigger }}` (`{{ lab.file_path }}`)
- **Walk these exact code frames:**
{% for frame in lab.frames -%}
  1. `{{ frame }}`
{% endfor %}
{% if lab.leaf %}
- **Verify terminal/leaf outcome:** {{ lab.leaf }}
{% endif %}
{% endfor %}
{% endif %}

---

## 6. Knowledge-Check Quiz (Generated From Live Codebase)
{% for q in quiz %}
**Q{{ loop.index }}. {{ q.question }}**
> **Answer:** {{ q.answer }}
{% endfor %}
"""

TRAINING_HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Training Guide: {{ analysis.repo_name }}</title>
  <style>{{ style }}</style>
</head>
<body>
<div class="container">
  <h1>Developer Training &amp; Onboarding Guide: {{ analysis.repo_name }}</h1>
  <p>
    <span class="badge">{{ analysis.modules | length }} Modules</span>
    <span class="badge">{{ analysis.files | length }} Source Files</span>
    <span class="badge">{{ use_cases | length }} Use Cases</span>
    <span class="badge">Confidence: {{ repo_conf.overall_score }}%</span>
  </p>

  <h2>1. Recommended Day-1 Reading Order</h2>
  <ol>
    <li><strong>Architecture Big Picture:</strong> Start with <a href="HLD.html">HLD.html</a> for the business overview, UML Use Case, ER/Table, and Component diagrams.</li>
    <li><strong>Core Services &amp; Entry Points (by Blast Radius):</strong>
      <ul>
        {% for m in reading_order %}
        <li><strong><code>{{ m.name }}</code></strong> &mdash; {{ m.languages | join(', ') }} ({{ m.frameworks | join(', ') or 'Standard' }}, {{ m.file_count }} files, Blast Radius: {{ metrics.blast_radius.get(m.name, 0) }})</li>
        {% endfor %}
      </ul>
    </li>
    <li><strong>Data Model:</strong> {{ db_names | join(', ') or 'No explicit DB schema detected' }}.</li>
    <li><strong>Module Deep Dives:</strong> Use the <a href="index.html">Documentation Portal</a> to jump into each module LLD.</li>
  </ol>

  <h2>2. Core Business Rules Every Engineer Must Know</h2>
  {% if business_rules %}
  <table>
    <tr><th>Rule ID</th><th>Module</th><th>Plain-English Policy</th><th>Source</th></tr>
    {% for br in business_rules[:15] %}
    <tr>
      <td><code>{{ br.rule_id }}</code></td>
      <td><code>{{ br.module_name }}</code></td>
      <td>{{ br.plain_english }}</td>
      <td><code>{{ br.source_file }}:{{ br.line }}</code></td>
    </tr>
    {% endfor %}
  </table>
  {% else %}
  <p>No explicit guard/threshold rules were extracted from this snapshot.</p>
  {% endif %}

  <h2>3. Complexity &amp; Risk Hotspots</h2>
  {% if hotspots %}
  <ul>{% for h in hotspots %}<li>{{ h }}</li>{% endfor %}</ul>
  {% else %}
  <p>No high-complexity or unpinned container hotspots detected.</p>
  {% endif %}

  <h2>4. Role-Based Onboarding Tracks</h2>
  {% for track in role_tracks %}
  <h3>{{ track.role }}</h3>
  <ul>{% for step in track.steps %}<li>{{ step }}</li>{% endfor %}</ul>
  {% endfor %}

  {% if guided_labs %}
  <h2>5. Guided Call-Trace Labs (Entry &rarr; Leaf Statement)</h2>
  {% for lab in guided_labs %}
  <details>
    <summary>Lab {{ loop.index }}: {{ lab.title }} (<code>{{ lab.trigger }}</code>)</summary>
    <ol>
      {% for frame in lab.frames %}<li><code>{{ frame }}</code></li>{% endfor %}
    </ol>
    {% if lab.leaf %}<p><strong>Terminal outcome:</strong> {{ lab.leaf }}</p>{% endif %}
  </details>
  {% endfor %}
  {% endif %}

  <h2>6. Self-Check Training Quiz (Click to Reveal Answers)</h2>
  {% for q in quiz %}
  <details>
    <summary>Q{{ loop.index }}. {{ q.question }}</summary>
    <p><strong>Answer:</strong> {{ q.answer }}</p>
  </details>
  {% endfor %}
</div>
</body>
</html>
"""

INDEX_HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Documentation Portal: {{ analysis.repo_name }}</title>
  <style>{{ style }}</style>
</head>
<body>
<div class="container">
  <h1>Documentation Portal: {{ analysis.repo_name }}</h1>
  <p>
    Generated deterministically from pure source code.
    <span class="badge">{{ analysis.modules | length }} Modules</span>
    <span class="badge">{{ analysis.files | length }} Files</span>
    <span class="badge">Coverage Confidence: {{ repo_conf.overall_score }}%</span>
  </p>

  <div class="cards">
    <a class="card" href="HLD.html"><h3>High-Level Design (HLD)</h3><p>Executive overview, architecture, UML Use Case, ER/Table, State &amp; Deployment diagrams.</p></a>
    <a class="card" href="LLD.html"><h3>Low-Level Design (LLD)</h3><p>Consolidated module deep dives, call traces to leaf statements, Class &amp; Sequence diagrams.</p></a>
    <a class="card" href="USER_MANUAL.html"><h3>End-User Manual</h3><p>Roles, permissions, step-by-step workflows, validation messages, and troubleshooting FAQ.</p></a>
    <a class="card" href="TRAINING_GUIDE.html"><h3>Training &amp; Onboarding Guide</h3><p>Role-based tracks, guided call-trace labs, business rules, hotspots, and self-check quiz.</p></a>
    <a class="card" href="traceability.html"><h3>Traceability Explorer</h3><p>Searchable Use Case &rarr; Endpoint &rarr; Call Depth &rarr; Table &rarr; Rule &rarr; Leaf Outcome matrix.</p></a>
  </div>

  <h2>Per-Module Low-Level Designs</h2>
  <input id="modSearch" type="text" placeholder="Search modules, languages, or frameworks..." oninput="filterMods()" style="width:100%; padding:9px 12px; border:1px solid #cbd5e1; border-radius:6px; margin:8px 0 12px 0; box-sizing:border-box;" />
  <table id="modTable">
    <tr><th>Module</th><th>Languages</th><th>Frameworks</th><th>Files</th><th>Links</th></tr>
    {% for m in module_links %}
    <tr>
      <td><code>{{ m.name }}</code></td>
      <td>{{ m.languages }}</td>
      <td>{{ m.frameworks }}</td>
      <td>{{ m.file_count }}</td>
      <td><a href="modules/{{ m.html_file }}">HTML</a> | <a href="modules/{{ m.md_file }}">Markdown</a></td>
    </tr>
    {% endfor %}
  </table>
</div>
<script>
function filterMods() {
  var q = document.getElementById('modSearch').value.toLowerCase();
  var rows = document.querySelectorAll('#modTable tr');
  for (var i = 1; i < rows.length; i++) {
    rows[i].style.display = rows[i].innerText.toLowerCase().indexOf(q) >= 0 ? '' : 'none';
  }
}
</script>
</body>
</html>
"""


def _build_quiz(
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    business_rules: list[BusinessRule],
    state_transitions: list[StateTransition],
    glossary: dict[str, Any],
) -> list[dict[str, str]]:
    quiz: list[dict[str, str]] = []

    for uc in use_cases[:3]:
        if uc.trigger_type == "HTTP_API":
            quiz.append(
                {
                    "question": f"Which HTTP endpoint triggers the '{uc.name}' use case in `{uc.module_name}`?",
                    "answer": f"`{uc.trigger_signature}` implemented in `{uc.file_path}` (Actors: {', '.join(uc.actors)}).",
                }
            )
    for br in business_rules[:3]:
        quiz.append(
            {
                "question": f"What condition triggers business rule `{br.rule_id}` in `{br.module_name}`?",
                "answer": f"{br.plain_english} (Source: `{br.source_file}:{br.line}`).",
            }
        )
    for tr in state_transitions[:2]:
        quiz.append(
            {
                "question": f"What state transition is defined for entity `{tr.entity_name}`?",
                "answer": f"`{tr.from_state}` → `{tr.to_state}` triggered by `{tr.trigger}`.",
            }
        )
    for mod_k, cap in list((glossary.get("capabilities") or {}).items())[:2]:
        quiz.append(
            {
                "question": f"What is the primary business capability of module `{mod_k}`?",
                "answer": f"{cap}.",
            }
        )

    if not quiz and analysis.modules:
        m = analysis.modules[0]
        quiz.append(
            {
                "question": f"Which language(s) and framework(s) power module `{m.name}`?",
                "answer": f"Languages: {', '.join(m.languages)}; Frameworks: {', '.join(m.frameworks) or 'Standard'}.",
            }
        )
    return quiz


def export_training_and_portal(
    output_dir: str | Path,
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    metrics: GraphMetrics,
    repo_conf: ConfidenceBreakdown,
    business_rules: list[BusinessRule],
    state_transitions: list[StateTransition],
    glossary: dict[str, Any],
) -> dict[str, str]:
    """Export TRAINING_GUIDE.md, TRAINING_GUIDE.html, and index.html portal."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    reading_order = sorted(
        analysis.modules,
        key=lambda m: (-metrics.blast_radius.get(m.name, 0), m.name),
    )
    db_names = sorted({db.name for f in analysis.files for db in f.database_entities})

    hotspots: list[str] = []
    for pf in analysis.files:
        for fn in pf.functions:
            if fn.cyclomatic_complexity > 15:
                hotspots.append(
                    f"High complexity in `{fn.qualified_name}` (`{pf.relative_path}:{fn.start_line}`, CC={fn.cyclomatic_complexity})."
                )
    for risk in analysis.risk_findings[:10]:
        hotspots.append(f"Container/supply-chain risk: {risk}")

    quiz = _build_quiz(analysis, use_cases, business_rules, state_transitions, glossary)

    # Role-based onboarding tracks
    api_mods = sorted({u.module_name for u in use_cases if u.trigger_type == "HTTP_API"})
    ui_mods = sorted({u.module_name for u in use_cases if u.trigger_type == "UI_Action"})
    env_vars = sorted({v for f in analysis.files for v in f.env_vars_used})[:8]
    role_tracks = [
        {
            "role": "Backend / API Engineer",
            "steps": [
                f"Start with API module(s): {', '.join(api_mods) or 'see HLD Module Inventory'}.",
                f"Review {len(business_rules)} lifted business rule(s) and data entities: {', '.join(db_names[:8]) or 'none'}.",
                "Walk the Guided Call-Trace Labs below from HTTP trigger to leaf DB/return statements.",
            ],
        },
        {
            "role": "Frontend / UI Engineer",
            "steps": [
                f"Inspect UI module(s): {', '.join(ui_mods) or 'no explicit UI components detected'}.",
                "Review USER_MANUAL.html for user-facing workflows, form rules, and validation messages.",
            ],
        },
        {
            "role": "DevOps / SRE",
            "steps": [
                f"Review {len(analysis.dockerfiles)} Dockerfile(s) and {len(analysis.compose_files)} Compose file(s) in HLD.html.",
                f"Verify required environment variables: {', '.join(env_vars) or 'none explicitly referenced'}.",
                f"Address {len(analysis.risk_findings)} container/supply-chain finding(s) listed in Hotspots.",
            ],
        },
        {
            "role": "QA & Support",
            "steps": [
                "Use USER_MANUAL.html Section 6 for exact validation error messages and FAQs.",
                "Prioritize regression tests around high-complexity functions listed in Section 3.",
            ],
        },
    ]

    # Guided call-trace labs from top UCs with real trace frames
    guided_labs = [
        {
            "title": f"{u.use_case_id}: {u.name}",
            "trigger": u.trigger_signature,
            "file_path": u.file_path,
            "frames": [
                f"{s.qualified_name} ({s.business_role}, {s.file_path}:{s.start_line}–{s.end_line})"
                for s in u.call_trace[:8]
            ],
            "leaf": u.leaf_statements[0] if u.leaf_statements else "",
        }
        for u in use_cases
        if u.call_trace
    ][:5]

    md_env = jinja2.Environment(autoescape=False, trim_blocks=False, lstrip_blocks=False)
    html_env = jinja2.Environment(autoescape=True, trim_blocks=False, lstrip_blocks=False)

    t_md_path = out / "TRAINING_GUIDE.md"
    t_md_path.write_text(
        md_env.from_string(TRAINING_MD_TEMPLATE).render(
            analysis=analysis,
            use_cases=use_cases,
            metrics=metrics,
            repo_conf=repo_conf,
            reading_order=reading_order,
            db_names=db_names,
            business_rules=business_rules,
            hotspots=hotspots,
            role_tracks=role_tracks,
            guided_labs=guided_labs,
            quiz=quiz,
        ),
        encoding="utf-8",
    )

    t_html_path = out / "TRAINING_GUIDE.html"
    t_html_path.write_text(
        html_env.from_string(TRAINING_HTML_TEMPLATE).render(
            style=PORTAL_STYLE,
            analysis=analysis,
            use_cases=use_cases,
            metrics=metrics,
            repo_conf=repo_conf,
            reading_order=reading_order,
            db_names=db_names,
            business_rules=business_rules,
            hotspots=hotspots,
            role_tracks=role_tracks,
            guided_labs=guided_labs,
            quiz=quiz,
        ),
        encoding="utf-8",
    )

    module_links = [
        {
            "name": m.name,
            "languages": ", ".join(m.languages),
            "frameworks": ", ".join(m.frameworks) or "Standard",
            "file_count": m.file_count,
            "html_file": f"LLD_{re.sub(r'[^a-zA-Z0-9_-]', '_', m.name)}.html",
            "md_file": f"LLD_{re.sub(r'[^a-zA-Z0-9_-]', '_', m.name)}.md",
        }
        for m in analysis.modules
    ]
    index_path = out / "index.html"
    index_path.write_text(
        html_env.from_string(INDEX_HTML_TEMPLATE).render(
            style=PORTAL_STYLE,
            analysis=analysis,
            repo_conf=repo_conf,
            module_links=module_links,
        ),
        encoding="utf-8",
    )

    return {
        "training_guide_md": str(t_md_path),
        "training_guide_html": str(t_html_path),
        "portal_index_html": str(index_path),
    }


TRACEABILITY_HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Traceability Explorer: {{ analysis.repo_name }}</title>
  <style>{{ style }}
  #searchBox { width: 100%; padding: 10px 14px; font-size: 0.95em; border: 1px solid #cbd5e1; border-radius: 6px; margin: 12px 0; box-sizing: border-box; }
  </style>
</head>
<body>
<div class="container">
  <h1>Traceability Explorer: {{ analysis.repo_name }}</h1>
  <p><a href="index.html">&larr; Back to Documentation Portal</a> &nbsp;|&nbsp; <span class="badge">{{ rows | length }} Traceable Use Case(s)</span></p>
  <input id="searchBox" type="text" placeholder="Filter by use case, module, trigger, table, rule ID, or file..." oninput="filterRows()" />
  <table id="traceTable">
    <thead>
      <tr><th>UC ID</th><th>Use Case</th><th>Module</th><th>Trigger</th><th>Depth</th><th>Tables</th><th>Rules</th><th>Source</th><th>Leaf Outcome</th></tr>
    </thead>
    <tbody>
      {% for r in rows %}
      <tr>
        <td><code>{{ r.use_case_id }}</code></td>
        <td>{{ r.use_case_name }}</td>
        <td><code>{{ r.module_name }}</code></td>
        <td><code>{{ r.trigger }}</code></td>
        <td>{{ r.call_depth }}</td>
        <td>{{ r.tables }}</td>
        <td>{{ r.rule_ids }}</td>
        <td><code>{{ r.source_file }}</code></td>
        <td>{{ r.leaf_outcome }}</td>
      </tr>
      {% endfor %}
    </tbody>
  </table>
</div>
<script>
function filterRows() {
  var q = document.getElementById('searchBox').value.toLowerCase();
  var trs = document.querySelectorAll('#traceTable tbody tr');
  for (var i = 0; i < trs.length; i++) {
    trs[i].style.display = trs[i].innerText.toLowerCase().indexOf(q) >= 0 ? '' : 'none';
  }
}
</script>
</body>
</html>
"""


def export_traceability_explorer(
    output_dir: str | Path,
    analysis: RepositoryAnalysis,
    rows: list[Any],
) -> str:
    """Export searchable traceability.html explorer page."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    html_env = jinja2.Environment(autoescape=True, trim_blocks=True, lstrip_blocks=True)
    path = out / "traceability.html"
    path.write_text(
        html_env.from_string(TRACEABILITY_HTML_TEMPLATE).render(
            style=PORTAL_STYLE,
            analysis=analysis,
            rows=rows,
        ),
        encoding="utf-8",
    )
    return str(path)
