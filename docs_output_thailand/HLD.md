# High-Level Design (HLD): ThailandHolidays_Codex

## 1. Executive System Overview, Business Purpose & Layer Architecture
Personalized private experiential journeys, destination guides, Strangers Camp retreats, and a role-based Admin Console built with Astro 7 (SSR), Node.js, and SQLite (WAL mode). ├── src/ Static reverse-analysis of `ThailandHolidays_Codex` reveals a business domain centered on advisors, currency_rates, destinations, guides, idx_currency_rates_active, idx_currency_rates_code, idx_destinations_country, idx_destinations_featured, delivering capabilities including: UI Workflow: Destination Card, UI Workflow: Destination Grid, UI Workflow: Header, UI Workflow: Journey Wizard, UI Workflow: Reviews Section, UI Workflow: Themed Tours Section, UI Workflow: Travel Advisor Section, UI Workflow: Trust Grid, UI Workflow: Tours, UI Workflow: Admin Layout.

The `ThailandHolidays_Codex` repository is a polyglot, containerized enterprise system comprising 4 logical service module(s) across 138 analyzed file(s) using bash, docker_compose, dockerfile, env, javascript, json, python, sql, tsx, typescript. It leverages Astro, Auth/Security (JWT/OTP/SMTP), Config (ENV), Config (JSON), Docker, Docker Compose, React/Next.js, SQLite (better-sqlite3), Zod Validation to implement 93 deterministic business use case(s), exposing 51 HTTP API endpoint(s), 0 asynchronous messaging channel(s), and 48 persisted database entity/table definition(s). The codebase snapshot is cryptographically attested by Master SHA-256 `78ab2cde715d0500d55d6a072f4e27ff6805449530688bc8445cd38f1f9deeee`.

- **Architectural Style:** Modular Containerized Service Architecture
- **UI / Presentation Layer (Frontend):** Comprises 55 UI component/page file(s) (astro.config.mjs, src/components/CareModel.astro, src/components/DestinationCard.astro, src/components/DestinationGrid.astro, src/components/FloatingWhatsApp.astro, src/components/Footer.astro, src/components/Header.astro, src/components/Hero.astro), rendering user interfaces and dispatching requests to middle-tier APIs.
- **Middle Tier & API Layer:** Exposes 51 HTTP endpoint(s) across middle-tier controllers/routes: GET /api/admin/content (src/pages/api/admin/content.ts), POST /api/admin/content (src/pages/api/admin/content.ts), GET /api/admin/currencies/index (src/pages/api/admin/currencies/index.ts), POST /api/admin/currencies/index (src/pages/api/admin/currencies/index.ts), PUT /api/admin/currencies/index (src/pages/api/admin/currencies/index.ts), DELETE /api/admin/currencies/index (src/pages/api/admin/currencies/index.ts), GET /api/admin/designers (src/pages/api/admin/designers.ts), POST /api/admin/designers (src/pages/api/admin/designers.ts).
- **Business & Service Layer:** Encompasses 14 business/service module file(s) (src/lib/auth.ts, src/lib/cms-db.ts, src/lib/content.ts, src/lib/currency.ts, src/lib/db.ts, src/lib/designers.ts, src/lib/mailer.ts, src/lib/rate-limit.ts) enforcing domain validations, guard rules, and workflow orchestration across 93 use case(s).
- **Data & Persistence Layer:** Manages 38 persisted database table/entity/procedure object(s): advisors [table], currency_rates [table], destinations [table], guides [table], idx_currency_rates_active [index], idx_currency_rates_code [index], idx_destinations_country [index], idx_destinations_featured [index], idx_destinations_region [index], idx_guides_published [index].
- **Security & Validation Posture:** Detected explicit role/authentication enforcement across 0 security pattern(s): no explicit annotation-based auth guards detected. Input validation and guard clauses are statically verified per endpoint before state mutation.
- **Container & Supply-Chain Posture:** Analyzed 1 Dockerfile(s) (2 build stage(s): 0 SHA-256 pinned, 2 unpinned) and 1 Docker Compose topology file(s). Detected 2 supply-chain pinning risk(s) requiring `@sha256:` digest remediation.

---

## 2. Repository Snapshot & Integrity Summary
| Attribute | Value |
| :--- | :--- |
| **Repository** | `ThailandHolidays_Codex` |
| **Git HEAD Commit** | `949cf593517648741adc150670a06f44b700d11b` |
| **Commit Timestamp (ISO)** | `2026-11-30T00:08:38+05:30` |
| **Graph Update Mode** | `FULL_INITIAL_BUILD` (Changed files: 138, Deleted: 0, Reused cached: 0) |
| **Affected Modules** | root, schema, scripts, src |
| **Overall Confidence Score** | **65.98%** |
| **Knowledge Graph Size** | 9910 nodes / 20129 edges |

