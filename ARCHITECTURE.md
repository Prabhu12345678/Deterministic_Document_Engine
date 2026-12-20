# Architecture — Deterministic Technical Documentation Engine

This document describes the system architecture, data flow, Knowledge Graph schema, semantic analyzer integration, visual rendering pipeline, optional grounded LLM orchestration, and QA verification guarantees of `doc_engine`.

---

## 1. End-to-End Pipeline

```mermaid
flowchart LR
    Repo["Checked-Out Git/DevOps Repo"] --> Parser["parser_engine.py + sql_analyzer.py<br/>(AST, Statements, Inheritance, Config, SQLGlot, Docker, SHA-256)"]
    Parser --> Commit["commit_tracker.py<br/>(git log sequence & delta)"]
    Parser --> UseCases["business_usecase_extractor.py<br/>(Deep Call Trace -> Leaf Statements)"]
    UseCases --> Semantics["business_semantics.py<br/>(Rules, Glossary, States, Journeys)"]
    Commit --> Graph["graph_builder.py<br/>(NetworkX DiGraph & Edge Resolution)"]
    Parser --> Graph
    Semantics --> Graph
    Graph --> SCIP["scip_importer.py + semantic_analyzers.py<br/>(SCIP, Roslyn Sidecar, Joern CPG, Semgrep)"]
    SCIP --> Scorer["confidence_scorer.py<br/>(Code→KG 50% + KG→Doc 50%)"]
    SCIP --> UML["diagram_renderer.py + uml_generator.py<br/>(Graphviz SVG/PNG, Matplotlib, Pillow HD)"]
    SCIP --> Narr["narrative_synthesizer.py<br/>(AST-to-Prose + Redacted Snippets)"]
    Narr --> LLM["llm_enhancer.py (Optional)<br/>(5-Stage JSON-Schema + KG Validation)"]
    LLM --> Export["doc_generator.py + user_manual_generator.py + training_guide.py<br/>(HLD, LLD, User Manual, Training Guide, Portal)"]
    UML --> Export
    Scorer --> Export
    Export --> QA["qa_verifier.py<br/>(qa_report.json)"]
```

---

## 2. Module Responsibilities

