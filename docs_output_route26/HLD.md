# High-Level Design (HLD): Route26

## 1. Executive System Overview, Business Purpose & Layer Architecture
A production-ready, highly configurable, and bulletproof secure lead-generation travel website built with modern Jamstack architecture. 1. Destination Selection - 14 destinations + "Other" with text input Static reverse-analysis of `Route26` reveals a business domain centered on admin_users, form_configs, form_submissions, rate_limits, delivering capabilities including: UI Workflow: Camps Section, UI Workflow: Step1 Destination, UI Workflow: Step2 Dates, UI Workflow: Step3 Travelers, UI Workflow: Step4 Accommodation, UI Workflow: Step5 Details, UI Workflow: Step6 Lead Capture, UI Workflow: Theme Provider, UI Workflow: Travel Form, UI Workflow: Layout.

The `Route26` repository is a polyglot, containerized enterprise system comprising 5 logical service module(s) across 60 analyzed file(s) using env, javascript, json, toml, tsx, typescript, yaml. It leverages Astro, Auth/Security (JWT/OTP/SMTP), Config (ENV), Config (JSON), Config (TOML), React/Next.js, Zod Validation to implement 24 deterministic business use case(s), exposing 9 HTTP API endpoint(s), 0 asynchronous messaging channel(s), and 8 persisted database entity/table definition(s). The codebase snapshot is cryptographically attested by Master SHA-256 `e9415e582c8689e80e30821393fe25888863b5f03740a1711d290f84f801e114`.

- **Architectural Style:** Modular Containerized Service Architecture
- **UI / Presentation Layer (Frontend):** Comprises 20 UI component/page file(s) (astro.config.mjs, src/components/CampsSection.astro, src/components/Step1Destination.astro, src/components/Step2Dates.astro, src/components/Step3Travelers.astro, src/components/Step4Accommodation.astro, src/components/Step5Details.astro, src/components/Step6LeadCapture.astro), rendering user interfaces and dispatching requests to middle-tier APIs.
- **Middle Tier & API Layer:** Exposes 9 HTTP endpoint(s) across middle-tier controllers/routes: GET /health (workers/form-handler/src/index.ts), POST /api/forms/:formType (workers/form-handler/src/index.ts), GET /api/admin/submissions (workers/form-handler/src/index.ts), GET /api/admin/submissions/:id (workers/form-handler/src/index.ts), PATCH /api/admin/submissions/:id (workers/form-handler/src/index.ts), GET /api/admin/forms (workers/form-handler/src/index.ts), POST /api/admin/forms (workers/form-handler/src/index.ts), GET /api/admin/stats (workers/form-handler/src/index.ts).
- **Business & Service Layer:** Encompasses 3 business/service module file(s) (src/lib/form-providers.ts, workers/form-handler/src/services/email.ts, workers/form-handler/src/services/google-forms.ts) enforcing domain validations, guard rules, and workflow orchestration across 24 use case(s).
- **Data & Persistence Layer:** Manages 4 persisted database table/entity/procedure object(s): admin_users [table], form_configs [table], form_submissions [table], rate_limits [table].
- **Security & Validation Posture:** Detected explicit role/authentication enforcement across 0 security pattern(s): no explicit annotation-based auth guards detected. Input validation and guard clauses are statically verified per endpoint before state mutation.
- **Container & Supply-Chain Posture:** Analyzed 0 Dockerfile(s) (0 build stage(s): 0 SHA-256 pinned, 0 unpinned) and 0 Docker Compose topology file(s). All container base images are cryptographically pinned.

---

## 2. Repository Snapshot & Integrity Summary
| Attribute | Value |
| :--- | :--- |
| **Repository** | `Route26` |
| **Git HEAD Commit** | `Non-Git Snapshot` |
| **Commit Timestamp (ISO)** | `Non-Git Snapshot` |
| **Graph Update Mode** | `FULL_INITIAL_BUILD` (Changed files: 60, Deleted: 0, Reused cached: 0) |
| **Affected Modules** | .claude, public, root, src, workers |
| **Overall Confidence Score** | **72.84%** |
| **Knowledge Graph Size** | 1132 nodes / 2046 edges |


### Module Inventory
| Module | Languages | Frameworks | Files |
| :--- | :--- | :--- | :---: |
| `.claude` | json | Config (JSON) | 1 |
| `public` | yaml | Standard | 2 |
| `root` | env, javascript, json, toml | Astro, Config (ENV), Config (JSON), Config (TOML) | 7 |
| `src` | json, tsx, typescript | Astro, Config (JSON), React/Next.js | 39 |
| `workers` | env, json, toml, typescript | Astro, Auth/Security (JWT/OTP/SMTP), Config (ENV), Config (JSON), Config (TOML), Zod Validation | 11 |