### Commit Sequence Lineage (Checked-Out Repository)
| Seq | Commit SHA | Commit Timestamp | Author | Subject | Changed Files |
| :---: | :--- | :--- | :--- | :--- | :--- |
| #1 | `e6ff1a715593` | `2026-11-22T14:29:52+05:30` | Prabhukumar Devaraja | feat: Route26 Holidays production release with hardened security & responsive UX | .env.example, .gitignore, Caddyfile, Dockerfile, astro.config.mjs _(+280 more)_ |
| #2 | `be2e8a4abc32` | `2026-11-22T16:18:43+05:30` | Prabhukumar Devaraja | feat: make ADMIN_EMAIL dynamic for personal Gmail and enhance admin login lookup | scripts/reset-admin.js, scripts/seed.js, src/pages/api/auth/login.ts |
| #3 | `e4a6590715d2` | `2026-11-22T17:06:40+05:30` | Prabhukumar Devaraja | fix(docker): upgrade Node to 22-alpine (>=22.23.4) and copy lockfile for Astro compatibility | Dockerfile, docker-compose.yml |
| #4 | `77bd21cffc5c` | `2026-11-22T17:25:06+05:30` | Prabhukumar Devaraja | fix: include src/data/ and scope database ignore to root /data/ | .gitignore, src/data/default-content.json, src/data/destinations.ts, src/data/tours.ts |
| #5 | `6d63354974f5` | `2026-11-22T17:47:56+05:30` | Prabhukumar Devaraja | fix(docker): copy scripts directory to runtime container image | Dockerfile |
| #6 | `9990e03d9c84` | `2026-11-22T17:55:37+05:30` | Prabhukumar Devaraja | fix(seed): provide default values for named SQLite parameters in destination insertion | scripts/seed.js |
| #7 | `d1cf87777c7d` | `2026-11-22T18:02:30+05:30` | Prabhukumar Devaraja | fix(docker): copy src/data to runtime image and add robust path resolution in seed.js | Dockerfile, scripts/seed.js |
| #8 | `c564fbc328af` | `2026-11-22T18:13:11+05:30` | Prabhukumar Devaraja | feat(health): add /health and /api/health endpoint for Docker and Caddy healthchecks | src/pages/api/health.ts, src/pages/health.ts |
| #9 | `2318f778261e` | `2026-11-22T21:22:43+05:30` | Prabhukumar Devaraja | fix(persistence): add images volume mount, full 151 site content keys, and comprehensive db seed | docker-compose.yml, scripts/seed.js, src/data/default-content.json |
| #10 | `cd84239b8721` | `2026-11-22T22:36:33+05:30` | Prabhukumar Devaraja | fix(branding): replace placeholder credentials with authentic Route26 Holidays Indian licenses, address, and contacts | scripts/seed.js, src/components/Footer.astro, src/components/Header.astro, src/components/Hero.astro, src/data/default-content.json _(+3 more)_ |
| #11 | `4fdae7949ed8` | `2026-11-22T22:54:54+05:30` | Prabhukumar Devaraja | fix(tours): restore uploaded images, protect tour media persistence in seed, and support relative image paths in admin | scripts/seed.js, src/pages/admin/tours.astro, src/pages/admin/tours/edit.astro, src/pages/index.astro, src/pages/tours/[slug].astro _(+1 more)_ |
| #12 | `cded39cead38` | `2026-11-23T00:17:52+05:30` | Prabhukumar Devaraja | feat(content): add per-page care model & specialist toggles, travel item price controllers, and header currency toggle | schema/schema.sql, scripts/seed.js, src/components/DestinationCard.astro, src/components/Header.astro, src/data/default-content.json _(+21 more)_ |
| #13 | `930cf16f2071` | `2026-11-23T01:17:19+05:30` | Prabhukumar Devaraja | fix(cms): fix Care Model & Specialist toggles for Signature Journeys and add dynamic SSR prerender false across public pages | src/lib/content.ts, src/pages/about-us.astro, src/pages/admin/content.astro, src/pages/contact.astro, src/pages/destinations/index.astro _(+6 more)_ |
| #14 | `fc8894a967ff` | `2026-11-23T01:27:01+05:30` | Prabhukumar Devaraja | feat(data): track and commit SQLite master database (route26.db) and all images for full data persistence | .gitignore, data/route26.db |
| #15 | `198f2bc06a48` | `2026-11-23T07:53:01+05:30` | Prabhukumar Devaraja | feat(tooling): add sync-prod-data.js utility for safe bidirectional data merging between GCP and local | scripts/sync-prod-data.js |
| #16 | `4e0ee53bbecd` | `2026-11-23T08:02:39+05:30` | Prabhukumar Devaraja | fix(deploy): map port 4321 to host in docker-compose for direct access and health checks | docker-compose.yml |
| #17 | `5a0844e6aac1` | `2026-11-23T08:14:07+05:30` | Prabhukumar Devaraja | fix(sync): dynamically match table columns during database merge | scripts/sync-prod-data.js |
| #18 | `44947d86061f` | `2026-11-23T08:52:32+05:30` | Prabhukumar Devaraja | fix(sync): add pre-merge integrity check and helpful diagnostics for malformed db | scripts/sync-prod-data.js |
| #19 | `5c7a9b297621` | `2026-11-25T11:28:09+05:30` | Prabhukumar Devaraja | feat(ui): permanently seed responsive hero layout, artwork, and site content | data/route26.db, public/images/hero-banner.jpg, public/images/hero-banner.webp, public/images/hero/hero-desktop.jpg, public/images/hero/hero-desktop.webp _(+10 more)_ |
| #20 | `ea87a2d36e9a` | `2026-11-25T11:42:30+05:30` | Prabhukumar Devaraja | fix(hero): remove duplicate Tamil Nadu badge on mobile when tilted horizontally | src/components/Hero.astro |
| #21 | `5889ad8dc216` | `2026-11-25T12:18:41+05:30` | Prabhukumar Devaraja | chore(db): seed and persist latest master database state | data/route26.db |
| #22 | `bb00938471a4` | `2026-11-25T12:34:00+05:30` | Prabhukumar Devaraja | fix(auth): reset super admin credentials, reopen live db handle, and allow seamless dashboard access | data/route26.db, src/middleware.ts, src/pages/admin/setup-2fa.astro, src/pages/api/auth/login.ts |
| #23 | `3089c1f3218a` | `2026-11-25T13:28:11+05:30` | Prabhukumar Devaraja | feat(about): add Founder & Chairman statement and Executive Leadership sections with 100% Super Admin CMS controls | data/route26.db, public/images/team/founder.jpg, public/images/team/founder.webp, scripts/capture-about-us.mjs, src/data/default-content.json _(+3 more)_ |
| #24 | `22281984050d` | `2026-11-25T13:44:06+05:30` | Prabhukumar Devaraja | refactor(about): relocate team details into 4 blocks directly below Founder photo and remove standalone curators block | scripts/capture-about-us.mjs, src/data/default-content.json, src/lib/content.ts, src/pages/about-us.astro, src/pages/admin/content.astro |
| #25 | `718cbcce8013` | `2026-11-25T13:59:55+05:30` | Prabhukumar Devaraja | feat(about): separate Chairman/Team and floating Founder Vision blocks, add Sathish, remove credential pills | data/route26.db, scripts/capture-about-us.mjs, src/data/default-content.json, src/lib/content.ts, src/pages/about-us.astro _(+1 more)_ |
| #26 | `654d98571d96` | `2026-11-25T14:39:07+05:30` | Prabhukumar Devaraja | Update Founder & Chairman name to AADHARSH S and replace designer card with Quick Connect WhatsApp card | scripts/capture-verification.mjs, src/components/JourneyWizard.astro, src/data/default-content.json, src/lib/content.ts, src/pages/about-us.astro _(+1 more)_ |
| #27 | `3a83afd90640` | `2026-11-25T15:02:24+05:30` | Prabhukumar Devaraja | Remove Quick Connect WhatsApp card from JourneyWizard across all pages | scripts/capture-verification.mjs, src/components/JourneyWizard.astro |
| #28 | `387a649f368b` | `2026-11-25T15:16:44+05:30` | Prabhukumar Devaraja | Update Journey Planner description to refined copy across db, defaults, and components | src/components/JourneyWizard.astro, src/data/default-content.json, src/lib/content.ts |
| #29 | `aee7e341578e` | `2026-11-25T15:45:09+05:30` | Prabhukumar Devaraja | Replace Journey description with 2-paragraph text inside dedicated block across all views | scripts/capture-verification.mjs, src/components/JourneyWizard.astro, src/data/default-content.json, src/lib/content.ts |
| #30 | `90622eadd562` | `2026-11-25T16:04:00+05:30` | Prabhukumar Devaraja | Include COMPLIMENTARY CONSULTATION and Custom Trip Designer in themed card block | src/components/JourneyWizard.astro |
| #31 | `a8218656101c` | `2026-11-25T16:35:04+05:30` | Prabhukumar Devaraja | Add Admin toggles to switch off About Us hero banner and 4 metric blocks with full-width text expansion | scripts/verify-about-toggles.mjs, src/data/default-content.json, src/lib/content.ts, src/pages/about-us.astro, src/pages/admin/content.astro |
| #32 | `316f33b9e14e` | `2026-11-25T17:26:28+05:30` | Prabhukumar Devaraja | Fix 2FA input formatting, add Skip & Reset 2FA options, and reset admin 2FA state | scripts/verify-2fa-fix.mjs, src/pages/admin/setup-2fa.astro, src/pages/admin/verify-2fa.astro, src/pages/api/admin/setup-2fa.ts, src/pages/api/auth/login.ts _(+1 more)_ |
| #33 | `be953b1f368e` | `2026-11-25T17:53:32+05:30` | Prabhukumar Devaraja | Replace founder chairman image and add Admin toggle to switch off Hero tourism approved operator badge | public/images/team/founder.jpg, public/images/team/founder.webp, src/components/Hero.astro, src/data/default-content.json, src/lib/content.ts _(+1 more)_ |
| #34 | `aba50bc58a82` | `2026-11-25T18:17:04+05:30` | Prabhukumar Devaraja | Update contact phone and WhatsApp number to +91 80569 24529 and contact email to helloroute26@gmail.com with context-specific link formatting | scripts/seed.js, src/components/FloatingWhatsApp.astro, src/components/Footer.astro, src/components/Header.astro, src/data/default-content.json _(+8 more)_ |
| #35 | `2b5485a02c8b` | `2026-11-25T18:27:24+05:30` | Prabhukumar Devaraja | Update India Office location address to ROUTE26 HOLIDAYS;KOVAI TECH PARK,KALAPATTY,641014,COIMBATORE,TAMILNADU | src/data/default-content.json, src/lib/content.ts, src/pages/admin/content.astro, src/pages/contact.astro |
| #36 | `318bca731c9b` | `2026-11-25T18:44:41+05:30` | Prabhukumar Devaraja | Add Admin toggle control for India Head Office tourism approved license accreditation on Contact page | src/data/default-content.json, src/lib/content.ts, src/pages/admin/content.astro, src/pages/contact.astro |
| #37 | `26d4db38ec8e` | `2026-11-25T19:19:15+05:30` | Prabhukumar Devaraja | Harden application security: account lockout, production JWT enforcement, security headers, file upload restrictions, Caddy/Docker www configuration, and SQLite sync CLI | Caddyfile, astro.config.mjs, data/route26.db, docker-compose.yml, scripts/db-sync.sh _(+4 more)_ |
| #38 | `5f66f060fb6b` | `2026-11-25T19:42:29+05:30` | Prabhukumar Devaraja | feat(sync): add image assets sync to db-sync.sh CLI | scripts/db-sync.sh |
| #39 | `c89a33f8d4b1` | `2026-11-25T20:12:16+05:30` | Prabhukumar Devaraja | feat(ui): implement Section 3 bespoke luxury design system and eliminate AI tropes | src/components/DestinationGrid.astro, src/components/Footer.astro, src/components/Header.astro, src/components/Hero.astro, src/components/Icon.astro _(+15 more)_ |
| #40 | `1cde08b4bba8` | `2026-11-25T20:52:33+05:30` | Prabhukumar Devaraja | test(sync): add comprehensive e2e dev-prod sync simulation test suite | scripts/sync-prod-data.js, scripts/test-sync-simulation.js |
| #41 | `ed789ccd980b` | `2026-11-28T03:06:28+05:30` | Prabhukumar Devaraja | feat(email,security): add SMTP mailer with logo, rate limiting, honeypot, and 404 page | .env.example, docker-compose.yml, package-lock.json, package.json, scripts/convert-manual-to-pdf.js _(+21 more)_ |
| #42 | `a0b913294783` | `2026-11-28T14:50:36+05:30` | Prabhukumar Devaraja | feat: admin redesign, privacy policy & legal awareness, retention & sqlite maintenance | scripts/generate-admin-360-pdf.js, scripts/generate-release-report-pdf.js, scripts/generate-retention-docs.js, scripts/run-retention-maintenance.js, scripts/test-admin-360-regression.js _(+34 more)_ |
| #43 | `e8bda928e5ba` | `2026-11-29T23:36:39+05:30` | Prabhukumar Devaraja | chore(release): add retention-core.mjs runtime, release summary PDF, and latest local state | data/route26.db, evidence/01_homepage_desktop.png, evidence/02_homepage_mobile_drawer.png, evidence/03_destination_filter_grid.png, evidence/04_tour_detail_itinerary.png _(+83 more)_ |
| #44 | `949cf5935176` | `2026-11-30T00:08:38+05:30` | Prabhukumar Devaraja | docs: add README, ARCHITECTURE, and 360-degree Admin Operations User Manual | ARCHITECTURE.md, README.md, reports/Route26_Holidays_Admin_Operations_User_Manual.pdf, scripts/generate-admin-user-manual-pdf.js |

### Module Inventory
| Module | Languages | Frameworks | Files |
| :--- | :--- | :--- | :---: |
| `root` | docker_compose, dockerfile, env, javascript, json, python | Astro, Config (ENV), Config (JSON), Docker, Docker Compose | 8 |
| `schema` | sql | Standard | 1 |
| `scripts` | bash, javascript | Astro, Auth/Security (JWT/OTP/SMTP), React/Next.js, SQLite (better-sqlite3) | 35 |
| `src` | json, tsx, typescript | Astro, Auth/Security (JWT/OTP/SMTP), Config (JSON), SQLite (better-sqlite3), Zod Validation | 94 |

---

## 3. Deterministic Confidence Score Breakdown
| Level / Target | Overall | Code→KG Line Coverage (50%) | KG→Doc Translation (50%) | Lines Captured | Hierarchy Translated |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Repository (`ThailandHolidays_Codex`)** | **65.98%** | 32.48% | 99.48% | 23348 / 71889 | 1525 / 1533 |
| Module: `root` | 90.84% | 81.68% | 100.0% | 553 / 677 | 15 / 15 |
| Module: `schema` | 90.9% | 81.79% | 100.0% | 292 / 357 | 50 / 50 |
| Module: `scripts` | 65.75% | 34.43% | 97.07% | 3966 / 11518 | 265 / 273 |
| Module: `src` | 65.62% | 31.24% | 100.0% | 18537 / 59337 | 1195 / 1195 |

### Verification Warnings & Supply-Chain Findings
- **WARNING:** Only 18537/59337 lines (31.24%) were captured into the Knowledge Graph.
- **WARNING:** Only 3966/11518 lines (34.43%) were captured into the Knowledge Graph.

---

