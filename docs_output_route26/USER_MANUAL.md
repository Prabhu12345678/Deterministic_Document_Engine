# End-User Manual: Route26

## 1. Welcome & Product Overview
A production-ready, highly configurable, and bulletproof secure lead-generation travel website built with modern Jamstack architecture. 1. Destination Selection - 14 destinations + "Other" with text input Static reverse-analysis of `Route26` reveals a business domain centered on admin_users, form_configs, form_submissions, rate_limits, delivering capabilities including: UI Workflow: Camps Section, UI Workflow: Step1 Destination, UI Workflow: Step2 Dates, UI Workflow: Step3 Travelers, UI Workflow: Step4 Accommodation, UI Workflow: Step5 Details, UI Workflow: Step6 Lead Capture, UI Workflow: Theme Provider, UI Workflow: Travel Form, UI Workflow: Layout.

- **Modules:** 5 | **User-Facing Workflows:** 24 | **Validation Rules:** 0

---

## 2. User Roles & Permissions
| Role / Actor | Workflows Accessible | Example Actions |
| :--- | :---: | :--- |
| **End User (Browser)** | 15 | UI Workflow: Camps Section, UI Workflow: Step1 Destination, UI Workflow: Step2 Dates, UI Workflow: Step3 Travelers |
| **External Client / System Caller** | 9 | Get Health, Post Api Forms Form Type, Get Api Admin Submissions, Get Api Admin Submissions Id |


---

## 3. Getting Started & Environment Setup

Required/supported environment variable **names** (configure values securely; secrets are never shown here):
- ADMIN_API_KEY, ALLOWED_ORIGINS, CUSTOM_FORM_API_KEY, CUSTOM_FORM_ENDPOINT, DATABASE_URL, DEV, FORMSPREE_ID_1, FORMSPREE_ID_2, FORMSPREE_ID_3, FROM_EMAIL, FROM_NAME, GOOGLE_FORMS_WEBHOOK_URL, RATE_LIMIT_KV, RATE_LIMIT_MAX, RESEND_API_KEY, WEB3FORMS_KEY_1



**Health Check Endpoints:**
- `GET /health`



---

## 4. Feature & Workflow Guides

### UC-001: UI Workflow: Camps Section
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `CampsSection.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `CampsSection.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-002: UI Workflow: Step1 Destination
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `Step1Destination.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `Step1Destination.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-003: UI Workflow: Step2 Dates
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `Step2Dates.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `Step2Dates.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-004: UI Workflow: Step3 Travelers
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `Step3Travelers.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `Step3Travelers.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-005: UI Workflow: Step4 Accommodation
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `Step4Accommodation.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `Step4Accommodation.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-006: UI Workflow: Step5 Details
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `Step5Details.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `Step5Details.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-007: UI Workflow: Step6 Lead Capture
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `Step6LeadCapture.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `Step6LeadCapture.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-008: UI Workflow: Theme Provider
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `ThemeProvider.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `ThemeProvider.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-009: UI Workflow: Travel Form
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `TravelForm.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `TravelForm.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-010: UI Workflow: Layout
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `Layout.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `Layout.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-011: UI Workflow: About
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `about.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `about.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-012: UI Workflow: Camp
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `camp.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `camp.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-013: UI Workflow: Contact
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `contact.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `contact.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-014: UI Workflow: Destinations
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `destinations.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `destinations.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-015: UI Workflow: Index
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `index.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `index.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-016: Get Health
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /health`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `workers.get_health` (CC=1)

- **Expected Result:** Returns deterministic response to caller


### UC-017: Post Api Forms Form Type
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/forms/:formType`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `workers.post_api_forms_formType` (CC=24)
1. Execute `workers.getClientIdentifier` (CC=5)
1. Execute `workers.checkRateLimit` (CC=9)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.hashIP` (CC=2)

- **Expected Result:** State mutation via `db
    .insert` in `post_api_forms_formType`; State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`


### UC-018: Get Api Admin Submissions
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/submissions`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `workers.get_api_admin_submissions` (CC=10)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)

- **Expected Result:** State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`${formSubmissions.createdAt} <= ${new Date` in `get_api_admin_submissions`; State mutation via `sql`${formSubmissions.createdAt} >= ${new Date` in `get_api_admin_submissions`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`


### UC-019: Get Api Admin Submissions Id
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/submissions/:id`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `workers.get_api_admin_submissions_id` (CC=2)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)

- **Expected Result:** State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`


### UC-020: Patch Api Admin Submissions Id
- **Who can use this:** External Client / System Caller
- **How to start:** `PATCH /api/admin/submissions/:id`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `workers.patch_api_admin_submissions_id` (CC=4)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)

- **Expected Result:** State mutation via `db
    .update` in `patch_api_admin_submissions_id`; State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`


### UC-021: Get Api Admin Forms
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/forms`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `workers.get_api_admin_forms` (CC=1)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)

- **Expected Result:** State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`


### UC-022: Post Api Admin Forms
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/forms`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `workers.post_api_admin_forms` (CC=7)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)

- **Expected Result:** State mutation via `db
    .insert` in `post_api_admin_forms`; State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`


### UC-023: Get Api Admin Stats
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/stats`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `workers.get_api_admin_stats` (CC=6)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)

- **Expected Result:** State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`


### UC-024: Post Api Webhooks Google Forms
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/webhooks/google-forms`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `workers.post_api_webhooks_google_forms` (CC=3)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)

- **Expected Result:** State mutation via `db
      .update` in `post_api_webhooks_google_forms`; State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`



---

## 5. Status & Lifecycle Guide

No explicit status lifecycle transitions were detected in this codebase snapshot.


---

## 6. Validation & Error Message Reference

No explicit validation error messages were extracted.


---

## 7. Troubleshooting & FAQ

**Q: How do I verify the application is up and running?**
A: Call the health check endpoint(s): GET /health.

**Q: Why might startup or external integrations fail?**
A: Verify all required environment variables are configured: ADMIN_API_KEY, ALLOWED_ORIGINS, CUSTOM_FORM_API_KEY, CUSTOM_FORM_ENDPOINT, DATABASE_URL, DEV, FORMSPREE_ID_1, FORMSPREE_ID_2, FORMSPREE_ID_3, FROM_EMAIL.