---

## 3. Deterministic Confidence Score Breakdown
| Level / Target | Overall | Code→KG Line Coverage (50%) | KG→Doc Translation (50%) | Lines Captured | Hierarchy Translated |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Repository (`Route26`)** | **72.84%** | 48.91% | 96.76% | 3162 / 6465 | 239 / 247 |
| Module: `.claude` | 50.0% | 100.0% | 0.0% | 9 / 9 | 0 / 0 |
| Module: `public` | 50.0% | 100.0% | 0.0% | 113 / 113 | 0 / 0 |
| Module: `root` | 42.49% | 84.98% | 0.0% | 232 / 273 | 0 / 0 |
| Module: `src` | 68.51% | 37.02% | 100.0% | 1612 / 4354 | 161 / 161 |
| Module: `workers` | 80.2% | 69.7% | 90.7% | 1196 / 1716 | 78 / 86 |

### Verification Warnings & Supply-Chain Findings
- **WARNING:** Only 1612/4354 lines (37.02%) were captured into the Knowledge Graph.

---

## 4. Knowledge Graph Hierarchy & 6-Layer Reverse Analysis
### Business, Data & Configuration Hierarchy (Captured from Knowledge Graph)
| Hierarchy Domain | Mapped Entities (Count) | Sample Mapped Nodes |
| :--- | :---: | :--- |
| **Business** | 56 | APIEndpoint: GET /api/admin/forms, APIEndpoint: GET /api/admin/stats, APIEndpoint: GET /api/admin/submissions, APIEndpoint: GET /api/admin/submissions/:id, APIEndpoint: GET /health, APIEndpoint: PATCH /api/admin/submissions/:id |
| **Data** | 4 | DatabaseEntity: admin_users, DatabaseEntity: form_configs, DatabaseEntity: form_submissions, DatabaseEntity: rate_limits |
| **Configuration** | 60 | ConfigKey: ADMIN_API_KEY, ConfigKey: ALLOWED_ORIGINS, ConfigKey: CUSTOM_FORM_API_KEY, ConfigKey: CUSTOM_FORM_ENDPOINT, ConfigKey: DATABASE_URL, ConfigKey: DEV |

### Architectural Layer Reverse-Analysis Matrix
| Architectural Layer | Mapped Components (Count) | Mapped Nodes |
| :--- | :---: | :--- |
| `Frontend` | 20 | File: astro.config.mjs, File: src/components/CampsSection.astro, File: src/components/Step1Destination.astro, File: src/components/Step2Dates.astro, File: src/components/Step3Travelers.astro, File: src/components/Step4Accommodation.astro |
| `Middle_Tier_API` | 9 | APIEndpoint: GET /api/admin/forms, APIEndpoint: GET /api/admin/stats, APIEndpoint: GET /api/admin/submissions, APIEndpoint: GET /api/admin/submissions/:id, APIEndpoint: GET /health, APIEndpoint: PATCH /api/admin/submissions/:id |
| `Business_Service` | 27 | BusinessUseCase: Get Api Admin Forms, BusinessUseCase: Get Api Admin Stats, BusinessUseCase: Get Api Admin Submissions, BusinessUseCase: Get Api Admin Submissions Id, BusinessUseCase: Get Health, BusinessUseCase: Patch Api Admin Submissions Id |
| `Data_Persistence` | 4 | DatabaseEntity: admin_users, DatabaseEntity: form_configs, DatabaseEntity: form_submissions, DatabaseEntity: rate_limits |
| `Enterprise_Messaging` | 0 | None |
| `Configuration_Infra` | 47 | ConfigKey: ADMIN_API_KEY, ConfigKey: ALLOWED_ORIGINS, ConfigKey: CUSTOM_FORM_API_KEY, ConfigKey: CUSTOM_FORM_ENDPOINT, ConfigKey: DATABASE_URL, ConfigKey: DEV |