## 4. Knowledge Graph Hierarchy & 6-Layer Reverse Analysis
### Business, Data & Configuration Hierarchy (Captured from Knowledge Graph)
| Hierarchy Domain | Mapped Entities (Count) | Sample Mapped Nodes |
| :--- | :---: | :--- |
| **Business** | 233 | APIEndpoint: DELETE /api/admin/currencies/index, APIEndpoint: DELETE /api/admin/designers, APIEndpoint: DELETE /api/admin/destinations, APIEndpoint: DELETE /api/admin/reviews, APIEndpoint: DELETE /api/admin/strangers-camp/index, APIEndpoint: DELETE /api/admin/themes |
| **Data** | 53 | DatabaseEntity: advisors, DatabaseEntity: currency_rates, DatabaseEntity: destinations, DatabaseEntity: guides, DatabaseEntity: inquiries, DatabaseEntity: inquiries_v2 |
| **Configuration** | 44 | ConfigKey: ADMIN_EMAIL, ConfigKey: ADMIN_PASSWORD, ConfigKey: ARTIFACT_DIR, ConfigKey: DATABASE_PATH, ConfigKey: DEV, ConfigKey: EMAIL_HOURLY_CAP |

### Architectural Layer Reverse-Analysis Matrix
| Architectural Layer | Mapped Components (Count) | Mapped Nodes |
| :--- | :---: | :--- |
| `Frontend` | 55 | File: astro.config.mjs, File: src/components/CareModel.astro, File: src/components/DestinationCard.astro, File: src/components/DestinationGrid.astro, File: src/components/FloatingWhatsApp.astro, File: src/components/Footer.astro |
| `Middle_Tier_API` | 51 | APIEndpoint: DELETE /api/admin/currencies/index, APIEndpoint: DELETE /api/admin/designers, APIEndpoint: DELETE /api/admin/destinations, APIEndpoint: DELETE /api/admin/reviews, APIEndpoint: DELETE /api/admin/strangers-camp/index, APIEndpoint: DELETE /api/admin/themes |
| `Business_Service` | 100 | BusinessUseCase: Container Runtime: Root, BusinessUseCase: Create / Submit Admin Content, BusinessUseCase: Create / Submit Admin Currencies, BusinessUseCase: Create / Submit Admin Designers, BusinessUseCase: Create / Submit Admin Destinations, BusinessUseCase: Create / Submit Admin Retention |
| `Data_Persistence` | 53 | DatabaseEntity: advisors, DatabaseEntity: currency_rates, DatabaseEntity: destinations, DatabaseEntity: guides, DatabaseEntity: inquiries, DatabaseEntity: inquiries_v2 |
| `Enterprise_Messaging` | 0 | None |
| `Configuration_Infra` | 26 | ConfigKey: ADMIN_EMAIL, ConfigKey: ADMIN_PASSWORD, ConfigKey: ARTIFACT_DIR, ConfigKey: DATABASE_PATH, ConfigKey: DEV, ConfigKey: EMAIL_HOURLY_CAP |


### Lifted Business Rules & Decision Tables (Grouped by Module)
#### Module: `scripts` (6 rule(s))
| Rule ID | Type | Business Rule (Plain English) | Source |
| :--- | :--- | :--- | :--- |
| `BR-001` | threshold | Reject request when loginData.redirect !== '/admin/force-password-reset?first_login=1' — Error: "Expected redirect to /admin/force-password-reset?first_login=1". | `scripts/verify-password-expiry-2fa.mjs:37` |
| `BR-002` | threshold | Reject request when dashRes.status !== 302 || !dashRes.headers.get('location')?.includes('/admin/force-password-reset') — Error: "Middleware failed to intercept unreset user navigating to dashboard". | `scripts/verify-password-expiry-2fa.mjs:52` |
| `BR-003` | threshold | Reject request when !changeData.requires_2fa_setup || changeData.next_url !== '/admin/setup-2fa?mandatory=1' — Error: "Expected change password to require 2FA next". | `scripts/verify-password-expiry-2fa.mjs:148` |
| `BR-004` | threshold | Reject request when badChangeRes.status !== 400 || !badChangeData.error — Error: "Self password change should reject incorrect current password". | `scripts/verify-phase5.mjs:44` |
| `BR-005` | threshold | Reject request when sadUsersRes.status !== 302 || !sadUsersRes.headers.get('location')?.includes('forbidden=1') — Error: "Site Admin should be redirected from /admin/users". | `scripts/verify-rbac-redesign.mjs:69` |
| `BR-006` | threshold | Reject request when smContentRes.status !== 302 || !smContentRes.headers.get('location')?.includes('forbidden=1') — Error: "Site Manager should be redirected from /admin/content". | `scripts/verify-rbac-redesign.mjs:87` |
#### Module: `src` (21 rule(s))
| Rule ID | Type | Business Rule (Plain English) | Source |
| :--- | :--- | :--- | :--- |
| `BR-007` | threshold | Reject request when secret.includes('route26_default_secure_jwt_secret') — Error: "SECURITY ERROR: Default placeholder JWT_SECRET cannot be used in production. Please configure a unique, cryptographically secure JWT_SECRET.". | `src/lib/auth.ts:213` |
| `BR-008` | validation | Reject request when code.trim().toUpperCase() === 'INR' — Error: "Cannot delete base currency". | `src/lib/currency.ts:363` |
| `BR-009` | validation | Reject request when existing?.is_base — Error: "Cannot delete base currency". | `src/lib/currency.ts:370` |
| `BR-010` | validation | Reject request when !name — Error: "Designer Name is required.". | `src/lib/designers.ts:370` |
| `BR-011` | validation | Reject request when !inserted — Error: "Failed to retrieve newly created designer.". | `src/lib/designers.ts:447` |
| `BR-012` | validation | Reject request when !name — Error: "Designer Name cannot be empty.". | `src/lib/designers.ts:463` |
| `BR-013` | validation | Reject request when !updated — Error: "Failed to retrieve updated designer.". | `src/lib/designers.ts:548` |
| `BR-014` | validation | Reject request when !sessionCookie — Error: "/admin/login". | `src/middleware.ts:12` |
| `BR-015` | validation | Reject request when !payload — Error: "/admin/login". | `src/middleware.ts:16` |
| `BR-016` | validation | Reject request when pathname === '/admin/force-password-reset' — Error: "/admin/dashboard". | `src/middleware.ts:167` |
| `BR-017` | validation | Reject request when !admin — Error: "/admin/login". | `src/pages/admin/currencies.astro:9` |
| `BR-018` | validation | Reject request when adminRole !== 'super_admin' — Error: "/admin/dashboard?forbidden=1". | `src/pages/admin/currencies.astro:14` |
| `BR-019` | validation | Reject request when !admin — Error: "/admin/login". | `src/pages/admin/designers.astro:8` |
| `BR-020` | validation | Reject request when !sessionCookie — Error: "/admin/login". | `src/pages/admin/force-password-reset.astro:6` |
| `BR-021` | validation | Reject request when !admin — Error: "/admin/login". | `src/pages/admin/reviews.astro:10` |
| `BR-022` | validation | Reject request when !admin — Error: "/admin/login". | `src/pages/admin/strangers-camp-leads.astro:7` |
| `BR-023` | validation | Reject request when !admin — Error: "/admin/login". | `src/pages/admin/strangers-camp.astro:7` |
| `BR-024` | validation | Reject request when effectiveRole !== 'super_admin' — Error: "/admin/dashboard?forbidden=1". | `src/pages/admin/users.astro:12` |
| `BR-025` | validation | Reject request when !preAuthCookie — Error: "/admin/login". | `src/pages/admin/verify-2fa.astro:6` |
| `BR-026` | validation | Reject request when !imagePath — Error: "Image not found". | `src/pages/images/[...path].ts:21` |
| `BR-027` | validation | Reject request when !camp — Error: "/strangers-camp". | `src/pages/strangers-camp/[slug].astro:17` |

