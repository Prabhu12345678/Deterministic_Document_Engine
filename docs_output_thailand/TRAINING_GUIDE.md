# Developer Training & Onboarding Guide: ThailandHolidays_Codex

- **Modules:** 4 | **Source Files:** 120 | **Business Use Cases:** 92 | **Confidence Score:** **88.01%**

---

## 1. Recommended Day-1 Reading Order
1. **Architecture Big Picture:** Read `HLD.html` (or `HLD.md`) for the system overview, UML Use Case, ER/Table, and Component diagrams.
2. **Core Entry Points & APIs:** Start with these highest-impact modules (ranked by Knowledge Graph centrality & blast radius):
- **`src`** (json, tsx, typescript · Astro, Auth/Security (JWT/OTP/SMTP), Config (JSON), SQLite (better-sqlite3), Zod Validation · 93 files · Blast Radius: 8474)
- **`scripts`** (bash, javascript · Astro, Auth/Security (JWT/OTP/SMTP), React/Next.js, SQLite (better-sqlite3) · 18 files · Blast Radius: 538)
- **`root`** (docker_compose, dockerfile, env, javascript, json, python · Astro, Config (ENV), Config (JSON), Docker, Docker Compose · 8 files · Blast Radius: 152)
- **`schema`** (sql · Standard · 1 files · Blast Radius: 53)

3. **Data Model & Lifecycles:** Inspect the ER diagram and database entities: advisors, currency_rates, destinations, guides, idx_currency_rates_active, idx_currency_rates_code, idx_destinations_country, idx_destinations_featured, idx_destinations_region, idx_guides_published, idx_inquiries_email, idx_inquiries_ref, idx_inquiries_status, idx_itinerary_tour, idx_reviews_featured, idx_reviews_tour, idx_site_content_category, idx_strangers_camp_details_slug, idx_strangers_camp_inquiries_ref, idx_strangers_camp_inquiries_status, idx_tours_active, idx_tours_duration, idx_tours_featured, idx_tours_theme, inquiries, inquiries_v2, itinerary_days, newsletter_subscriptions, reviews, seasonal_highlights, site_content, strangers_camp_details, strangers_camp_inquiries, strangers_camp_inquiries_v2, tours, tours_new, travel_themes, users.
4. **Module Deep Dives:** Open the individual module LLDs under `modules/`.

---

## 2. Core Business Rules Every Engineer Must Know

| Rule ID | Module | Plain-English Policy | Source |
| :--- | :--- | :--- | :--- |
| `BR-001` | `src` | Reject request when secret.includes('route26_default_secure_jwt_secret') — Error: "SECURITY ERROR: Default placeholder JWT_SECRET cannot be used in production. Please configure a unique, cryptographically secure JWT_SECRET.". | `src/lib/auth.ts:213` |
| `BR-002` | `src` | Reject request when code.trim().toUpperCase() === 'INR' — Error: "Cannot delete base currency". | `src/lib/currency.ts:363` |
| `BR-003` | `src` | Reject request when existing?.is_base — Error: "Cannot delete base currency". | `src/lib/currency.ts:370` |
| `BR-004` | `src` | Reject request when !name — Error: "Designer Name is required.". | `src/lib/designers.ts:370` |
| `BR-005` | `src` | Reject request when !inserted — Error: "Failed to retrieve newly created designer.". | `src/lib/designers.ts:447` |
| `BR-006` | `src` | Reject request when !name — Error: "Designer Name cannot be empty.". | `src/lib/designers.ts:463` |
| `BR-007` | `src` | Reject request when !updated — Error: "Failed to retrieve updated designer.". | `src/lib/designers.ts:548` |
| `BR-008` | `src` | Reject request when !sessionCookie — Error: "/admin/login". | `src/middleware.ts:12` |
| `BR-009` | `src` | Reject request when !payload — Error: "/admin/login". | `src/middleware.ts:16` |
| `BR-010` | `src` | Reject request when pathname === '/admin/force-password-reset' — Error: "/admin/dashboard". | `src/middleware.ts:167` |
| `BR-011` | `src` | Reject request when !admin — Error: "/admin/login". | `src/pages/admin/currencies.astro:9` |
| `BR-012` | `src` | Reject request when adminRole !== 'super_admin' — Error: "/admin/dashboard?forbidden=1". | `src/pages/admin/currencies.astro:14` |
| `BR-013` | `src` | Reject request when !admin — Error: "/admin/login". | `src/pages/admin/designers.astro:8` |
| `BR-014` | `src` | Reject request when !sessionCookie — Error: "/admin/login". | `src/pages/admin/force-password-reset.astro:6` |
| `BR-015` | `src` | Reject request when !admin — Error: "/admin/login". | `src/pages/admin/reviews.astro:10` |