### UML Use Case Diagram
```mermaid
flowchart LR
    subgraph System["Route26"]
        UC_001(["UC-001: UI Workflow: Camps Section"])
        UC_002(["UC-002: UI Workflow: Step1 Destination"])
        UC_003(["UC-003: UI Workflow: Step2 Dates"])
        UC_004(["UC-004: UI Workflow: Step3 Travelers"])
        UC_005(["UC-005: UI Workflow: Step4 Accommodation"])
        UC_006(["UC-006: UI Workflow: Step5 Details"])
        UC_007(["UC-007: UI Workflow: Step6 Lead Capture"])
        UC_008(["UC-008: UI Workflow: Theme Provider"])
        UC_009(["UC-009: UI Workflow: Travel Form"])
        UC_010(["UC-010: UI Workflow: Layout"])
        UC_011(["UC-011: UI Workflow: About"])
        UC_012(["UC-012: UI Workflow: Camp"])
        UC_013(["UC-013: UI Workflow: Contact"])
        UC_014(["UC-014: UI Workflow: Destinations"])
        UC_015(["UC-015: UI Workflow: Index"])
        UC_016(["UC-016: Get Health"])
        UC_017(["UC-017: Post Api Forms Form Type"])
        UC_018(["UC-018: Get Api Admin Submissions"])
        UC_019(["UC-019: Get Api Admin Submissions Id"])
        UC_020(["UC-020: Patch Api Admin Submissions Id"])
        UC_021(["UC-021: Get Api Admin Forms"])
        UC_022(["UC-022: Post Api Admin Forms"])
        UC_023(["UC-023: Get Api Admin Stats"])
        UC_024(["UC-024: Post Api Webhooks Google Forms"])
    end
    actor_End_User__Browser_["Actor: End User (Browser)"]
    actor_End_User__Browser_ --> UC_001
    actor_End_User__Browser_ --> UC_002
    actor_End_User__Browser_ --> UC_003
    actor_End_User__Browser_ --> UC_004
    actor_End_User__Browser_ --> UC_005
    actor_End_User__Browser_ --> UC_006
    actor_End_User__Browser_ --> UC_007
    actor_End_User__Browser_ --> UC_008
    actor_End_User__Browser_ --> UC_009
    actor_End_User__Browser_ --> UC_010
    actor_End_User__Browser_ --> UC_011
    actor_End_User__Browser_ --> UC_012
    actor_End_User__Browser_ --> UC_013
    actor_End_User__Browser_ --> UC_014
    actor_End_User__Browser_ --> UC_015
    actor_External_Client___System_Cal["Actor: External Client / System Caller"]
    actor_External_Client___System_Cal --> UC_016
    actor_External_Client___System_Cal --> UC_017
    actor_External_Client___System_Cal --> UC_018
    actor_External_Client___System_Cal --> UC_019
    actor_External_Client___System_Cal --> UC_020
    actor_External_Client___System_Cal --> UC_021
    actor_External_Client___System_Cal --> UC_022
    actor_External_Client___System_Cal --> UC_023
    actor_External_Client___System_Cal --> UC_024
```

### UML ER / Database Table Diagram
```mermaid
erDiagram
    ADMIN_USERS {
        string kind "table"
        string source "schema.ts"
    }
    FORM_CONFIGS {
        string kind "table"
        string source "schema.ts"
    }
    FORM_SUBMISSIONS {
        string kind "table"
        string source "schema.ts"
    }
    RATE_LIMITS {
        string kind "table"
        string source "schema.ts"
    }
```

### Entity Lifecycle State Diagram
```mermaid
stateDiagram-v2
    [*] --> Active
```


---

## 5. System Component Architecture
```mermaid
flowchart LR
    %% System Component Architecture (HLD)
    _claude[".claude<br/>(Config (JSON))"]
    public["public<br/>(yaml)"]
    root["root<br/>(Astro, Config (ENV))"]
    src["src<br/>(Astro, Config (JSON))"]
    workers["workers<br/>(Astro, Auth/Security (JWT/OTP/SMTP))"]
    admin_users[("admin_users")]
    workers -->|MAPS_TO_TABLE| admin_users
    form_configs[("form_configs")]
    workers -->|MAPS_TO_TABLE| form_configs
    form_submissions[("form_submissions")]
    workers -->|MAPS_TO_TABLE| form_submissions
    rate_limits[("rate_limits")]
    workers -->|MAPS_TO_TABLE| rate_limits
```

---

## 6. Container & Deployment Topology
```mermaid
flowchart TD
    %% Container & Deployment Topology
```

### Dockerfile & Base Image Inventory
| Dockerfile | Stage | Base Image | Pinned | Exposed Ports |
| :--- | :--- | :--- | :---: | :--- |

### Docker Compose Service Topology

---