### UML Use Case Diagram
```mermaid
flowchart LR
    subgraph System["ThailandHolidays_Codex"]
        UC_001(["UC-001: UI Workflow: Destination Card"])
        UC_002(["UC-002: UI Workflow: Destination Grid"])
        UC_003(["UC-003: UI Workflow: Header"])
        UC_004(["UC-004: UI Workflow: Journey Wizard"])
        UC_005(["UC-005: UI Workflow: Reviews Section"])
        UC_006(["UC-006: UI Workflow: Themed Tours Section"])
        UC_007(["UC-007: UI Workflow: Travel Advisor Section"])
        UC_008(["UC-008: UI Workflow: Trust Grid"])
        UC_009(["UC-009: UI Workflow: Tours"])
        UC_010(["UC-010: UI Workflow: Admin Layout"])
        UC_011(["UC-011: UI Workflow: Middleware"])
        UC_012(["UC-012: UI Workflow: About Us"])
        UC_013(["UC-013: UI Workflow: Content"])
        UC_014(["UC-014: UI Workflow: Currencies"])
        UC_015(["UC-015: UI Workflow: Dashboard"])
        UC_016(["UC-016: UI Workflow: Designers"])
        UC_017(["UC-017: UI Workflow: Edit"])
        UC_018(["UC-018: UI Workflow: Destinations"])
        UC_019(["UC-019: UI Workflow: Force Password Reset"])
        UC_020(["UC-020: UI Workflow: Login"])
        UC_021(["UC-021: UI Workflow: Reviews"])
        UC_022(["UC-022: UI Workflow: Setup 2fa"])
        UC_023(["UC-023: UI Workflow: Edit"])
        UC_024(["UC-024: UI Workflow: Strangers Camp Leads"])
        UC_025(["UC-025: UI Workflow: Strangers Camp"])
        UC_026(["UC-026: UI Workflow: Themes"])
        UC_027(["UC-027: UI Workflow: Edit"])
        UC_028(["UC-028: UI Workflow: Tours"])
        UC_029(["UC-029: UI Workflow: Users"])
        UC_030(["UC-030: UI Workflow: Verify 2fa"])
        UC_031(["UC-031: Get / List Admin Content"])
        UC_032(["UC-032: Create / Submit Admin Content"])
        UC_033(["UC-033: Get / List Admin Currencies"])
        UC_034(["UC-034: Create / Submit Admin Currencies"])
        UC_035(["UC-035: Update Admin Currencies"])
        UC_036(["UC-036: Delete Admin Currencies"])
        UC_037(["UC-037: Get / List Admin Designers"])
        UC_038(["UC-038: Create / Submit Admin Designers"])
        UC_039(["UC-039: Update Admin Designers"])
        UC_040(["UC-040: Delete Admin Designers"])
        UC_041(["UC-041: Get / List Admin Destinations"])
        UC_042(["UC-042: Create / Submit Admin Destinations"])
        UC_043(["UC-043: Update Admin Destinations"])
        UC_044(["UC-044: Delete Admin Destinations"])
        UC_045(["UC-045: Modify Admin Destinations"])
        UC_046(["UC-046: Get / List Admin Export"])
        UC_047(["UC-047: Create / Submit Admin Retention"])
        UC_048(["UC-048: Get / List Admin Reviews"])
        UC_049(["UC-049: Create / Submit Admin Reviews"])
        UC_050(["UC-050: Update Admin Reviews"])
        UC_051(["UC-051: Delete Admin Reviews"])
        UC_052(["UC-052: Get / List Admin Setup 2fa"])
        UC_053(["UC-053: Create / Submit Admin Setup 2fa"])
        UC_054(["UC-054: Get / List Admin Strangers Camp"])
        UC_055(["UC-055: Create / Submit Admin Strangers Camp"])
        UC_056(["UC-056: Update Admin Strangers Camp"])
        UC_057(["UC-057: Delete Admin Strangers Camp"])
        UC_058(["UC-058: Modify Admin Strangers Camp"])
        UC_059(["UC-059: Create / Submit Admin Strangers Camp Updat"])
        UC_060(["UC-060: Get / List Admin Themes"])
        UC_061(["UC-061: Create / Submit Admin Themes"])
        UC_062(["UC-062: Update Admin Themes"])
        UC_063(["UC-063: Delete Admin Themes"])
        UC_064(["UC-064: Get / List Admin Tours"])
        UC_065(["UC-065: Create / Submit Admin Tours"])
        UC_066(["UC-066: Update Admin Tours"])
        UC_067(["UC-067: Delete Admin Tours"])
        UC_068(["UC-068: Modify Admin Tours"])
        UC_069(["UC-069: Create / Submit Admin Update Status"])
        UC_070(["UC-070: Create / Submit Admin Upload"])
        UC_071(["UC-071: Update Admin Users By Id"])
        UC_072(["UC-072: Delete Admin Users By Id"])
        UC_073(["UC-073: Modify Admin Users By Id"])
        UC_074(["UC-074: Get / List Admin Users"])
        UC_075(["UC-075: Create / Submit Admin Users"])
        UC_076(["UC-076: Create / Submit Admin Users Reset Password"])
        UC_077(["UC-077: Create / Submit Auth Change Password"])
        UC_078(["UC-078: Create / Submit Auth Login"])
        UC_079(["UC-079: Create / Submit Auth Verify Totp"])
        UC_080(["UC-080: Create / Submit Strangers Camp Inquire"])
        UC_081(["UC-081: Create / Submit Submit Form"])
        UC_082(["UC-082: UI Workflow: Contact"])
        UC_083(["UC-083: UI Workflow: [slug]"])
        UC_084(["UC-084: UI Workflow: Health"])
        UC_085(["UC-085: UI Workflow: [...path]"])
        UC_086(["UC-086: UI Workflow: Index"])
        UC_087(["UC-087: UI Workflow: Privacy Policy"])
        UC_088(["UC-088: UI Workflow: Responsible Travel"])
        UC_089(["UC-089: UI Workflow: [slug]"])
        UC_090(["UC-090: UI Workflow: Index"])
        UC_091(["UC-091: UI Workflow: [slug]"])
        UC_092(["UC-092: UI Workflow: Index"])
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
    actor_End_User__Browser_ --> UC_016
    actor_End_User__Browser_ --> UC_017
    actor_End_User__Browser_ --> UC_018
    actor_End_User__Browser_ --> UC_019
    actor_End_User__Browser_ --> UC_020
    actor_End_User__Browser_ --> UC_021
    actor_End_User__Browser_ --> UC_022
    actor_End_User__Browser_ --> UC_023
    actor_End_User__Browser_ --> UC_024
    actor_End_User__Browser_ --> UC_025
    actor_End_User__Browser_ --> UC_026
    actor_End_User__Browser_ --> UC_027
    actor_End_User__Browser_ --> UC_028
    actor_End_User__Browser_ --> UC_029
    actor_End_User__Browser_ --> UC_030
    actor_External_Client___System_Cal["Actor: External Client / System Caller"]
    actor_External_Client___System_Cal --> UC_031
    actor_External_Client___System_Cal --> UC_032
    actor_External_Client___System_Cal --> UC_033
    actor_External_Client___System_Cal --> UC_034
    actor_External_Client___System_Cal --> UC_035
    actor_External_Client___System_Cal --> UC_036
    actor_External_Client___System_Cal --> UC_037
    actor_External_Client___System_Cal --> UC_038
    actor_External_Client___System_Cal --> UC_039
    actor_External_Client___System_Cal --> UC_040
    actor_External_Client___System_Cal --> UC_041
    actor_External_Client___System_Cal --> UC_042
    actor_External_Client___System_Cal --> UC_043
    actor_External_Client___System_Cal --> UC_044
    actor_External_Client___System_Cal --> UC_045
    actor_External_Client___System_Cal --> UC_046
    actor_External_Client___System_Cal --> UC_047
    actor_External_Client___System_Cal --> UC_048
    actor_External_Client___System_Cal --> UC_049
    actor_External_Client___System_Cal --> UC_050
    actor_External_Client___System_Cal --> UC_051
    actor_External_Client___System_Cal --> UC_052
    actor_External_Client___System_Cal --> UC_053
    actor_External_Client___System_Cal --> UC_054
    actor_External_Client___System_Cal --> UC_055
    actor_External_Client___System_Cal --> UC_056
    actor_External_Client___System_Cal --> UC_057
    actor_External_Client___System_Cal --> UC_058
    actor_External_Client___System_Cal --> UC_059
    actor_External_Client___System_Cal --> UC_060
    actor_External_Client___System_Cal --> UC_061
    actor_External_Client___System_Cal --> UC_062
    actor_External_Client___System_Cal --> UC_063
    actor_External_Client___System_Cal --> UC_064
    actor_External_Client___System_Cal --> UC_065
    actor_External_Client___System_Cal --> UC_066
    actor_External_Client___System_Cal --> UC_067
    actor_External_Client___System_Cal --> UC_068
    actor_External_Client___System_Cal --> UC_069
    actor_External_Client___System_Cal --> UC_070
    actor_External_Client___System_Cal --> UC_071
    actor_External_Client___System_Cal --> UC_072
    actor_External_Client___System_Cal --> UC_073
    actor_External_Client___System_Cal --> UC_074
    actor_External_Client___System_Cal --> UC_075
    actor_External_Client___System_Cal --> UC_076
    actor_External_Client___System_Cal --> UC_077
    actor_External_Client___System_Cal --> UC_078
    actor_External_Client___System_Cal --> UC_079
    actor_External_Client___System_Cal --> UC_080
    actor_External_Client___System_Cal --> UC_081
    actor_End_User__Browser_ --> UC_082
    actor_End_User__Browser_ --> UC_083
    actor_End_User__Browser_ --> UC_084
    actor_End_User__Browser_ --> UC_085
    actor_End_User__Browser_ --> UC_086
    actor_End_User__Browser_ --> UC_087
    actor_End_User__Browser_ --> UC_088
    actor_End_User__Browser_ --> UC_089
    actor_End_User__Browser_ --> UC_090
    actor_End_User__Browser_ --> UC_091
    actor_End_User__Browser_ --> UC_092
```

### UML ER / Database Table Diagram
```mermaid
erDiagram
    ADVISORS {
        string kind "table"
        string source "designers.ts"
    }
    CURRENCY_RATES {
        string kind "table"
        string source "currency.ts"
    }
    DESTINATIONS {
        string kind "table"
        string source "schema.sql"
    }
    GUIDES {
        string kind "table"
        string source "schema.sql"
    }
    IDX_CURRENCY_RATES_ACTIVE {
        string kind "index"
        string source "schema.sql"
    }
    IDX_CURRENCY_RATES_CODE {
        string kind "index"
        string source "schema.sql"
    }
    IDX_DESTINATIONS_COUNTRY {
        string kind "index"
        string source "schema.sql"
    }
    IDX_DESTINATIONS_FEATURED {
        string kind "index"
        string source "schema.sql"
    }
    IDX_DESTINATIONS_REGION {
        string kind "index"
        string source "schema.sql"
    }
    IDX_GUIDES_PUBLISHED {
        string kind "index"
        string source "schema.sql"
    }
    IDX_INQUIRIES_EMAIL {
        string kind "index"
        string source "schema.sql"
    }
    IDX_INQUIRIES_REF {
        string kind "index"
        string source "schema.sql"
    }
    IDX_INQUIRIES_STATUS {
        string kind "index"
        string source "schema.sql"
    }
    IDX_ITINERARY_TOUR {
        string kind "index"
        string source "schema.sql"
    }
    IDX_REVIEWS_FEATURED {
        string kind "index"
        string source "schema.sql"
    }
    IDX_REVIEWS_TOUR {
        string kind "index"
        string source "schema.sql"
    }
    IDX_SITE_CONTENT_CATEGORY {
        string kind "index"
        string source "schema.sql"
    }
    IDX_STRANGERS_CAMP_DETAILS_SLUG {
        string kind "index"
        string source "schema.sql"
    }
    IDX_STRANGERS_CAMP_INQUIRIES_REF {
        string kind "index"
        string source "schema.sql"
    }
    IDX_STRANGERS_CAMP_INQUIRIES_STATUS {
        string kind "index"
        string source "schema.sql"
    }
    IDX_TOURS_ACTIVE {
        string kind "index"
        string source "schema.sql"
    }
    IDX_TOURS_DURATION {
        string kind "index"
        string source "schema.sql"
    }
    IDX_TOURS_FEATURED {
        string kind "index"
        string source "schema.sql"
    }
    IDX_TOURS_THEME {
        string kind "index"
        string source "schema.sql"
    }
    INQUIRIES {
        string kind "table"
        string source "generate-master-html-manual.js"
    }
    INQUIRIES_V2 {
        string kind "table"
        string source "retention-core.mjs"
    }
    ITINERARY_DAYS {
        string kind "table"
        string source "schema.sql"
    }
    NEWSLETTER_SUBSCRIPTIONS {
        string kind "table"
        string source "schema.sql"
    }
    REVIEWS {
        string kind "table"
        string source "reviews.ts"
    }
    SEASONAL_HIGHLIGHTS {
        string kind "table"
        string source "schema.sql"
    }
    SITE_CONTENT {
        string kind "table"
        string source "generate-master-html-manual.js"
    }
    STRANGERS_CAMP_DETAILS {
        string kind "table"
        string source "cms-db.ts"
    }
    STRANGERS_CAMP_INQUIRIES {
        string kind "table"
        string source "cms-db.ts"
    }
    STRANGERS_CAMP_INQUIRIES_V2 {
        string kind "table"
        string source "retention-core.mjs"
    }
    TOURS {
        string kind "table"
        string source "schema.sql"
    }
    TOURS_NEW {
        string kind "table"
        string source "migrate-destinations-crud.js"
    }
    TRAVEL_THEMES {
        string kind "table"
        string source "migrate-destinations-crud.js"
    }
    USERS {
        string kind "table"
        string source "generate-master-html-manual.js"
    }
```

