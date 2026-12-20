# Deterministic Technical Documentation Engine

A **deterministic, offline-first** Python documentation engine that ingests locally checked-out Git/DevOps repositories—including source code, configuration files, SQL schemas, data-layer classes, Dockerfiles, Docker Compose topologies, OCI image metadata, and IaC—and generates executive-grade **High-Level Design (HLD)**, **Low-Level Design (LLD)**, **End-User Manual (`USER_MANUAL`)**, and **Developer Training & Onboarding Guide (`TRAINING_GUIDE`)** deliverables in **Markdown (`.md`), self-contained HTML (`.html`), and Microsoft Word (`.docx`)**, alongside a queryable **Knowledge Graph (`knowledge_graph.json`)** and automated **QA report (`qa_report.json`)**.

**Zero mandatory AI/LLM dependencies at runtime.** Every AST symbol, statement-level call trace, SQL lineage edge, business rule, UML diagram, SHA-256 fingerprint, commit lineage entry, and confidence score is reproducible deterministically. Optional local/cloud LLM prose enhancement (Ollama, OpenAI-compatible, Anthropic Claude, Google Antigravity SDK) is opt-in and strictly grounded in deterministic Knowledge Graph facts.

---

## Key Capabilities

- **Polyglot AST, Configuration & SQL Ingestion:** Parses 20+ languages, config formats (`.json`, `.toml`, `.ini`, `.cfg`, `.conf`, `.properties`, `.xml`, `.csproj`, `.env*` with secret redaction), and container/IaC specs offline via `tree-sitter` and `tree-sitter-language-pack` (Java, C#, Python, Go, PHP, Ruby, Kotlin, Scala, JavaScript, TypeScript, TSX, Astro, Vue, Svelte, C, C++, Rust, SQL, Dockerfile, Docker Compose, Docker Bake, Bash, PowerShell, HCL/Terraform, YAML/Kubernetes).
- **Statement-Level Call Tracing & Inheritance:** Captures `extends`/`implements`/base classes/Go struct embedding/Rust trait impls, class kinds and fields, semantic names for arrow/callback functions, ordered executable statements (`StatementInfo`), and cycle-safe multi-hop call traces from UI/API/Message triggers down to terminal leaf statements.
- **SQLGlot AST & Lineage (`doc_engine/sql_analyzer.py`):** Extracts tables, columns, views, indexes, triggers, procedures, inline & table-level `FOREIGN KEY ... REFERENCES`, DML read/write table lineage, and column-level `SELECT` lineage across SQLite, Postgres, MySQL, T-SQL, Oracle, and Snowflake (with graceful regex fallback).
- **Roslyn-Level Semantic Analyzer Adapters:**
  - **SCIP Importer (`doc_engine/scip_importer.py`):** Zero-dependency binary protobuf decoder for `*.scip` (from `scip-dotnet`/Roslyn, `scip-typescript`, `scip-python`, `scip-java`, `scip-go`, `scip-clang`, `scip-php`, `scip-ruby`) and `scip_index.json`.
  - **Live C# Roslyn Sidecar (`tools/roslyn-exporter/`):** Real `Microsoft.CodeAnalysis.CSharp` exporter that runs automatically when `dotnet` is available (optional Docker build arg `--build-arg INSTALL_DOTNET=1`).
  - **Unified Adapters (`doc_engine/semantic_analyzers.py`):** Supports compiler-native `semantic_export*.json`, **Joern CPG** (`cpg.json` / `joern_cpg.json` CFG/DDG edges), **Semgrep OSS** (`semgrep_results.json` / live), and LSP server detection.
- **Unified Knowledge Graph (`doc_engine/graph_builder.py`):** Resolves internal `IMPORTS` (`file → file`), `INHERITS_FROM` (`class → class`), ordered `CALLS` (`fn → fn`), `HANDLES_ROUTE`, `CALLS_ENDPOINT` (UI/service → backend API), `HAS_STATEMENT` / `NEXT_STATEMENT`, `READS_TABLE` / `WRITES_TABLE`, `FOREIGN_KEY_TO`, `USES_CONFIG`, and `ENFORCES_RULE` edges.
- **Publication-Grade Offline Diagrams (`doc_engine/diagram_renderer.py` + `uml_generator.py`):** Renders Graphviz hierarchical SVG + high-DPI PNG (`dpi=180`) for layered Component Architecture (with swimlanes & legend), HTML-table ER Schema (columns & crow's-foot FK edges), and Lifecycle State Diagrams; Matplotlib executive charts (`metrics_blast_radius.png`, `metrics_layer_composition.png`); plus high-DPI TrueType `DejaVuSans` Pillow fallbacks.
- **End-User Manual (`doc_engine/user_manual_generator.py`):** Generates `USER_MANUAL.md`, `.html`, and `.docx` with Product Overview, Roles & Permissions Matrix, Env Setup (names only), Step-by-Step Feature/Workflow Guides, Status Lifecycle Guide, Validation/Error Reference, and Troubleshooting FAQ.
- **Developer Training Guide (`doc_engine/training_guide.py`):** Includes Day-1 reading order (by KG blast radius), Core Business Rules, Complexity/Risk Hotspots, **Role-Based Onboarding Tracks**, **Guided Call-Trace Labs**, and an interactive self-check quiz.
- **Optional Grounded 5-Stage LLM Enhancer (`doc_engine/llm_enhancer.py`):** Off by default (`--llm-provider none`). When enabled, uses grammar-constrained JSON schemas (Ollama `format` / OpenAI `response_format`), **no artificial cap on call count**, placeholder/hallucination rejection, traceable KG citations, content-hash caching (`.llm_cache.json`), and live `stderr` prompt/response trace logging (`DOC_ENGINE_LLM_TRACE=0` to disable). Covers:
  1. HLD executive business overview
  2. HLD architecture, data-layer, and security narratives
  3. HLD end-to-end flow walkthroughs (all use cases, chunked)
  4. LLD per-module executive summaries (all active modules)
  5. LLD business rule phrasing & function business purposes (all rules/named functions, chunked)
- **Automated Post-Generation QA Gate (`doc_engine/qa_verifier.py`):** Verifies all artifacts exist and are non-empty, checks local HTML links for broken targets, scans MD/HTML outputs for secret patterns, counts PNG/SVG diagrams, and exports `qa_report.json`.
- **Cryptographic SHA-256 Integrity & Supply-Chain Auditing:** Computes per-file SHA-256, per-module Merkle hashes, Repository Master SHA-256, `git rev-parse HEAD`, multi-stage `Dockerfile` `@sha256:` pinning, `docker-compose*.yml` topologies, and local OCI `.tar`/`manifest.json` digests.
- **Commit-Time-Aware Incremental Updates:** Tracks Git commit sequences (`git log`) in `.doc_engine_state.json` and patches only affected Knowledge Graph subgraphs.
- **Pure Source Code Only:** Excludes unit/integration/E2E/regression test directories and scripts (`test-*.js/ts`, `run-e2e-*.js/ts`, `*-regression.*`) plus generated/bundled folders and lockfiles.
- **Pluggable Framework Adapter Registry (`doc_engine/parsers/`):** Supports built-in decorators, external pip `entry_points`, and declarative YAML rule packs.

---

## Project Structure

```text
.
├── doc_engine/
│   ├── cli.py                        # CLI entry point & pipeline runner (--repo-name, --llm-*, --full-rebuild)
│   ├── models.py                     # Core dataclasses (AST, StatementInfo, CallTraceStep, ConfigEntryInfo, SQL)
│   ├── language_registry.py          # Grammar, config & container registry (tree-sitter offline cache)
│   ├── parser_engine.py              # Polyglot AST, inheritance, statements, config, Docker, Compose, OCI & SHA-256
│   ├── sql_analyzer.py               # SQLGlot SQL AST, FK & column/table lineage analyzer
│   ├── scip_importer.py              # Zero-dependency SCIP protobuf & JSON Knowledge Graph enricher
│   ├── semantic_analyzers.py         # Roslyn sidecar runner, Joern CPG, Semgrep & LSP adapters
│   ├── business_usecase_extractor.py # Framework tagging, actors & deep call tracing to leaf statements
│   ├── business_semantics.py         # Business rules, glossary, state machines & cross-service journeys
│   ├── graph_builder.py              # NetworkX Knowledge Graph, edge resolution & incremental patching
│   ├── commit_tracker.py             # Git commit-sequence & delta state tracker
│   ├── confidence_scorer.py          # Coverage-based confidence scorer (Code→KG 50%, KG→Doc 50%)
│   ├── diagram_renderer.py           # Graphviz (SVG/PNG), Matplotlib charts & TrueType Pillow fallback
│   ├── uml_generator.py              # Mermaid, PlantUML, Graphviz & PNG UML diagram orchestration
│   ├── narrative_synthesizer.py      # Deterministic AST-to-prose HLD/LLD synthesizer (redacted config snippets)
│   ├── llm_enhancer.py               # Optional 5-stage JSON-schema LLM enhancer + trace logging + validator
│   ├── doc_generator.py              # HLD/LLD exporters (MD, self-contained HTML, XML-safe DOCX, JSON)
│   ├── user_manual_generator.py      # End-User Manual generator (MD, HTML, DOCX)
│   ├── training_guide.py             # Role-based Training Guide & index.html Documentation Portal
│   ├── qa_verifier.py                # Post-generation QA verifier (links, artifacts, secret scan, qa_report.json)
│   └── parsers/                      # Pluggable framework adapter registry
├── tools/
│   └── roslyn-exporter/              # Live C# Roslyn (Microsoft.CodeAnalysis.CSharp) sidecar CLI
├── sample_repo/                      # Multi-language containerized FinTech sample repository
├── tests/                            # Unit, integration, call-trace, SCIP, SQLGlot, LLM & E2E tests
├── Dockerfile                        # Offline image (Graphviz, Matplotlib, SQLGlot, fonts, optional .NET 8/Roslyn)
├── docker-compose.yml                # Compose runner with host.docker.internal Ollama wiring
├── llm_config.example.yaml           # Example LLM configuration (Ollama / OpenAI / Claude / Antigravity)
├── requirements.txt
├── ARCHITECTURE.md
└── PLAN.md
```

---

## Quick Start

### Local Python

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

# Run on sample_repo
.venv/bin/python -m doc_engine.cli sample_repo -o docs_output

# Run on any repo with explicit display name and full rebuild
.venv/bin/python -m doc_engine.cli /path/to/repo -o docs_output --repo-name MyApp --full-rebuild
```

### Docker (with Graphviz, Matplotlib, SQLGlot & Optional Live Roslyn)

```bash
# Standard build (offline tree-sitter + Graphviz + Matplotlib + SQLGlot)
docker build -t doc-engine .

# Optional: include .NET 8 SDK + live C# Roslyn sidecar
docker build --build-arg INSTALL_DOTNET=1 -t doc-engine .

# Run with local host Ollama LLM, glossary drafting, full rebuild & non-root ownership
mkdir -p docs_output_app
docker run --rm \
  -u "$(id -u):$(id -g)" \
  --network=host \
  -v /path/to/your/repo:/repo:ro \
  -v $(pwd)/docs_output_app:/output \
  -v $(pwd)/llm_config.yaml:/config/llm_config.yaml:ro \
  doc-engine /repo -o /output \
  --repo-name MyApp \
  --full-rebuild \
  --draft-glossary \
  --llm-config /config/llm_config.yaml \
  --llm-timeout 240
```

> Pass `-e DOC_ENGINE_LLM_TRACE=0` to suppress full prompt/response `stderr` logs.

---

## Generated Outputs

| File | Description |
| :--- | :--- |
| `index.html` | Documentation Portal linking HLD, LLD, User Manual, Training Guide, and every module LLD |
| `HLD.html` / `HLD.md` / `HLD.docx` | High-Level Design with embedded UML/metrics diagrams, confidence breakdown, business rules, glossary, and 6-layer matrix (`--include-hashes` for audit SHA-256 tables) |
| `LLD.html` / `LLD.md` / `LLD.docx` | Low-Level Design with end-to-end call traces to leaf statements, class inheritance, SQL lineage, redacted config inventory, and annotated source snippets |
| `modules/LLD_<module>.html` / `.md` | Per-module split LLDs |
| `USER_MANUAL.html` / `.md` / `.docx` | End-User Manual (roles, setup, workflows, lifecycle statuses, error reference, FAQ) |
| `TRAINING_GUIDE.html` / `.md` | Onboarding guide with Day-1 reading order, role tracks, guided call-trace labs, hotspots, and self-check quiz |
| `knowledge_graph.json` | Sorted JSON export of the unified Knowledge Graph, hierarchies, and commit lineage |
| `qa_report.json` | Automated post-generation QA report (artifacts, diagrams, link checks, secret scan, LLM stats) |
| `domain_glossary.draft.yaml` | Optional draft glossary generated with `--draft-glossary` |
| `diagrams/*.png` & `*.svg` | Graphviz UML/ER/State/Architecture diagrams, Matplotlib metrics charts, and Class/Sequence PNGs |
| `.doc_engine_state.json` & `.llm_cache.json` | Incremental commit cache and SHA-256 LLM response cache |

---

## Running the Test Suite

```bash
.venv/bin/python -m pytest -v
```

Covers language detection, offline `tree-sitter` loading, SHA-256/Merkle determinism, config parsing & secret redaction, SQLGlot AST/FK/lineage, polyglot `extends`/`implements`, semantic callback naming, deep multi-hop statement-level call tracing, SCIP protobuf decoding, Roslyn/Joern/Semgrep adapters, Knowledge Graph resolution & incremental updates, confidence scoring, 5-stage LLM enhancer & anti-hallucination validator, User Manual generation, Training Guide, QA gate verification, DOCX XML sanitization, and regression determinism.

---

## Dependencies

Uses free, open-source packages: `tree-sitter`, `tree-sitter-language-pack`, `networkx`, `jinja2`, `python-docx`, `lizard`, `pathspec`, `pyyaml`, `toml`, `pillow`, `graphviz`, `matplotlib`, `sqlglot`, and `pytest` (plus optional system `graphviz`, `fonts-dejavu-core`, and `.NET 8 SDK` for live Roslyn).