## 7. End-to-End Business & Data Flow Walkthroughs
- **UC-001 (UI Workflow: Camps Section) [Translation Confidence: 75.61%]:** Triggered by `Frontend Component `CampsSection.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-002 (UI Workflow: Step1 Destination) [Translation Confidence: 72.36%]:** Triggered by `Frontend Component `Step1Destination.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-003 (UI Workflow: Step2 Dates) [Translation Confidence: 83.08%]:** Triggered by `Frontend Component `Step2Dates.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-004 (UI Workflow: Step3 Travelers) [Translation Confidence: 74.53%]:** Triggered by `Frontend Component `Step3Travelers.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-005 (UI Workflow: Step4 Accommodation) [Translation Confidence: 76.96%]:** Triggered by `Frontend Component `Step4Accommodation.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-006 (UI Workflow: Step5 Details) [Translation Confidence: 63.41%]:** Triggered by `Frontend Component `Step5Details.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-007 (UI Workflow: Step6 Lead Capture) [Translation Confidence: 56.59%]:** Triggered by `Frontend Component `Step6LeadCapture.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-008 (UI Workflow: Theme Provider) [Translation Confidence: 93.81%]:** Triggered by `Frontend Component `ThemeProvider.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-009 (UI Workflow: Travel Form) [Translation Confidence: 83.48%]:** Triggered by `Frontend Component `TravelForm.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-010 (UI Workflow: Layout) [Translation Confidence: 52.53%]:** Triggered by `Frontend Component `Layout.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-011 (UI Workflow: About) [Translation Confidence: 56.17%]:** Triggered by `Frontend Component `about.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-012 (UI Workflow: Camp) [Translation Confidence: 51.41%]:** Triggered by `Frontend Component `camp.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-013 (UI Workflow: Contact) [Translation Confidence: 57.3%]:** Triggered by `Frontend Component `contact.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-014 (UI Workflow: Destinations) [Translation Confidence: 61.11%]:** Triggered by `Frontend Component `destinations.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-015 (UI Workflow: Index) [Translation Confidence: 52.45%]:** Triggered by `Frontend Component `index.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-016 (Get Health) [Translation Confidence: 90.44%]:** Triggered by `GET /health` from External Client / System Caller, execution flows through `workers`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-017 (Post Api Forms Form Type) [Translation Confidence: 90.44%]:** Triggered by `POST /api/forms/:formType` from External Client / System Caller, execution flows through `workers`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `db
    .insert` in `post_api_forms_formType`.
- **UC-018 (Get Api Admin Submissions) [Translation Confidence: 90.44%]:** Triggered by `GET /api/admin/submissions` from External Client / System Caller, execution flows through `workers`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `db.insert` in `initializeDatabase`.
- **UC-019 (Get Api Admin Submissions Id) [Translation Confidence: 90.44%]:** Triggered by `GET /api/admin/submissions/:id` from External Client / System Caller, execution flows through `workers`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `db.insert` in `initializeDatabase`.
- **UC-020 (Patch Api Admin Submissions Id) [Translation Confidence: 90.44%]:** Triggered by `PATCH /api/admin/submissions/:id` from External Client / System Caller, execution flows through `workers`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `db
    .update` in `patch_api_admin_submissions_id`.
- **UC-021 (Get Api Admin Forms) [Translation Confidence: 90.44%]:** Triggered by `GET /api/admin/forms` from External Client / System Caller, execution flows through `workers`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `db.insert` in `initializeDatabase`.
- **UC-022 (Post Api Admin Forms) [Translation Confidence: 90.44%]:** Triggered by `POST /api/admin/forms` from External Client / System Caller, execution flows through `workers`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `db
    .insert` in `post_api_admin_forms`.
- **UC-023 (Get Api Admin Stats) [Translation Confidence: 90.44%]:** Triggered by `GET /api/admin/stats` from External Client / System Caller, execution flows through `workers`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `db.insert` in `initializeDatabase`.
- **UC-024 (Post Api Webhooks Google Forms) [Translation Confidence: 90.44%]:** Triggered by `POST /api/webhooks/google-forms` from External Client / System Caller, execution flows through `workers`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `db
      .update` in `post_api_webhooks_google_forms`.