### Entity Lifecycle State Diagram
```mermaid
stateDiagram-v2
    [*] --> ARCHIVED : inquiries
    [*] --> ARCHIVED : strangers_camp_inquiries
```
| Entity | From State | To State | Trigger |
| :--- | :--- | :--- | :--- |
| `inquiries` | `ANY` | `ARCHIVED` | `SQL UPDATE in scripts/retention-core.mjs` |
| `strangers_camp_inquiries` | `ANY` | `ARCHIVED` | `SQL UPDATE in scripts/retention-core.mjs` |


---

## 5. System Component Architecture
```mermaid
flowchart LR
    %% System Component Architecture (HLD)
    root["root<br/>(Astro, Config (ENV))"]
    schema["schema<br/>(sql)"]
    scripts["scripts<br/>(Astro, Auth/Security (JWT/OTP/SMTP))"]
    src["src<br/>(Astro, Auth/Security (JWT/OTP/SMTP))"]
    advisors[("advisors")]
    schema -->|MAPS_TO_TABLE| advisors
    currency_rates[("currency_rates")]
    schema -->|MAPS_TO_TABLE| currency_rates
    destinations[("destinations")]
    schema -->|MAPS_TO_TABLE| destinations
    guides[("guides")]
    schema -->|MAPS_TO_TABLE| guides
    idx_currency_rates_active[("idx_currency_rates_active")]
    schema -->|MAPS_TO_TABLE| idx_currency_rates_active
    idx_currency_rates_code[("idx_currency_rates_code")]
    schema -->|MAPS_TO_TABLE| idx_currency_rates_code
    idx_destinations_country[("idx_destinations_country")]
    schema -->|MAPS_TO_TABLE| idx_destinations_country
    idx_destinations_featured[("idx_destinations_featured")]
    schema -->|MAPS_TO_TABLE| idx_destinations_featured
    idx_destinations_region[("idx_destinations_region")]
    schema -->|MAPS_TO_TABLE| idx_destinations_region
    idx_guides_published[("idx_guides_published")]
    schema -->|MAPS_TO_TABLE| idx_guides_published
    idx_inquiries_email[("idx_inquiries_email")]
    schema -->|MAPS_TO_TABLE| idx_inquiries_email
    idx_inquiries_ref[("idx_inquiries_ref")]
    schema -->|MAPS_TO_TABLE| idx_inquiries_ref
    idx_inquiries_status[("idx_inquiries_status")]
    schema -->|MAPS_TO_TABLE| idx_inquiries_status
    idx_itinerary_tour[("idx_itinerary_tour")]
    schema -->|MAPS_TO_TABLE| idx_itinerary_tour
    idx_reviews_featured[("idx_reviews_featured")]
    schema -->|MAPS_TO_TABLE| idx_reviews_featured
    idx_reviews_tour[("idx_reviews_tour")]
    schema -->|MAPS_TO_TABLE| idx_reviews_tour
    idx_site_content_category[("idx_site_content_category")]
    schema -->|MAPS_TO_TABLE| idx_site_content_category
    idx_strangers_camp_details_slug[("idx_strangers_camp_details_slug")]
    schema -->|MAPS_TO_TABLE| idx_strangers_camp_details_slug
    idx_strangers_camp_inquiries_ref[("idx_strangers_camp_inquiries_ref")]
    schema -->|MAPS_TO_TABLE| idx_strangers_camp_inquiries_ref
    idx_strangers_camp_inquiries_status[("idx_strangers_camp_inquiries_status")]
    schema -->|MAPS_TO_TABLE| idx_strangers_camp_inquiries_status
    idx_tours_active[("idx_tours_active")]
    schema -->|MAPS_TO_TABLE| idx_tours_active
    idx_tours_duration[("idx_tours_duration")]
    schema -->|MAPS_TO_TABLE| idx_tours_duration
    idx_tours_featured[("idx_tours_featured")]
    schema -->|MAPS_TO_TABLE| idx_tours_featured
    idx_tours_theme[("idx_tours_theme")]
    schema -->|MAPS_TO_TABLE| idx_tours_theme
    inquiries[("inquiries")]
    schema -->|MAPS_TO_TABLE| inquiries
    itinerary_days[("itinerary_days")]
    schema -->|MAPS_TO_TABLE| itinerary_days
    newsletter_subscriptions[("newsletter_subscriptions")]
    schema -->|MAPS_TO_TABLE| newsletter_subscriptions
    reviews[("reviews")]
    schema -->|MAPS_TO_TABLE| reviews
    seasonal_highlights[("seasonal_highlights")]
    schema -->|MAPS_TO_TABLE| seasonal_highlights
    site_content[("site_content")]
    schema -->|MAPS_TO_TABLE| site_content
    strangers_camp_details[("strangers_camp_details")]
    schema -->|MAPS_TO_TABLE| strangers_camp_details
    strangers_camp_inquiries[("strangers_camp_inquiries")]
    schema -->|MAPS_TO_TABLE| strangers_camp_inquiries
    tours[("tours")]
    schema -->|MAPS_TO_TABLE| tours
    travel_themes[("travel_themes")]
    schema -->|MAPS_TO_TABLE| travel_themes
    users[("users")]
    schema -->|MAPS_TO_TABLE| users
    currency_rates[("currency_rates")]
    scripts -->|MAPS_TO_TABLE| currency_rates
    inquiries[("inquiries")]
    scripts -->|MAPS_TO_TABLE| inquiries
    inquiries_v2[("inquiries_v2")]
    scripts -->|MAPS_TO_TABLE| inquiries_v2
    site_content[("site_content")]
    scripts -->|MAPS_TO_TABLE| site_content
    strangers_camp_inquiries_v2[("strangers_camp_inquiries_v2")]
    scripts -->|MAPS_TO_TABLE| strangers_camp_inquiries_v2
    tours_new[("tours_new")]
    scripts -->|MAPS_TO_TABLE| tours_new
    travel_themes[("travel_themes")]
    scripts -->|MAPS_TO_TABLE| travel_themes
    users[("users")]
    scripts -->|MAPS_TO_TABLE| users
    advisors[("advisors")]
    src -->|MAPS_TO_TABLE| advisors
    currency_rates[("currency_rates")]
    src -->|MAPS_TO_TABLE| currency_rates
    reviews[("reviews")]
    src -->|MAPS_TO_TABLE| reviews
    strangers_camp_details[("strangers_camp_details")]
    src -->|MAPS_TO_TABLE| strangers_camp_details
    strangers_camp_inquiries[("strangers_camp_inquiries")]
    src -->|MAPS_TO_TABLE| strangers_camp_inquiries
```

---

## 6. Container & Deployment Topology
```mermaid
flowchart TD
    %% Container & Deployment Topology
    app["app<br/>ports: 127.0.0.1:4321:4321<br/>UNPINNED"]
    caddy["caddy<br/>ports: 80:80, 443:443, 443:443/udp<br/>UNPINNED"]
    caddy -->|depends_on| app
    img_node_22_alpine["node:22-alpine<br/>NO_SHA256"]
    root -.->|FROM| img_node_22_alpine
    img_node_22_alpine["node:22-alpine<br/>NO_SHA256"]
    root -.->|FROM| img_node_22_alpine
```

### Dockerfile & Base Image Inventory
| Dockerfile | Stage | Base Image | Pinned | Exposed Ports |
| :--- | :--- | :--- | :---: | :--- |
| `Dockerfile` | `builder` | `node:22-alpine` | NO | - |
| `Dockerfile` | `runtime` | `node:22-alpine` | NO | 4321 |

### Docker Compose Service Topology
**Compose File:** `docker-compose.yml`| Service | Image / Build | Ports | Networks | Depends On | Pinned |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `app` | `build:.` | 127.0.0.1:4321:4321 | route26_network | - | NO |
| `caddy` | `caddy:2.8.4-alpine` | 80:80, 443:443, 443:443/udp | route26_network | app | NO |

---