| Module | Responsibility |
| :--- | :--- |
| `doc_engine/models.py` | Core dataclasses including `StatementInfo`, `CallTraceStep`, `ConfigEntryInfo`, `SqlReferenceInfo`, `FunctionInfo`, `ClassInfo`, `DatabaseEntityInfo` (with `foreign_keys`), `ParsedFile` (with `env_vars_used`), `BusinessRule`, `StateTransition`, `BusinessUseCase`, `ConfidenceBreakdown`, `GraphMetrics`, and `UmlDiagramSet`. |
| `doc_engine/language_registry.py` | Maps 20+ code, SQL, config (`.json`, `.toml`, `.ini`, `.cfg`, `.conf`, `.properties`, `.xml`, `.csproj`, `.env*`), container, and IaC formats to cached offline `tree-sitter-language-pack` grammars (`XDG_CACHE_HOME=/opt/cache` in Docker). |
| `doc_engine/parser_engine.py` | Traverses repos respecting `.gitignore` and tightened test-file filters; computes SHA-256/Merkle/Master hashes; extracts `extends`/`implements`/base classes, semantic arrow/callback names, source-ordered `StatementInfo` lists, config entries (with secret redaction), `env_vars_used`, SQL DDL/DML/FKs, Docker/Compose/OCI metadata, and cyclomatic complexity (`lizard`). |
| `doc_engine/sql_analyzer.py` | SQLGlot-powered SQL AST parser & lineage analyzer supporting SQLite, Postgres, MySQL, T-SQL, Oracle, and Snowflake (columns, FKs, views, indexes, triggers, DML read/write lineage, column-level `SELECT` lineage), with graceful regex fallback. |
| `doc_engine/scip_importer.py` | Zero-dependency binary protobuf wire decoder for `*.scip` and `scip_index.json` indexes emitted by `scip-dotnet` (Roslyn), `scip-typescript`, `scip-python`, `scip-java`, `scip-go`, `scip-clang`, `scip-php`, and `scip-ruby`. |
| `doc_engine/semantic_analyzers.py` | Unified pluggable adapters for native compiler exports (`semantic_export*.json`), live C# Roslyn sidecar invocation (`tools/roslyn-exporter/`), Joern CPG (`cpg.json` / `joern_cpg.json`), Semgrep OSS (`semgrep_results.json` / live), and LSP binary detection. |
| `tools/roslyn-exporter/` | C# `.NET 8` sidecar CLI using `Microsoft.CodeAnalysis.CSharp` to emit compiler-resolved `calls`, `inheritance`, and `types` into `semantic_export_roslyn.json`. |
| `doc_engine/commit_tracker.py` | Reads chronological Git history (`git log --reverse`) and diffs against `.doc_engine_state.json` for `FULL_INITIAL_BUILD`, `INCREMENTAL_COMMIT_UPDATE`, or `NO_CHANGES_CACHED`. |
| `doc_engine/business_usecase_extractor.py` | Tags framework stereotypes and traces ordered calls cycle-safely (`max_depth=25`, `max_steps=60`) across HTTP endpoints, message consumers, and UI components all the way down to terminal leaf statements. |
| `doc_engine/business_semantics.py` | Loads optional `domain_glossary.yaml`, lifts guard clauses & schema constraints into plain-English `BusinessRule` items, extracts SQL `StateTransition`s, and stitches cross-service UI→API→API→Event journeys. |
| `doc_engine/graph_builder.py` | Builds the `networkx.DiGraph` Knowledge Graph with resolved internal `IMPORTS`, `INHERITS_FROM`, ordered `CALLS`, `HANDLES_ROUTE`, `CALLS_ENDPOINT`, `HAS_STATEMENT`/`NEXT_STATEMENT`, `READS_TABLE`/`WRITES_TABLE`, `FOREIGN_KEY_TO`, `USES_CONFIG`, and `ENFORCES_RULE` edges; supports incremental subgraph patching and PageRank/blast-radius metrics. |
| `doc_engine/confidence_scorer.py` | Computes reproducible 0–100% coverage confidence: **Code→KG Line Coverage (50%)** + **KG→Doc Hierarchy Translation (50%)**. |
| `doc_engine/diagram_renderer.py` | Renders Graphviz `dot` hierarchical SVG + high-DPI PNG (`dpi=180`) for Architecture, HTML-table ER, and State diagrams, plus Matplotlib executive charts (`metrics_blast_radius.png`, `metrics_layer_composition.png`) and TrueType `DejaVuSans` Pillow fallback. |
| `doc_engine/uml_generator.py` | Orchestrates PlantUML, Mermaid, Graphviz SVG/PNG, Matplotlib charts, and Class/Sequence PNG diagrams. |
| `doc_engine/narrative_synthesizer.py` | Converts AST, graph hierarchies, and use-case data into executive HLD narratives and LLD walkthroughs (rendering redacted key/value snippets for config files). |
| `doc_engine/llm_enhancer.py` | Optional, uncapped, 5-stage grounded LLM enhancer with Ollama JSON-schema `format` / OpenAI `response_format`, placeholder rejection, glossary entity/module validation, KG citations, SHA-256 caching (`.llm_cache.json`), and live `stderr` prompt/response trace logging (`DOC_ENGINE_LLM_TRACE`). |
| `doc_engine/doc_generator.py` | Exports `HLD.md`/`.html`/`.docx`, `LLD.md`/`.html`/`.docx` (including end-to-end call traces, leaf statements, class inheritance, SQL lineage, redacted config inventory), per-module `modules/LLD_*.md`/`.html`, and `knowledge_graph.json`. |
| `doc_engine/user_manual_generator.py` | Exports `USER_MANUAL.md`/`.html`/`.docx` covering Overview, Roles & Permissions, Env Setup (names only), Workflows, Status Lifecycles, Validation/Error Reference, and Troubleshooting FAQ. |
| `doc_engine/training_guide.py` | Exports `TRAINING_GUIDE.md`/`.html` (Day-1 reading order, Role-Based Onboarding Tracks, Guided Call-Trace Labs, Hotspots, interactive Quiz) and `index.html` Documentation Portal. |
| `doc_engine/qa_verifier.py` | Verifies artifact existence/non-emptiness, local HTML links, secret-pattern hygiene, diagram PNG/SVG counts, and writes `qa_report.json`. |
| `doc_engine/cli.py` | Orchestrates the full pipeline, supports `--select`, `--repo-name`, `--full-rebuild`, `--include-hashes`, `--llm-*`, `--draft-glossary`, `--min-confidence`, and `--fail-on-unpinned`. |