### Business Use-Case Catalog
| ID | Use Case | Module | Trigger | Actors | Confidence |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `UC-001` | UI Workflow: Camps Section | `src` | `Frontend Component `CampsSection.astro`` | End User (Browser) | 75.61% |
| `UC-002` | UI Workflow: Step1 Destination | `src` | `Frontend Component `Step1Destination.astro`` | End User (Browser) | 72.36% |
| `UC-003` | UI Workflow: Step2 Dates | `src` | `Frontend Component `Step2Dates.astro`` | End User (Browser) | 83.08% |
| `UC-004` | UI Workflow: Step3 Travelers | `src` | `Frontend Component `Step3Travelers.astro`` | End User (Browser) | 74.53% |
| `UC-005` | UI Workflow: Step4 Accommodation | `src` | `Frontend Component `Step4Accommodation.astro`` | End User (Browser) | 76.96% |
| `UC-006` | UI Workflow: Step5 Details | `src` | `Frontend Component `Step5Details.astro`` | End User (Browser) | 63.41% |
| `UC-007` | UI Workflow: Step6 Lead Capture | `src` | `Frontend Component `Step6LeadCapture.astro`` | End User (Browser) | 56.59% |
| `UC-008` | UI Workflow: Theme Provider | `src` | `Frontend Component `ThemeProvider.astro`` | End User (Browser) | 93.81% |
| `UC-009` | UI Workflow: Travel Form | `src` | `Frontend Component `TravelForm.astro`` | End User (Browser) | 83.48% |
| `UC-010` | UI Workflow: Layout | `src` | `Frontend Component `Layout.astro`` | End User (Browser) | 52.53% |
| `UC-011` | UI Workflow: About | `src` | `Frontend Component `about.astro`` | End User (Browser) | 56.17% |
| `UC-012` | UI Workflow: Camp | `src` | `Frontend Component `camp.astro`` | End User (Browser) | 51.41% |
| `UC-013` | UI Workflow: Contact | `src` | `Frontend Component `contact.astro`` | End User (Browser) | 57.3% |
| `UC-014` | UI Workflow: Destinations | `src` | `Frontend Component `destinations.astro`` | End User (Browser) | 61.11% |
| `UC-015` | UI Workflow: Index | `src` | `Frontend Component `index.astro`` | End User (Browser) | 52.45% |
| `UC-016` | Get Health | `workers` | `GET /health` | External Client / System Caller | 90.44% |
| `UC-017` | Post Api Forms Form Type | `workers` | `POST /api/forms/:formType` | External Client / System Caller | 90.44% |
| `UC-018` | Get Api Admin Submissions | `workers` | `GET /api/admin/submissions` | External Client / System Caller | 90.44% |
| `UC-019` | Get Api Admin Submissions Id | `workers` | `GET /api/admin/submissions/:id` | External Client / System Caller | 90.44% |
| `UC-020` | Patch Api Admin Submissions Id | `workers` | `PATCH /api/admin/submissions/:id` | External Client / System Caller | 90.44% |
| `UC-021` | Get Api Admin Forms | `workers` | `GET /api/admin/forms` | External Client / System Caller | 90.44% |
| `UC-022` | Post Api Admin Forms | `workers` | `POST /api/admin/forms` | External Client / System Caller | 90.44% |
| `UC-023` | Get Api Admin Stats | `workers` | `GET /api/admin/stats` | External Client / System Caller | 90.44% |
| `UC-024` | Post Api Webhooks Google Forms | `workers` | `POST /api/webhooks/google-forms` | External Client / System Caller | 90.44% |

---

## 8. Appendix — Managed Service Onboarding Metrics
### Top PageRank Centrality Nodes
| Node ID | PageRank Score |
| :--- | :---: |
| `hierarchy:Configuration` | 0.01152 |
| `layer:Configuration_Infra` | 0.00757 |
| `fn:ref:onChange` | 0.00674 |
| `hierarchy:Business` | 0.00569 |
| `layer:Business_Service` | 0.00389 |
| `class:ref:AstroProps` | 0.00297 |
| `stmt:src/components/TravelForm.astro:submitForm:378:20` | 0.00237 |
| `stmt:src/components/TravelForm.astro:submitForm:379:21` | 0.00237 |
| `stmt:src/components/TravelForm.astro:submitForm:380:22` | 0.00237 |
| `stmt:src/components/TravelForm.astro:submitForm:381:23` | 0.00237 |
| `stmt:src/components/TravelForm.astro:submitForm:382:24` | 0.00237 |
| `stmt:src/components/TravelForm.astro:submitForm:383:25` | 0.00237 |
| `stmt:src/components/TravelForm.astro:submitForm:384:26` | 0.00237 |
| `stmt:src/components/TravelForm.astro:submitForm:387:27` | 0.00237 |
| `stmt:src/components/TravelForm.astro:submitForm:377:19` | 0.00233 |

### Module Blast Radius & Average Complexity
| Module | Blast Radius (Nodes) | Avg Max Cyclomatic Complexity |
| :--- | :---: | :---: |
| `.claude` | 3 | 1.0 |
| `public` | 4 | 1.0 |
| `root` | 17 | 1.0 |
| `src` | 638 | 1.77 |
| `workers` | 484 | 5.91 |