## 7. End-to-End Business & Data Flow Walkthroughs
- **UC-001 (UI Workflow: Destination Card) [Translation Confidence: 52.21%]:** Triggered by `Frontend Component `DestinationCard.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-002 (UI Workflow: Destination Grid) [Translation Confidence: 62.95%]:** Triggered by `Frontend Component `DestinationGrid.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-003 (UI Workflow: Header) [Translation Confidence: 60.35%]:** Triggered by `Frontend Component `Header.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-004 (UI Workflow: Journey Wizard) [Translation Confidence: 56.04%]:** Triggered by `Frontend Component `JourneyWizard.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-005 (UI Workflow: Reviews Section) [Translation Confidence: 57.82%]:** Triggered by `Frontend Component `ReviewsSection.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-006 (UI Workflow: Themed Tours Section) [Translation Confidence: 55.11%]:** Triggered by `Frontend Component `ThemedToursSection.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-007 (UI Workflow: Travel Advisor Section) [Translation Confidence: 60.74%]:** Triggered by `Frontend Component `TravelAdvisorSection.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-008 (UI Workflow: Trust Grid) [Translation Confidence: 50.33%]:** Triggered by `Frontend Component `TrustGrid.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-009 (UI Workflow: Tours) [Translation Confidence: 51.34%]:** Triggered by `Frontend Component `tours.ts`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-010 (UI Workflow: Admin Layout) [Translation Confidence: 52.08%]:** Triggered by `Frontend Component `AdminLayout.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-011 (UI Workflow: Middleware) [Translation Confidence: 98.98%]:** Triggered by `Frontend Component `middleware.ts`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-012 (UI Workflow: About Us) [Translation Confidence: 50.95%]:** Triggered by `Frontend Component `about-us.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-013 (UI Workflow: Content) [Translation Confidence: 60.95%]:** Triggered by `Frontend Component `content.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-014 (UI Workflow: Currencies) [Translation Confidence: 62.88%]:** Triggered by `Frontend Component `currencies.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-015 (UI Workflow: Dashboard) [Translation Confidence: 56.31%]:** Triggered by `Frontend Component `dashboard.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-016 (UI Workflow: Designers) [Translation Confidence: 62.23%]:** Triggered by `Frontend Component `designers.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-017 (UI Workflow: Edit) [Translation Confidence: 59.78%]:** Triggered by `Frontend Component `edit.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-018 (UI Workflow: Destinations) [Translation Confidence: 65.21%]:** Triggered by `Frontend Component `destinations.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-019 (UI Workflow: Force Password Reset) [Translation Confidence: 56.33%]:** Triggered by `Frontend Component `force-password-reset.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-020 (UI Workflow: Login) [Translation Confidence: 56.16%]:** Triggered by `Frontend Component `login.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-021 (UI Workflow: Reviews) [Translation Confidence: 68.19%]:** Triggered by `Frontend Component `reviews.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-022 (UI Workflow: Setup 2fa) [Translation Confidence: 55.29%]:** Triggered by `Frontend Component `setup-2fa.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-023 (UI Workflow: Edit) [Translation Confidence: 63.27%]:** Triggered by `Frontend Component `edit.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-024 (UI Workflow: Strangers Camp Leads) [Translation Confidence: 64.86%]:** Triggered by `Frontend Component `strangers-camp-leads.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-025 (UI Workflow: Strangers Camp) [Translation Confidence: 67.57%]:** Triggered by `Frontend Component `strangers-camp.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-026 (UI Workflow: Themes) [Translation Confidence: 64.3%]:** Triggered by `Frontend Component `themes.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-027 (UI Workflow: Edit) [Translation Confidence: 63.51%]:** Triggered by `Frontend Component `edit.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-028 (UI Workflow: Tours) [Translation Confidence: 65.35%]:** Triggered by `Frontend Component `tours.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-029 (UI Workflow: Users) [Translation Confidence: 62.35%]:** Triggered by `Frontend Component `users.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-030 (UI Workflow: Verify 2fa) [Translation Confidence: 57.82%]:** Triggered by `Frontend Component `verify-2fa.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-031 (Get / List Admin Content) [Translation Confidence: 96.27%]:** Triggered by `GET /api/admin/content` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `insert.run` in `ensureDefaultContent`.
- **UC-032 (Create / Submit Admin Content) [Translation Confidence: 96.27%]:** Triggered by `POST /api/admin/content` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `insertStmt.run` in `updateContentBatch`.
- **UC-033 (Get / List Admin Currencies) [Translation Confidence: 96.2%]:** Triggered by `GET /api/admin/currencies/index` from External Client / System Caller, execution flows through `src` touching entity/table `currency_rates`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `insertStmt.run` in `initCurrencyRatesTable`.
- **UC-034 (Create / Submit Admin Currencies) [Translation Confidence: 96.2%]:** Triggered by `POST /api/admin/currencies/index` from External Client / System Caller, execution flows through `src` touching entity/table `currency_rates`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `insertStmt.run` in `initCurrencyRatesTable`.
- **UC-035 (Update Admin Currencies) [Translation Confidence: 96.2%]:** Triggered by `PUT /api/admin/currencies/index` from External Client / System Caller, execution flows through `src` touching entity/table `currency_rates`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `insertStmt.run` in `initCurrencyRatesTable`.
- **UC-036 (Delete Admin Currencies) [Translation Confidence: 96.2%]:** Triggered by `DELETE /api/admin/currencies/index` from External Client / System Caller, execution flows through `src` touching entity/table `currency_rates`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `deleteDbCurrencyRate` in `DELETE`.
- **UC-037 (Get / List Admin Designers) [Translation Confidence: 96.43%]:** Triggered by `GET /api/admin/designers` from External Client / System Caller, execution flows through `src` touching entity/table `advisors`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `insertStmt.run` in `initDesignersTable`.
- **UC-038 (Create / Submit Admin Designers) [Translation Confidence: 96.43%]:** Triggered by `POST /api/admin/designers` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `advisors` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `send` in `run`.
- **UC-039 (Update Admin Designers) [Translation Confidence: 96.43%]:** Triggered by `PUT /api/admin/designers` from External Client / System Caller, execution flows through `src` touching entity/table `advisors`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `insertStmt.run` in `initDesignersTable`.
- **UC-040 (Delete Admin Designers) [Translation Confidence: 96.43%]:** Triggered by `DELETE /api/admin/designers` from External Client / System Caller, execution flows through `src` touching entity/table `advisors`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `deleteDbDesigner` in `DELETE`.
- **UC-041 (Get / List Admin Destinations) [Translation Confidence: 96.95%]:** Triggered by `GET /api/admin/destinations` from External Client / System Caller, execution flows through `src` touching entity/table `strangers_camp_details, strangers_camp_inquiries`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-042 (Create / Submit Admin Destinations) [Translation Confidence: 96.95%]:** Triggered by `POST /api/admin/destinations` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `strangers_camp_details, strangers_camp_inquiries` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Guard rule in createDbDestination: if (!data.country) throw new Error('Country is required');. Post-conditions: Domain event published via `send` in `run`.
- **UC-043 (Update Admin Destinations) [Translation Confidence: 96.95%]:** Triggered by `PUT /api/admin/destinations` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `strangers_camp_details, strangers_camp_inquiries` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Guard rule in updateDbDestination: if (!existing) throw new Error(`Destination not found: ${idOrSlug}`);. Post-conditions: Domain event published via `send` in `run`.
- **UC-044 (Delete Admin Destinations) [Translation Confidence: 96.95%]:** Triggered by `DELETE /api/admin/destinations` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `strangers_camp_details, strangers_camp_inquiries` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `send` in `run`.
- **UC-045 (Modify Admin Destinations) [Translation Confidence: 96.95%]:** Triggered by `PATCH /api/admin/destinations` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `strangers_camp_details, strangers_camp_inquiries` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `send` in `run`.
- **UC-046 (Get / List Admin Export) [Translation Confidence: 76.88%]:** Triggered by `GET /api/admin/export` from External Client / System Caller, execution flows through `src` touching entity/table `strangers_camp_details, strangers_camp_inquiries`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-047 (Create / Submit Admin Retention) [Translation Confidence: 93.4%]:** Triggered by `POST /api/admin/retention` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-048 (Get / List Admin Reviews) [Translation Confidence: 97.13%]:** Triggered by `GET /api/admin/reviews` from External Client / System Caller, execution flows through `src` touching entity/table `reviews`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `insertMany` in `ensureDefaultReviews`.
- **UC-049 (Create / Submit Admin Reviews) [Translation Confidence: 97.13%]:** Triggered by `POST /api/admin/reviews` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `reviews` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `send` in `run`.
- **UC-050 (Update Admin Reviews) [Translation Confidence: 97.13%]:** Triggered by `PUT /api/admin/reviews` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `reviews` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `send` in `run`.
- **UC-051 (Delete Admin Reviews) [Translation Confidence: 97.13%]:** Triggered by `DELETE /api/admin/reviews` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `reviews` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `send` in `run`.
- **UC-052 (Get / List Admin Setup 2fa) [Translation Confidence: 97.52%]:** Triggered by `GET /api/admin/setup-2fa` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-053 (Create / Submit Admin Setup 2fa) [Translation Confidence: 97.52%]:** Triggered by `POST /api/admin/setup-2fa` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-054 (Get / List Admin Strangers Camp) [Translation Confidence: 96.06%]:** Triggered by `GET /api/admin/strangers-camp/index` from External Client / System Caller, execution flows through `src` touching entity/table `strangers_camp_details, strangers_camp_inquiries`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-055 (Create / Submit Admin Strangers Camp) [Translation Confidence: 96.06%]:** Triggered by `POST /api/admin/strangers-camp/index` from External Client / System Caller, execution flows through `src` touching entity/table `strangers_camp_details, strangers_camp_inquiries`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `saveDbStrangersCampDetails` in `POST`.
- **UC-056 (Update Admin Strangers Camp) [Translation Confidence: 96.06%]:** Triggered by `PUT /api/admin/strangers-camp/index` from External Client / System Caller, execution flows through `src` touching entity/table `strangers_camp_details, strangers_camp_inquiries`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `saveDbStrangersCampDetails` in `PUT`.
- **UC-057 (Delete Admin Strangers Camp) [Translation Confidence: 96.06%]:** Triggered by `DELETE /api/admin/strangers-camp/index` from External Client / System Caller, execution flows through `src` touching entity/table `strangers_camp_details, strangers_camp_inquiries`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `deleteDbStrangersCamp` in `DELETE`.
- **UC-058 (Modify Admin Strangers Camp) [Translation Confidence: 96.06%]:** Triggered by `PATCH /api/admin/strangers-camp/index` from External Client / System Caller, execution flows through `src` touching entity/table `strangers_camp_details, strangers_camp_inquiries`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-059 (Create / Submit Admin Strangers Camp Update Status) [Translation Confidence: 94.44%]:** Triggered by `POST /api/admin/strangers-camp/update-status` from External Client / System Caller, execution flows through `src` touching entity/table `strangers_camp_details, strangers_camp_inquiries`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `updateDbStrangersCampInquiryStatus` in `POST`.
- **UC-060 (Get / List Admin Themes) [Translation Confidence: 95.17%]:** Triggered by `GET /api/admin/themes` from External Client / System Caller, execution flows through `src` touching entity/table `strangers_camp_details, strangers_camp_inquiries`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `saveDbTourItinerary` in `ensureTourContentSeeded`.
- **UC-061 (Create / Submit Admin Themes) [Translation Confidence: 95.17%]:** Triggered by `POST /api/admin/themes` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `strangers_camp_details, strangers_camp_inquiries` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Guard rule in createDbTheme: if (!data.name) throw new Error('Theme name is required');. Post-conditions: Domain event published via `send` in `run`.
- **UC-062 (Update Admin Themes) [Translation Confidence: 95.17%]:** Triggered by `PUT /api/admin/themes` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `strangers_camp_details, strangers_camp_inquiries` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Guard rule in updateDbTheme: if (!existing) throw new Error(`Theme not found: ${idOrSlug}`);. Post-conditions: Domain event published via `send` in `run`.
- **UC-063 (Delete Admin Themes) [Translation Confidence: 95.17%]:** Triggered by `DELETE /api/admin/themes` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `strangers_camp_details, strangers_camp_inquiries` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `send` in `run`.
- **UC-064 (Get / List Admin Tours) [Translation Confidence: 97.08%]:** Triggered by `GET /api/admin/tours` from External Client / System Caller, execution flows through `src` touching entity/table `strangers_camp_details, strangers_camp_inquiries`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `saveDbTourItinerary` in `ensureTourContentSeeded`.
- **UC-065 (Create / Submit Admin Tours) [Translation Confidence: 97.08%]:** Triggered by `POST /api/admin/tours` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `strangers_camp_details, strangers_camp_inquiries` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Guard rule in createDbTour: if (!data.title) throw new Error('Tour title is required');. Post-conditions: Domain event published via `send` in `run`.
- **UC-066 (Update Admin Tours) [Translation Confidence: 97.08%]:** Triggered by `PUT /api/admin/tours` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `strangers_camp_details, strangers_camp_inquiries` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Guard rule in updateDbTour: if (!existing) throw new Error(`Tour not found: ${idOrSlug}`);. Post-conditions: Domain event published via `send` in `run`.
- **UC-067 (Delete Admin Tours) [Translation Confidence: 97.08%]:** Triggered by `DELETE /api/admin/tours` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `strangers_camp_details, strangers_camp_inquiries` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `send` in `run`.
- **UC-068 (Modify Admin Tours) [Translation Confidence: 97.08%]:** Triggered by `PATCH /api/admin/tours` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `strangers_camp_details, strangers_camp_inquiries` while calling `fetch` and publishing `send, ws.send`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `send` in `run`.
- **UC-069 (Create / Submit Admin Update Status) [Translation Confidence: 97.1%]:** Triggered by `POST /api/admin/update-status` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-070 (Create / Submit Admin Upload) [Translation Confidence: 96.04%]:** Triggered by `POST /api/admin/upload` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-071 (Update Admin Users By Id) [Translation Confidence: 98.63%]:** Triggered by `PUT /api/admin/users/[id]` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `AdminUserUpdateSchema.safeParse` in `PUT`.
- **UC-072 (Delete Admin Users By Id) [Translation Confidence: 98.63%]:** Triggered by `DELETE /api/admin/users/[id]` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-073 (Modify Admin Users By Id) [Translation Confidence: 98.63%]:** Triggered by `PATCH /api/admin/users/[id]` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-074 (Get / List Admin Users) [Translation Confidence: 97.77%]:** Triggered by `GET /api/admin/users/index` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-075 (Create / Submit Admin Users) [Translation Confidence: 97.77%]:** Triggered by `POST /api/admin/users/index` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `AdminUserCreateSchema.safeParse` in `POST`.
- **UC-076 (Create / Submit Admin Users Reset Password) [Translation Confidence: 96.66%]:** Triggered by `POST /api/admin/users/reset-password` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-077 (Create / Submit Auth Change Password) [Translation Confidence: 98.34%]:** Triggered by `POST /api/auth/change-password` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-078 (Create / Submit Auth Login) [Translation Confidence: 98.59%]:** Triggered by `POST /api/auth/login` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `buckets.delete` in `checkRateLimit`.
- **UC-079 (Create / Submit Auth Verify Totp) [Translation Confidence: 97.97%]:** Triggered by `POST /api/auth/verify-totp` from External Client / System Caller, execution flows through `src`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `buckets.delete` in `checkRateLimit`.
- **UC-080 (Create / Submit Strangers Camp Inquire) [Translation Confidence: 96.56%]:** Triggered by `POST /api/strangers-camp/inquire` from External Client / System Caller, execution flows through `scripts -> src` touching entity/table `strangers_camp_details, strangers_camp_inquiries` while calling `fetch` and publishing `send, sendInquiryEmails, transporter.sendMail, ws.send`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `sendInquiryEmails` in `POST`.
- **UC-081 (Create / Submit Submit Form) [Translation Confidence: 98.38%]:** Triggered by `POST /api/submit-form` from External Client / System Caller, execution flows through `src` and publishing `sendInquiryEmails`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `sendInquiryEmails` in `POST`.
- **UC-082 (UI Workflow: Contact) [Translation Confidence: 50.36%]:** Triggered by `Frontend Component `contact.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-083 (UI Workflow: [slug]) [Translation Confidence: 51.5%]:** Triggered by `Frontend Component `[slug].astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-084 (UI Workflow: Health) [Translation Confidence: 92.65%]:** Triggered by `Frontend Component `health.ts`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-085 (UI Workflow: [...path]) [Translation Confidence: 83.34%]:** Triggered by `Frontend Component `[...path].ts`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-086 (UI Workflow: Index) [Translation Confidence: 61.02%]:** Triggered by `Frontend Component `index.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-087 (UI Workflow: Privacy Policy) [Translation Confidence: 59.55%]:** Triggered by `Frontend Component `privacy-policy.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-088 (UI Workflow: Responsible Travel) [Translation Confidence: 53.3%]:** Triggered by `Frontend Component `responsible-travel.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-089 (UI Workflow: [slug]) [Translation Confidence: 55.42%]:** Triggered by `Frontend Component `[slug].astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-090 (UI Workflow: Index) [Translation Confidence: 58.23%]:** Triggered by `Frontend Component `index.astro`` from End User (Browser), execution flows through `src` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-091 (UI Workflow: [slug]) [Translation Confidence: 53.77%]:** Triggered by `Frontend Component `[slug].astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-092 (UI Workflow: Index) [Translation Confidence: 71.51%]:** Triggered by `Frontend Component `index.astro`` from End User (Browser), execution flows through `src`. Pre-conditions: User session active in Web Portal. Post-conditions: Updates client UI state.
- **UC-093 (Container Runtime: Root) [Translation Confidence: 100.0%]:** Triggered by `Docker ENTRYPOINT/CMD `["/sbin/tini", "--"]`` from Container Orchestrator / Runtime, execution flows through `root`. Pre-conditions: Base image `node:22-alpine` built and healthy. Post-conditions: Exposes ports 4321.

