# Implementation Plan & Roadmap

## Completed Milestones

### Phase 1 — Core Deterministic Engine
- [x] Project scaffolding (`pyproject.toml`, `requirements.txt`, `doc_engine/models.py`)
- [x] Offline polyglot & container grammar registry (`doc_engine/language_registry.py`) across 20+ languages and `.astro`/`.vue`/`.svelte`
- [x] Polyglot AST, Dockerfile multi-stage/`@sha256:`, Docker Compose topology, OCI `.tar`/`manifest.json`, build manifest, `.gitignore`, and SHA-256 Merkle/Master parser (`doc_engine/parser_engine.py`)
- [x] Framework stereotype tagging & deterministic business use-case extraction (`doc_engine/business_usecase_extractor.py`)
- [x] `networkx.DiGraph` Knowledge Graph builder with PageRank, Blast Radius, and Cyclomatic Complexity metrics (`doc_engine/graph_builder.py`)
- [x] Coverage-based deterministic Confidence Score calculator (`doc_engine/confidence_scorer.py`)
- [x] UML diagram generator (Component, Deployment, Class, Sequence + offline PNGs) (`doc_engine/uml_generator.py`)
- [x] Executive HLD/LLD exporters in Markdown (`.md`) and Word (`.docx`) (`doc_engine/doc_generator.py`)
- [x] Multi-language containerized `sample_repo/` and unit/integration/regression test suite

### Phase 2 — Rich Outputs, Narratives & Real-World Usability
- [x] Self-contained HTML export (`HLD.html`, `LLD.html`) with embedded base64 PNG diagrams
- [x] Deterministic AST-to-prose narrative synthesizer (`doc_engine/narrative_synthesizer.py`) with line-numbered code snippets
- [x] Interactive repository folder selection (`--select`) and expanded web stack detection (Astro, Next.js App Router APIs, Zod, SQLite/`better-sqlite3`, JWT/OTP/SMTP)
- [x] Knowledge Graph `Business` / `Data` / `Configuration` hierarchy & 6-layer reverse-analysis matrix
- [x] XML-1.0 control-character sanitization (`_xml_safe`) in `.docx` exports
- [x] Per-module split LLD exports (`modules/LLD_<module>.md` / `.html`) and CI/CD quality gates (`--min-confidence`, `--fail-on-unpinned`)

### Phase 3 — Commit Awareness, Business Semantics & Deep Call Traces
- [x] Commit-sequence tracker & incremental Knowledge Graph patching (`doc_engine/commit_tracker.py`, `--full-rebuild`)
- [x] Controller base-path joining (`@RequestMapping` + `@PostMapping`, `[Route]` + `[HttpPost]`)
- [x] Business rule lifting with plain-English decision tables & exact error messages (`doc_engine/business_semantics.py`)
- [x] Optional repo-local `domain_glossary.yaml` overlay (`sample_repo/domain_glossary.yaml`)
- [x] Entity lifecycle state transition extraction & cross-service UI→API→API→Event journey stitching
- [x] Configuration file parsing (`.json`, `.toml`, `.ini`, `.cfg`, `.conf`, `.properties`, `.xml`, `.csproj`, `.env*`) with secret redaction
- [x] Polyglot `extends`/`implements`/base-class/struct-embedding extraction, class kinds, and fields
- [x] Source-ordered executable `StatementInfo` extraction and cycle-safe deep call tracing down to leaf statements (`CallTraceStep`, `leaf_statements`)
- [x] Resolved internal `IMPORTS`, `INHERITS_FROM`, ordered `CALLS`, `HAS_STATEMENT`/`NEXT_STATEMENT`, `READS_TABLE`/`WRITES_TABLE`, `FOREIGN_KEY_TO`, `HANDLES_ROUTE`, `CALLS_ENDPOINT`, `USES_CONFIG`, and `ENFORCES_RULE` Knowledge Graph edges
- [x] Semantic naming for anonymous arrow/callback functions and tightened test-script filtering (`scripts/test-*.js`, `run-e2e-*.js`, `*-regression.*`)
- [x] `--repo-name` CLI flag for accurate Docker mount naming

### Phase 4 — Visual Quality, Deliverables, LLM Orchestration & QA Gate
- [x] Graphviz (`dot`) hierarchical SVG + high-DPI PNG renderer for Component Architecture, HTML-table ER, and Lifecycle State diagrams (`doc_engine/diagram_renderer.py`)
- [x] Matplotlib executive metrics charts (`metrics_blast_radius.png`, `metrics_layer_composition.png`) with TrueType `DejaVuSans` Pillow fallback
- [x] End-User Manual generator (`doc_engine/user_manual_generator.py` → `USER_MANUAL.md`/`.html`/`.docx`)
- [x] Upgraded Training Guide (`doc_engine/training_guide.py`) with Role-Based Onboarding Tracks, Guided Call-Trace Labs, and User Manual portal card
- [x] Uncapped 5-stage optional LLM enhancer (`doc_engine/llm_enhancer.py`) with Ollama JSON-schema `format` / OpenAI `response_format`, placeholder rejection, glossary key validation, KG citation badges, SHA-256 caching, and live `stderr` prompt/response trace logging (`DOC_ENGINE_LLM_TRACE`)
- [x] Post-generation automated QA verifier (`doc_engine/qa_verifier.py` → `qa_report.json`)
- [x] Non-root Docker compatibility (`HOME=/tmp`, `MPLCONFIGDIR=/tmp/matplotlib`, world-readable `XDG_CACHE_HOME=/opt/cache`)

### Phase 5 — Roslyn-Equivalent Semantic Analyzers
- [x] SQLGlot SQL AST, FK, and table/column lineage analyzer (`doc_engine/sql_analyzer.py`)
- [x] Zero-dependency SCIP binary protobuf & JSON Knowledge Graph enricher (`doc_engine/scip_importer.py`)
- [x] Unified pluggable semantic analyzer adapters for Native Compilers, Joern CPG, Semgrep OSS, and LSP detection (`doc_engine/semantic_analyzers.py`)
- [x] Real C# Roslyn (`.NET 8`, `Microsoft.CodeAnalysis.CSharp`) sidecar CLI (`tools/roslyn-exporter/`) with optional Docker `--build-arg INSTALL_DOTNET=1`

---

## Optional Future Enhancements
- [ ] **LLD DOCX Full Parity:** Mirror the new call-trace, leaf-statement, inheritance, SQL lineage, and redacted config tables into `LLD.docx` (already rendered in `LLD.md`, `LLD.html`, and `modules/LLD_*.md/.html`).
- [ ] **Live LSP Query Mode (`multilspy`):** Active on-demand `callHierarchy` / `implementation` queries against running language servers without requiring pre-exported SCIP files.
- [ ] **Live Joern CPG Runner:** Auto-invoke `joern` CLI when installed for automated CFG/PDG export on target repos.
- [ ] **Incremental File-AST Caching:** Cache serialized `ParsedFile` objects inside `.doc_engine_state.json` to skip re-parsing unchanged files on very large monorepos.
- [ ] **SARIF Export:** Emit SARIF audit reports alongside `qa_report.json` for GitHub/GitLab Code Scanning integration.