---

## 3. Complexity & Risk Hotspots (Handle With Extra Care)

- High complexity in `scripts.generatePdf` (`scripts/generate-client-testing-pdf.js:28`, CC=24).
- High complexity in `src.canAccessRoute` (`src/lib/auth.ts:75`, CC=19).
- High complexity in `src.getDbDestinationBySlug` (`src/lib/cms-db.ts:241`, CC=18).
- High complexity in `src.getDbDestinationById` (`src/lib/cms-db.ts:283`, CC=18).
- High complexity in `src.createDbDestination` (`src/lib/cms-db.ts:326`, CC=34).
- High complexity in `src.updateDbDestination` (`src/lib/cms-db.ts:414`, CC=31).
- High complexity in `src.ensureTourContentSeeded` (`src/lib/cms-db.ts:557`, CC=21).
- High complexity in `src.getDbTourBySlug` (`src/lib/cms-db.ts:863`, CC=17).
- High complexity in `src.createDbTour` (`src/lib/cms-db.ts:914`, CC=37).
- High complexity in `src.updateDbTour` (`src/lib/cms-db.ts:994`, CC=37).
- High complexity in `src.getDbStrangersCampById` (`src/lib/cms-db.ts:1818`, CC=26).
- High complexity in `src.transaction_cb_1960` (`src/lib/cms-db.ts:1960`, CC=29).
- High complexity in `src.saveDbCurrencyRate` (`src/lib/currency.ts:263`, CC=29).
- High complexity in `src.detectCurrencyFromRequest` (`src/lib/currency.ts:421`, CC=56).
- High complexity in `src.mapRowToDesigner` (`src/lib/designers.ts:289`, CC=17).
- High complexity in `src.createDbDesigner` (`src/lib/designers.ts:365`, CC=28).
- High complexity in `src.updateDbDesigner` (`src/lib/designers.ts:453`, CC=33).
- High complexity in `src.createDbReview` (`src/lib/reviews.ts:358`, CC=23).
- High complexity in `src.updateDbReview` (`src/lib/reviews.ts:413`, CC=26).
- High complexity in `src.defineMiddleware_admin` (`src/middleware.ts:5`, CC=41).
- High complexity in `src.refreshHighlightsUI` (`src/pages/admin/destinations/edit.astro:1203`, CC=20).
- High complexity in `src.saveDestinationStudio` (`src/pages/admin/destinations/edit.astro:1559`, CC=45).
- High complexity in `src.applyTourFilters` (`src/pages/admin/tours.astro:1227`, CC=23).
- High complexity in `src.POST` (`src/pages/api/admin/currencies/index.ts:32`, CC=21).
- High complexity in `src.PUT` (`src/pages/api/admin/currencies/index.ts:107`, CC=28).
- High complexity in `src.POST` (`src/pages/api/admin/designers.ts:47`, CC=28).
- High complexity in `src.POST` (`src/pages/api/admin/destinations.ts:72`, CC=37).
- High complexity in `src.PUT` (`src/pages/api/admin/destinations.ts:154`, CC=42).
- High complexity in `src.POST` (`src/pages/api/admin/reviews.ts:62`, CC=39).
- High complexity in `src.PUT` (`src/pages/api/admin/reviews.ts:140`, CC=53).
- High complexity in `src.POST` (`src/pages/api/admin/strangers-camp/index.ts:70`, CC=31).
- High complexity in `src.PUT` (`src/pages/api/admin/strangers-camp/index.ts:125`, CC=31).
- High complexity in `src.PUT` (`src/pages/api/admin/themes.ts:85`, CC=18).
- High complexity in `src.POST` (`src/pages/api/admin/tours.ts:92`, CC=39).
- High complexity in `src.PUT` (`src/pages/api/admin/tours.ts:190`, CC=43).
- High complexity in `src.POST` (`src/pages/api/admin/update-status.ts:5`, CC=20).
- High complexity in `src.POST` (`src/pages/api/admin/upload.ts:17`, CC=61).
- High complexity in `src.PUT` (`src/pages/api/admin/users/[id].ts:5`, CC=16).
- High complexity in `src.POST` (`src/pages/api/auth/login.ts:6`, CC=30).
- High complexity in `src.POST` (`src/pages/api/strangers-camp/inquire.ts:10`, CC=21).
- High complexity in `src.POST` (`src/pages/api/submit-form.ts:20`, CC=90).
- Container/supply-chain risk: Unpinned Compose service image 'caddy:2.8.4-alpine' for service 'caddy' without '@sha256:' digest in docker-compose.yml
- Container/supply-chain risk: Unpinned Docker base image 'node:22-alpine' without '@sha256:' digest in Dockerfile