---

## 3. Knowledge Graph Schema

### Node Types
- **Roots & Taxonomy:** `Repository`, `KnowledgeHierarchy` (`Business`, `Data`, `Configuration`), `ArchitecturalLayer` (`Frontend`, `Middle_Tier_API`, `Business_Service`, `Data_Persistence`, `Enterprise_Messaging`, `Configuration_Infra`)
- **Code & Execution:** `ServiceModule`, `File`, `ClassOrComponent`, `FunctionOrMethod`, `Statement`, `ExternalDependency`, `SemanticSymbol` (SCIP), `CPG_*` (Joern)
- **Business, Data & Config:** `BusinessUseCase`, `BusinessRule`, `APIEndpoint`, `MessageTopic`, `DatabaseEntity`, `ConfigKey`, `SemgrepFinding`
- **Containers & Infra:** `DockerContainer`, `ContainerImage`, `InfraResource`

### Edge Types
`CONTAINS`, `IN_HIERARCHY`, `BELONGS_TO_LAYER`, `PACKAGED_IN_CONTAINER`, `BUILT_FROM_IMAGE`, `DEPENDS_ON_CONTAINER`, `IMPORTS`, `INHERITS_FROM`, `CALLS`, `HAS_STATEMENT`, `NEXT_STATEMENT`, `IMPLEMENTS_USE_CASE`, `EXPOSES_ENDPOINT`, `HANDLES_ROUTE`, `CALLS_ENDPOINT`, `CALLS_API`, `PUBLISHES_EVENT`, `CONSUMES_EVENT`, `MAPS_TO_TABLE`, `READS_TABLE`, `WRITES_TABLE`, `FOREIGN_KEY_TO`, `USES_CONFIG`, `ENFORCES_RULE`, `PROVISIONS_INFRA`, `SCIP_DEFINES`, `SCIP_REFERENCES`, `DATA_FLOWS_TO`, `CONTROL_FLOWS_TO`, `HAS_SEMGREP_FINDING`.

---

## 4. Commit-Time-Aware Incremental Update Flow

1. `compute_incremental_delta()` reads `.doc_engine_state.json` and compares `prev_sha` vs `HEAD` plus file SHA-256 hashes.
2. **`NO_CHANGES_CACHED`:** Restores the graph directly from state without rebuilding.
3. **`INCREMENTAL_COMMIT_UPDATE`:** Restores the prior graph, removes stale `file:`, `class:`, `fn:`, and `stmt:` nodes for changed/deleted files and affected modules, merges fresh subgraphs, and stamps `last_updated_commit` / `last_updated_time`.
4. **`FULL_INITIAL_BUILD`:** Builds the full graph and stamps all module/file/use-case/container nodes with `HEAD` and its ISO timestamp.

---

## 5. Confidence Score Formula

$$\text{Score} = 0.50 \times \text{Code→KG Line Coverage} + 0.50 \times \text{KG→Doc Translation}$$

- **Code→KG Line Coverage (50%):** Unique source lines covered by parsed AST classes, functions, endpoints, topics, and declarative SQL/config/IaC/container files divided by total lines.
- **KG→Doc Translation (50%):** Captured hierarchy items translated into documented HLD/LLD sections and use cases.

---

## 6. Determinism, Safety & Non-Root Docker Guarantees

- **World-Readable Offline Caches:** Docker sets `HOME=/tmp`, `MPLCONFIGDIR=/tmp/matplotlib`, and `XDG_CACHE_HOME=/opt/cache` (`chmod -R a+rX`) so running with `-u "$(id -u):$(id -g)"` works offline with zero permission errors.
- **Canonical Ordering:** Files, modules, dependencies, graph nodes, and edges are sorted deterministically before hashing and serialization.
- **Secret Hygiene:** Config entries and snippets redact sensitive keys (`password`, `secret`, `token`, `api_key`, etc.), `qa_verifier.py` scans outputs for secret patterns, and `USER_MANUAL` only exposes env var names.
- **XML & HTML Safety:** HTML templates run with Jinja2 `autoescape=True`; DOCX output sanitizes XML-1.0-disallowed control characters via `_xml_safe()`.
