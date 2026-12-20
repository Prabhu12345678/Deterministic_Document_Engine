# Developer Training & Onboarding Guide: Route26

- **Modules:** 5 | **Source Files:** 60 | **Business Use Cases:** 24 | **Confidence Score:** **72.84%**

---

## 1. Recommended Day-1 Reading Order
1. **Architecture Big Picture:** Read `HLD.html` (or `HLD.md`) for the system overview, UML Use Case, ER/Table, and Component diagrams.
2. **Core Entry Points & APIs:** Start with these highest-impact modules (ranked by Knowledge Graph centrality & blast radius):
- **`src`** (json, tsx, typescript · Astro, Config (JSON), React/Next.js · 39 files · Blast Radius: 638)
- **`workers`** (env, json, toml, typescript · Astro, Auth/Security (JWT/OTP/SMTP), Config (ENV), Config (JSON), Config (TOML), Zod Validation · 11 files · Blast Radius: 484)
- **`root`** (env, javascript, json, toml · Astro, Config (ENV), Config (JSON), Config (TOML) · 7 files · Blast Radius: 17)
- **`public`** (yaml · Standard · 2 files · Blast Radius: 4)
- **`.claude`** (json · Config (JSON) · 1 files · Blast Radius: 3)

3. **Data Model & Lifecycles:** Inspect the ER diagram and database entities: admin_users, form_configs, form_submissions, rate_limits.
4. **Module Deep Dives:** Open the individual module LLDs under `modules/`.

---

## 2. Core Business Rules Every Engineer Must Know

No explicit guard/threshold rules were extracted from this snapshot.


---

## 3. Complexity & Risk Hotspots (Handle With Extra Care)

- High complexity in `src.submitForm` (`src/lib/form-providers.ts:257`, CC=20).
- High complexity in `workers.post_api_forms_formType` (`workers/form-handler/src/index.ts:105`, CC=24).



---

## 4. Role-Based Onboarding Tracks

### Backend / API Engineer
- Start with API module(s): workers.
- Review 0 lifted business rule(s) and data entities: admin_users, form_configs, form_submissions, rate_limits.
- Walk the Guided Call-Trace Labs below from HTTP trigger to leaf DB/return statements.


### Frontend / UI Engineer
- Inspect UI module(s): src.
- Review USER_MANUAL.html for user-facing workflows, form rules, and validation messages.


### DevOps / SRE
- Review 0 Dockerfile(s) and 0 Compose file(s) in HLD.html.
- Verify required environment variables: ADMIN_API_KEY, ALLOWED_ORIGINS, CUSTOM_FORM_API_KEY, CUSTOM_FORM_ENDPOINT, DATABASE_URL, DEV, FORMSPREE_ID_1, FORMSPREE_ID_2.
- Address 0 container/supply-chain finding(s) listed in Hotspots.


### QA & Support
- Use USER_MANUAL.html Section 6 for exact validation error messages and FAQs.
- Prioritize regression tests around high-complexity functions listed in Section 3.




---

## 5. Guided Call-Trace Labs (Entry → Leaf Statement)

### Lab 1: UC-001: UI Workflow: Camps Section
- **Trigger:** `Frontend Component `CampsSection.astro`` (`src/components/CampsSection.astro`)
- **Walk these exact code frames:**
1. `src.c (UI / Presentation Layer, src/components/CampsSection.astro:34–34)`



### Lab 2: UC-002: UI Workflow: Step1 Destination
- **Trigger:** `Frontend Component `Step1Destination.astro`` (`src/components/Step1Destination.astro`)
- **Walk these exact code frames:**
1. `src.dest (UI / Presentation Layer, src/components/Step1Destination.astro:38–63)`



### Lab 3: UC-003: UI Workflow: Step2 Dates
- **Trigger:** `Frontend Component `Step2Dates.astro`` (`src/components/Step2Dates.astro`)
- **Walk these exact code frames:**
1. `src.option (UI / Presentation Layer, src/components/Step2Dates.astro:25–63)`



### Lab 4: UC-004: UI Workflow: Step3 Travelers
- **Trigger:** `Frontend Component `Step3Travelers.astro`` (`src/components/Step3Travelers.astro`)
- **Walk these exact code frames:**
1. `src.Counter (UI / Presentation Layer, src/components/Step3Travelers.astro:38–68)`


- **Verify terminal/leaf outcome:** `src.Counter` L39 [return]: Returns result to caller: return (


### Lab 5: UC-005: UI Workflow: Step4 Accommodation
- **Trigger:** `Frontend Component `Step4Accommodation.astro`` (`src/components/Step4Accommodation.astro`)
- **Walk these exact code frames:**
1. `src.acc (UI / Presentation Layer, src/components/Step4Accommodation.astro:50–100)`





---

## 6. Knowledge-Check Quiz (Generated From Live Codebase)

**Q1. Which language(s) and framework(s) power module `.claude`?**
> **Answer:** Languages: json; Frameworks: Config (JSON).