### Business Use-Case Catalog
| ID | Use Case | Module | Trigger | Actors | Confidence |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `UC-001` | UI Workflow: Destination Card | `src` | `Frontend Component `DestinationCard.astro`` | End User (Browser) | 52.21% |
| `UC-002` | UI Workflow: Destination Grid | `src` | `Frontend Component `DestinationGrid.astro`` | End User (Browser) | 62.95% |
| `UC-003` | UI Workflow: Header | `src` | `Frontend Component `Header.astro`` | End User (Browser) | 60.35% |
| `UC-004` | UI Workflow: Journey Wizard | `src` | `Frontend Component `JourneyWizard.astro`` | End User (Browser) | 56.04% |
| `UC-005` | UI Workflow: Reviews Section | `src` | `Frontend Component `ReviewsSection.astro`` | End User (Browser) | 57.82% |
| `UC-006` | UI Workflow: Themed Tours Section | `src` | `Frontend Component `ThemedToursSection.astro`` | End User (Browser) | 55.11% |
| `UC-007` | UI Workflow: Travel Advisor Section | `src` | `Frontend Component `TravelAdvisorSection.astro`` | End User (Browser) | 60.74% |
| `UC-008` | UI Workflow: Trust Grid | `src` | `Frontend Component `TrustGrid.astro`` | End User (Browser) | 50.33% |
| `UC-009` | UI Workflow: Tours | `src` | `Frontend Component `tours.ts`` | End User (Browser) | 51.34% |
| `UC-010` | UI Workflow: Admin Layout | `src` | `Frontend Component `AdminLayout.astro`` | End User (Browser) | 52.08% |
| `UC-011` | UI Workflow: Middleware | `src` | `Frontend Component `middleware.ts`` | End User (Browser) | 98.98% |
| `UC-012` | UI Workflow: About Us | `src` | `Frontend Component `about-us.astro`` | End User (Browser) | 50.95% |
| `UC-013` | UI Workflow: Content | `src` | `Frontend Component `content.astro`` | End User (Browser) | 60.95% |
| `UC-014` | UI Workflow: Currencies | `src` | `Frontend Component `currencies.astro`` | End User (Browser) | 62.88% |
| `UC-015` | UI Workflow: Dashboard | `src` | `Frontend Component `dashboard.astro`` | End User (Browser) | 56.31% |
| `UC-016` | UI Workflow: Designers | `src` | `Frontend Component `designers.astro`` | End User (Browser) | 62.23% |
| `UC-017` | UI Workflow: Edit | `src` | `Frontend Component `edit.astro`` | End User (Browser) | 59.78% |
| `UC-018` | UI Workflow: Destinations | `src` | `Frontend Component `destinations.astro`` | End User (Browser) | 65.21% |
| `UC-019` | UI Workflow: Force Password Reset | `src` | `Frontend Component `force-password-reset.astro`` | End User (Browser) | 56.33% |
| `UC-020` | UI Workflow: Login | `src` | `Frontend Component `login.astro`` | End User (Browser) | 56.16% |
| `UC-021` | UI Workflow: Reviews | `src` | `Frontend Component `reviews.astro`` | End User (Browser) | 68.19% |
| `UC-022` | UI Workflow: Setup 2fa | `src` | `Frontend Component `setup-2fa.astro`` | End User (Browser) | 55.29% |
| `UC-023` | UI Workflow: Edit | `src` | `Frontend Component `edit.astro`` | End User (Browser) | 63.27% |
| `UC-024` | UI Workflow: Strangers Camp Leads | `src` | `Frontend Component `strangers-camp-leads.astro`` | End User (Browser) | 64.86% |
| `UC-025` | UI Workflow: Strangers Camp | `src` | `Frontend Component `strangers-camp.astro`` | End User (Browser) | 67.57% |
| `UC-026` | UI Workflow: Themes | `src` | `Frontend Component `themes.astro`` | End User (Browser) | 64.3% |
| `UC-027` | UI Workflow: Edit | `src` | `Frontend Component `edit.astro`` | End User (Browser) | 63.51% |
| `UC-028` | UI Workflow: Tours | `src` | `Frontend Component `tours.astro`` | End User (Browser) | 65.35% |
| `UC-029` | UI Workflow: Users | `src` | `Frontend Component `users.astro`` | End User (Browser) | 62.35% |
| `UC-030` | UI Workflow: Verify 2fa | `src` | `Frontend Component `verify-2fa.astro`` | End User (Browser) | 57.82% |
| `UC-031` | Get / List Admin Content | `src` | `GET /api/admin/content` | External Client / System Caller | 96.27% |
| `UC-032` | Create / Submit Admin Content | `src` | `POST /api/admin/content` | External Client / System Caller | 96.27% |
| `UC-033` | Get / List Admin Currencies | `src` | `GET /api/admin/currencies/index` | External Client / System Caller | 96.2% |
| `UC-034` | Create / Submit Admin Currencies | `src` | `POST /api/admin/currencies/index` | External Client / System Caller | 96.2% |
| `UC-035` | Update Admin Currencies | `src` | `PUT /api/admin/currencies/index` | External Client / System Caller | 96.2% |
| `UC-036` | Delete Admin Currencies | `src` | `DELETE /api/admin/currencies/index` | External Client / System Caller | 96.2% |
| `UC-037` | Get / List Admin Designers | `src` | `GET /api/admin/designers` | External Client / System Caller | 96.43% |
| `UC-038` | Create / Submit Admin Designers | `src` | `POST /api/admin/designers` | External Client / System Caller | 96.43% |
| `UC-039` | Update Admin Designers | `src` | `PUT /api/admin/designers` | External Client / System Caller | 96.43% |
| `UC-040` | Delete Admin Designers | `src` | `DELETE /api/admin/designers` | External Client / System Caller | 96.43% |
| `UC-041` | Get / List Admin Destinations | `src` | `GET /api/admin/destinations` | External Client / System Caller | 96.95% |
| `UC-042` | Create / Submit Admin Destinations | `src` | `POST /api/admin/destinations` | External Client / System Caller | 96.95% |
| `UC-043` | Update Admin Destinations | `src` | `PUT /api/admin/destinations` | External Client / System Caller | 96.95% |
| `UC-044` | Delete Admin Destinations | `src` | `DELETE /api/admin/destinations` | External Client / System Caller | 96.95% |
| `UC-045` | Modify Admin Destinations | `src` | `PATCH /api/admin/destinations` | External Client / System Caller | 96.95% |
| `UC-046` | Get / List Admin Export | `src` | `GET /api/admin/export` | External Client / System Caller | 76.88% |
| `UC-047` | Create / Submit Admin Retention | `src` | `POST /api/admin/retention` | External Client / System Caller | 93.4% |
| `UC-048` | Get / List Admin Reviews | `src` | `GET /api/admin/reviews` | External Client / System Caller | 97.13% |
| `UC-049` | Create / Submit Admin Reviews | `src` | `POST /api/admin/reviews` | External Client / System Caller | 97.13% |
| `UC-050` | Update Admin Reviews | `src` | `PUT /api/admin/reviews` | External Client / System Caller | 97.13% |
| `UC-051` | Delete Admin Reviews | `src` | `DELETE /api/admin/reviews` | External Client / System Caller | 97.13% |
| `UC-052` | Get / List Admin Setup 2fa | `src` | `GET /api/admin/setup-2fa` | External Client / System Caller | 97.52% |
| `UC-053` | Create / Submit Admin Setup 2fa | `src` | `POST /api/admin/setup-2fa` | External Client / System Caller | 97.52% |
| `UC-054` | Get / List Admin Strangers Camp | `src` | `GET /api/admin/strangers-camp/index` | External Client / System Caller | 96.06% |
| `UC-055` | Create / Submit Admin Strangers Camp | `src` | `POST /api/admin/strangers-camp/index` | External Client / System Caller | 96.06% |
| `UC-056` | Update Admin Strangers Camp | `src` | `PUT /api/admin/strangers-camp/index` | External Client / System Caller | 96.06% |
| `UC-057` | Delete Admin Strangers Camp | `src` | `DELETE /api/admin/strangers-camp/index` | External Client / System Caller | 96.06% |
| `UC-058` | Modify Admin Strangers Camp | `src` | `PATCH /api/admin/strangers-camp/index` | External Client / System Caller | 96.06% |
| `UC-059` | Create / Submit Admin Strangers Camp Update Status | `src` | `POST /api/admin/strangers-camp/update-status` | External Client / System Caller | 94.44% |
| `UC-060` | Get / List Admin Themes | `src` | `GET /api/admin/themes` | External Client / System Caller | 95.17% |
| `UC-061` | Create / Submit Admin Themes | `src` | `POST /api/admin/themes` | External Client / System Caller | 95.17% |
| `UC-062` | Update Admin Themes | `src` | `PUT /api/admin/themes` | External Client / System Caller | 95.17% |
| `UC-063` | Delete Admin Themes | `src` | `DELETE /api/admin/themes` | External Client / System Caller | 95.17% |
| `UC-064` | Get / List Admin Tours | `src` | `GET /api/admin/tours` | External Client / System Caller | 97.08% |
| `UC-065` | Create / Submit Admin Tours | `src` | `POST /api/admin/tours` | External Client / System Caller | 97.08% |
| `UC-066` | Update Admin Tours | `src` | `PUT /api/admin/tours` | External Client / System Caller | 97.08% |
| `UC-067` | Delete Admin Tours | `src` | `DELETE /api/admin/tours` | External Client / System Caller | 97.08% |
| `UC-068` | Modify Admin Tours | `src` | `PATCH /api/admin/tours` | External Client / System Caller | 97.08% |
| `UC-069` | Create / Submit Admin Update Status | `src` | `POST /api/admin/update-status` | External Client / System Caller | 97.1% |
| `UC-070` | Create / Submit Admin Upload | `src` | `POST /api/admin/upload` | External Client / System Caller | 96.04% |
| `UC-071` | Update Admin Users By Id | `src` | `PUT /api/admin/users/[id]` | External Client / System Caller | 98.63% |
| `UC-072` | Delete Admin Users By Id | `src` | `DELETE /api/admin/users/[id]` | External Client / System Caller | 98.63% |
| `UC-073` | Modify Admin Users By Id | `src` | `PATCH /api/admin/users/[id]` | External Client / System Caller | 98.63% |
| `UC-074` | Get / List Admin Users | `src` | `GET /api/admin/users/index` | External Client / System Caller | 97.77% |
| `UC-075` | Create / Submit Admin Users | `src` | `POST /api/admin/users/index` | External Client / System Caller | 97.77% |
| `UC-076` | Create / Submit Admin Users Reset Password | `src` | `POST /api/admin/users/reset-password` | External Client / System Caller | 96.66% |
| `UC-077` | Create / Submit Auth Change Password | `src` | `POST /api/auth/change-password` | External Client / System Caller | 98.34% |
| `UC-078` | Create / Submit Auth Login | `src` | `POST /api/auth/login` | External Client / System Caller | 98.59% |
| `UC-079` | Create / Submit Auth Verify Totp | `src` | `POST /api/auth/verify-totp` | External Client / System Caller | 97.97% |
| `UC-080` | Create / Submit Strangers Camp Inquire | `src` | `POST /api/strangers-camp/inquire` | External Client / System Caller | 96.56% |
| `UC-081` | Create / Submit Submit Form | `src` | `POST /api/submit-form` | External Client / System Caller | 98.38% |
| `UC-082` | UI Workflow: Contact | `src` | `Frontend Component `contact.astro`` | End User (Browser) | 50.36% |
| `UC-083` | UI Workflow: [slug] | `src` | `Frontend Component `[slug].astro`` | End User (Browser) | 51.5% |
| `UC-084` | UI Workflow: Health | `src` | `Frontend Component `health.ts`` | End User (Browser) | 92.65% |
| `UC-085` | UI Workflow: [...path] | `src` | `Frontend Component `[...path].ts`` | End User (Browser) | 83.34% |
| `UC-086` | UI Workflow: Index | `src` | `Frontend Component `index.astro`` | End User (Browser) | 61.02% |
| `UC-087` | UI Workflow: Privacy Policy | `src` | `Frontend Component `privacy-policy.astro`` | End User (Browser) | 59.55% |
| `UC-088` | UI Workflow: Responsible Travel | `src` | `Frontend Component `responsible-travel.astro`` | End User (Browser) | 53.3% |
| `UC-089` | UI Workflow: [slug] | `src` | `Frontend Component `[slug].astro`` | End User (Browser) | 55.42% |
| `UC-090` | UI Workflow: Index | `src` | `Frontend Component `index.astro`` | End User (Browser) | 58.23% |
| `UC-091` | UI Workflow: [slug] | `src` | `Frontend Component `[slug].astro`` | End User (Browser) | 53.77% |
| `UC-092` | UI Workflow: Index | `src` | `Frontend Component `index.astro`` | End User (Browser) | 71.51% |
| `UC-093` | Container Runtime: Root | `root` | `Docker ENTRYPOINT/CMD `["/sbin/tini", "--"]`` | Container Orchestrator / Runtime | 100.0% |

---

## 8. Appendix — Managed Service Onboarding Metrics
### Top PageRank Centrality Nodes
| Node ID | PageRank Score |
| :--- | :---: |
| `hierarchy:Data` | 0.00364 |
| `layer:Data_Persistence` | 0.00364 |
| `fn:ref:setTimeout` | 0.00234 |
| `hierarchy:Business` | 0.0023 |
| `db:users` | 0.00165 |
| `db:destinations` | 0.00154 |
| `db:tours` | 0.00111 |
| `db:advisors` | 0.001 |
| `layer:Business_Service` | 0.00095 |
| `hierarchy:Configuration` | 0.00082 |
| `fn:ref:String` | 0.00078 |
| `fn:src/lib/sanitize.ts:sanitizeString:6` | 0.00075 |
| `db:curated` | 0.00073 |
| `db:currency_rates` | 0.00071 |
| `fn:ref:window.location.reload` | 0.00066 |

### Module Blast Radius & Average Complexity
| Module | Blast Radius (Nodes) | Avg Max Cyclomatic Complexity |
| :--- | :---: | :---: |
| `root` | 229 | 2.38 |
| `schema` | 53 | 1.0 |
| `scripts` | 1252 | 4.86 |
| `src` | 8593 | 11.8 |