---

## 4. Role-Based Onboarding Tracks

### Backend / API Engineer
- Start with API module(s): src.
- Review 21 lifted business rule(s) and data entities: advisors, currency_rates, destinations, guides, idx_currency_rates_active, idx_currency_rates_code, idx_destinations_country, idx_destinations_featured.
- Walk the Guided Call-Trace Labs below from HTTP trigger to leaf DB/return statements.


### Frontend / UI Engineer
- Inspect UI module(s): src.
- Review USER_MANUAL.html for user-facing workflows, form rules, and validation messages.


### DevOps / SRE
- Review 1 Dockerfile(s) and 1 Compose file(s) in HLD.html.
- Verify required environment variables: ADMIN_EMAIL, ADMIN_PASSWORD, DATABASE_PATH, DEV, EMAIL_HOURLY_CAP, EMAIL_RECIPIENT_COOLDOWN_MS, INQUIRY_RATE_LIMIT_MAX, JWT_EXPIRY.
- Address 2 container/supply-chain finding(s) listed in Hotspots.


### QA & Support
- Use USER_MANUAL.html Section 6 for exact validation error messages and FAQs.
- Prioritize regression tests around high-complexity functions listed in Section 3.




---

## 5. Guided Call-Trace Labs (Entry → Leaf Statement)

### Lab 1: UC-001: UI Workflow: Destination Card
- **Trigger:** `Frontend Component `DestinationCard.astro`` (`src/components/DestinationCard.astro`)
- **Walk these exact code frames:**
1. `src.slice_cb_81 (UI / Presentation Layer, src/components/DestinationCard.astro:81–83)`



### Lab 2: UC-002: UI Workflow: Destination Grid
- **Trigger:** `Frontend Component `DestinationGrid.astro`` (`src/components/DestinationGrid.astro`)
- **Walk these exact code frames:**
1. `src.isStrangersCamp (UI / Presentation Layer, src/components/DestinationGrid.astro:19–36)`


- **Verify terminal/leaf outcome:** `src.isStrangersCamp` L26 [return]: Returns result to caller: return (


### Lab 3: UC-003: UI Workflow: Header
- **Trigger:** `Frontend Component `Header.astro`` (`src/components/Header.astro`)
- **Walk these exact code frames:**
1. `src.find_cb_35 (UI / Presentation Layer, src/components/Header.astro:35–35)`



### Lab 4: UC-004: UI Workflow: Journey Wizard
- **Trigger:** `Frontend Component `JourneyWizard.astro`` (`src/components/JourneyWizard.astro`)
- **Walk these exact code frames:**
1. `src.filter_cb_17 (UI / Presentation Layer, src/components/JourneyWizard.astro:17–17)`



### Lab 5: UC-005: UI Workflow: Reviews Section
- **Trigger:** `Frontend Component `ReviewsSection.astro`` (`src/components/ReviewsSection.astro`)
- **Walk these exact code frames:**
1. `src.map_cb_88 (UI / Presentation Layer, src/components/ReviewsSection.astro:88–135)`





---

## 6. Knowledge-Check Quiz (Generated From Live Codebase)

**Q1. What condition triggers business rule `BR-001` in `src`?**
> **Answer:** Reject request when secret.includes('route26_default_secure_jwt_secret') — Error: "SECURITY ERROR: Default placeholder JWT_SECRET cannot be used in production. Please configure a unique, cryptographically secure JWT_SECRET.". (Source: `src/lib/auth.ts:213`).

**Q2. What condition triggers business rule `BR-002` in `src`?**
> **Answer:** Reject request when code.trim().toUpperCase() === 'INR' — Error: "Cannot delete base currency". (Source: `src/lib/currency.ts:363`).

**Q3. What condition triggers business rule `BR-003` in `src`?**
> **Answer:** Reject request when existing?.is_base — Error: "Cannot delete base currency". (Source: `src/lib/currency.ts:370`).

**Q4. What state transition is defined for entity `inquiries`?**
> **Answer:** `ANY` → `ARCHIVED` triggered by `SQL UPDATE in scripts/retention-core.mjs`.

**Q5. What state transition is defined for entity `strangers_camp_inquiries`?**
> **Answer:** `ANY` → `ARCHIVED` triggered by `SQL UPDATE in scripts/retention-core.mjs`.
