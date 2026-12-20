# End-User Manual: ThailandHolidays_Codex

## 1. Welcome & Product Overview
Personalized private experiential journeys, destination guides, Strangers Camp retreats, and a role-based Admin Console built with Astro 7 (SSR), Node.js, and SQLite (WAL mode). ├── src/ Static reverse-analysis of `ThailandHolidays_Codex` reveals a business domain centered on advisors, currency_rates, destinations, guides, idx_currency_rates_active, idx_currency_rates_code, idx_destinations_country, idx_destinations_featured, delivering capabilities including: UI Workflow: Destination Card, UI Workflow: Destination Grid, UI Workflow: Header, UI Workflow: Journey Wizard, UI Workflow: Reviews Section, UI Workflow: Themed Tours Section, UI Workflow: Travel Advisor Section, UI Workflow: Trust Grid, UI Workflow: Tours, UI Workflow: Admin Layout.

- **Modules:** 4 | **User-Facing Workflows:** 92 | **Validation Rules:** 27

---

## 2. User Roles & Permissions
| Role / Actor | Workflows Accessible | Example Actions |
| :--- | :---: | :--- |
| **External Client / System Caller** | 51 | Get / List Admin Content, Create / Submit Admin Content, Get / List Admin Currencies, Create / Submit Admin Currencies |
| **End User (Browser)** | 41 | UI Workflow: Destination Card, UI Workflow: Destination Grid, UI Workflow: Header, UI Workflow: Journey Wizard |


---

## 3. Getting Started & Environment Setup

Required/supported environment variable **names** (configure values securely; secrets are never shown here):
- ADMIN_EMAIL, ADMIN_PASSWORD, ARTIFACT_DIR, DATABASE_PATH, DEV, EMAIL_HOURLY_CAP, EMAIL_RECIPIENT_COOLDOWN_MS, INQUIRY_RATE_LIMIT_MAX, JWT_EXPIRY, JWT_SECRET, LOGIN_RATE_LIMIT_MAX, NODE_ENV, SITE_URL, SMTP_FROM, SMTP_HOST, SMTP_PASS, SMTP_PORT, SMTP_TO, SMTP_USER, TOTP_RATE_LIMIT_MAX, VITEST




---

## 4. Feature & Workflow Guides

### UC-001: UI Workflow: Destination Card
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `DestinationCard.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `DestinationCard.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-002: UI Workflow: Destination Grid
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `DestinationGrid.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `DestinationGrid.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-003: UI Workflow: Header
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `Header.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `Header.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-004: UI Workflow: Journey Wizard
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `JourneyWizard.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `JourneyWizard.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-005: UI Workflow: Reviews Section
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `ReviewsSection.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `ReviewsSection.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-006: UI Workflow: Themed Tours Section
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `ThemedToursSection.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `ThemedToursSection.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-007: UI Workflow: Travel Advisor Section
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `TravelAdvisorSection.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `TravelAdvisorSection.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-008: UI Workflow: Trust Grid
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `TrustGrid.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `TrustGrid.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-009: UI Workflow: Tours
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `tours.ts``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `tours.ts` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-010: UI Workflow: Admin Layout
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `AdminLayout.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `AdminLayout.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-011: UI Workflow: Middleware
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `middleware.ts``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `middleware.ts` and invoke backend APIs

- **Expected Result:** Updates client UI state

- **Validation Rules to Know:**
- Reject request when !sessionCookie — Error: "/admin/login".
- Reject request when !payload — Error: "/admin/login".
- Reject request when pathname === '/admin/force-password-reset' — Error: "/admin/dashboard".



### UC-012: UI Workflow: About Us
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `about-us.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `about-us.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-013: UI Workflow: Content
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `content.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `content.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-014: UI Workflow: Currencies
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `currencies.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `currencies.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`

- **Validation Rules to Know:**
- Reject request when !admin — Error: "/admin/login".
- Reject request when adminRole !== 'super_admin' — Error: "/admin/dashboard?forbidden=1".



### UC-015: UI Workflow: Dashboard
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `dashboard.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `dashboard.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-016: UI Workflow: Designers
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `designers.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `designers.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`

- **Validation Rules to Know:**
- Reject request when !admin — Error: "/admin/login".



### UC-017: UI Workflow: Edit
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `edit.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `edit.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-018: UI Workflow: Destinations
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `destinations.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `destinations.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-019: UI Workflow: Force Password Reset
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `force-password-reset.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `force-password-reset.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`

- **Validation Rules to Know:**
- Reject request when !sessionCookie — Error: "/admin/login".



### UC-020: UI Workflow: Login
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `login.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `login.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-021: UI Workflow: Reviews
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `reviews.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `reviews.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`

- **Validation Rules to Know:**
- Reject request when !admin — Error: "/admin/login".



### UC-022: UI Workflow: Setup 2fa
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `setup-2fa.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `setup-2fa.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-023: UI Workflow: Edit
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `edit.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `edit.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-024: UI Workflow: Strangers Camp Leads
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `strangers-camp-leads.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `strangers-camp-leads.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`

- **Validation Rules to Know:**
- Reject request when !admin — Error: "/admin/login".



### UC-025: UI Workflow: Strangers Camp
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `strangers-camp.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `strangers-camp.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`

- **Validation Rules to Know:**
- Reject request when !admin — Error: "/admin/login".



### UC-026: UI Workflow: Themes
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `themes.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `themes.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-027: UI Workflow: Edit
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `edit.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `edit.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-028: UI Workflow: Tours
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `tours.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `tours.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-029: UI Workflow: Users
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `users.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `users.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`

- **Validation Rules to Know:**
- Reject request when effectiveRole !== 'super_admin' — Error: "/admin/dashboard?forbidden=1".



### UC-030: UI Workflow: Verify 2fa
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `verify-2fa.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `verify-2fa.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`

- **Validation Rules to Know:**
- Reject request when !preAuthCookie — Error: "/admin/login".



### UC-031: Get / List Admin Content
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/content`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.GET` (CC=4)
1. Execute `src.getContentList` (CC=4)
1. Execute `src.ensureDefaultContent` (CC=2)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.getDatabase` (CC=4)

- **Expected Result:** State mutation via `insert.run` in `ensureDefaultContent`; State mutation via `insertMany` in `ensureDefaultContent`


### UC-032: Create / Submit Admin Content
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/content`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=14)
1. Execute `src.updateContentBatch` (CC=2)
1. Execute `src.getDatabase` (CC=4)

- **Expected Result:** State mutation via `insertStmt.run` in `updateContentBatch`; State mutation via `updateContentBatch` in `POST`; State mutation via `updateMap.entries` in `POST`; State mutation via `updateMap.set` in `POST`; State mutation via `updateStmt.run` in `updateContentBatch`


### UC-033: Get / List Admin Currencies
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/currencies/index`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.GET` (CC=5)
1. Execute `src.getDbCurrencyRates` (CC=7)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initCurrencyRatesTable` (CC=7)

- **Expected Result:** State mutation via `insertStmt.run` in `initCurrencyRatesTable`


### UC-034: Create / Submit Admin Currencies
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/currencies/index`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=21)
1. Execute `src.resetDbCurrencyRates` (CC=4)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initCurrencyRatesTable` (CC=7)
1. Execute `src.getDbCurrencyRates` (CC=7)
1. Execute `src.sanitizeString` (CC=2)
1. Execute `src.saveDbCurrencyRate` (CC=29)
1. Execute `src.mapCurrencyRow` (CC=5)

- **Expected Result:** State mutation via `insertStmt.run` in `initCurrencyRatesTable`; State mutation via `insertStmt.run` in `resetDbCurrencyRates`; State mutation via `saveDbCurrencyRate` in `POST`


### UC-035: Update Admin Currencies
- **Who can use this:** External Client / System Caller
- **How to start:** `PUT /api/admin/currencies/index`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.PUT` (CC=28)
1. Execute `src.sanitizeString` (CC=2)
1. Execute `src.getDbCurrencyByCode` (CC=5)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initCurrencyRatesTable` (CC=7)
1. Execute `src.mapCurrencyRow` (CC=5)
1. Execute `src.saveDbCurrencyRate` (CC=29)

- **Expected Result:** State mutation via `insertStmt.run` in `initCurrencyRatesTable`; State mutation via `saveDbCurrencyRate` in `PUT`


### UC-036: Delete Admin Currencies
- **Who can use this:** External Client / System Caller
- **How to start:** `DELETE /api/admin/currencies/index`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.DELETE` (CC=9)
1. Execute `src.sanitizeString` (CC=2)
1. Execute `src.deleteDbCurrencyRate` (CC=8)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initCurrencyRatesTable` (CC=7)

- **Expected Result:** State mutation via `deleteDbCurrencyRate` in `DELETE`; State mutation via `insertStmt.run` in `initCurrencyRatesTable`


### UC-037: Get / List Admin Designers
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/designers`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.GET` (CC=8)
1. Execute `src.getDbDesigners` (CC=6)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initDesignersTable` (CC=7)

- **Expected Result:** State mutation via `insertStmt.run` in `initDesignersTable`


### UC-038: Create / Submit Admin Designers
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/designers`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=28)
1. Execute `src.toggleDbDesignerWhatsapp` (CC=3)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initDesignersTable` (CC=7)
1. Execute `src.getDbDesignerById` (CC=2)
1. Execute `src.mapRowToDesigner` (CC=17)
1. Execute `src.parseJsonArray` (CC=7)
1. Execute `src.formatWhatsappLink` (CC=5)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `createDbDesigner` in `POST`; State mutation via `insertStmt.run` in `initDesignersTable`; State mutation via `pending.delete` in `run`; State mutation via `updateDbDesigner` in `POST`; State mutation via `updateMany` in `reorderDbDesigners`


### UC-039: Update Admin Designers
- **Who can use this:** External Client / System Caller
- **How to start:** `PUT /api/admin/designers`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.PUT` (CC=14)
1. Execute `src.updateDbDesigner` (CC=33)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initDesignersTable` (CC=7)
1. Execute `src.getDbDesignerById` (CC=2)
1. Execute `src.mapRowToDesigner` (CC=17)
1. Execute `src.parseJsonArray` (CC=7)
1. Execute `src.formatWhatsappLink` (CC=5)

- **Expected Result:** State mutation via `insertStmt.run` in `initDesignersTable`; State mutation via `updateDbDesigner` in `PUT`


### UC-040: Delete Admin Designers
- **Who can use this:** External Client / System Caller
- **How to start:** `DELETE /api/admin/designers`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.DELETE` (CC=11)
1. Execute `src.getDbDesignerById` (CC=2)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initDesignersTable` (CC=7)
1. Execute `src.mapRowToDesigner` (CC=17)
1. Execute `src.parseJsonArray` (CC=7)
1. Execute `src.formatWhatsappLink` (CC=5)
1. Execute `src.cleanWhatsappNumber` (CC=2)

- **Expected Result:** State mutation via `deleteDbDesigner` in `DELETE`; State mutation via `insertStmt.run` in `initDesignersTable`


### UC-041: Get / List Admin Destinations
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/destinations`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.GET` (CC=13)
1. Execute `src.getDbDestinationBySlug` (CC=18)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.parseJsonArray` (CC=7)
1. Execute `src.getDbDestinations` (CC=14)
1. Execute `src.ensureDestinationPriceColumn` (CC=4)
1. Execute `src.getDbDestinations` (CC=14)

- **Expected Result:** Returns deterministic response to caller


### UC-042: Create / Submit Admin Destinations
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/destinations`
- **Before you begin:** Guard rule in createDbDestination: if (!data.country) throw new Error('Country is required');; Guard rule in createDbDestination: if (!data.name) throw new Error('Destination name is required');; Guard rule in createDbDestination: if (!data.region) throw new Error('State/Region is required');; Guard rule in createDbDestination: if (!slug) throw new Error('Destination slug is required');
- **Steps:**
1. Execute `src.POST` (CC=37)
1. Execute `src.createDbDestination` (CC=34)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.ensureDestinationPriceColumn` (CC=4)
1. Execute `scripts.run` (CC=9)
1. Execute `scripts.send` (CC=2)
1. Execute `src.getDbDestinationBySlug` (CC=18)
1. Execute `src.parseJsonArray` (CC=7)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `createDbDestination` in `POST`; State mutation via `pending.delete` in `run`


### UC-043: Update Admin Destinations
- **Who can use this:** External Client / System Caller
- **How to start:** `PUT /api/admin/destinations`
- **Before you begin:** Guard rule in updateDbDestination: if (!existing) throw new Error(`Destination not found: ${idOrSlug}`);
- **Steps:**
1. Execute `src.PUT` (CC=42)
1. Execute `src.reorderDbDestinations` (CC=1)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.toggleDbDestinationActive` (CC=7)
1. Execute `scripts.run` (CC=9)
1. Execute `scripts.send` (CC=2)
1. Execute `src.updateDbDestination` (CC=31)
1. Execute `src.ensureDestinationPriceColumn` (CC=4)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `pending.delete` in `run`; State mutation via `updateDbDestination` in `PUT`; State mutation via `updateStmt.run` in `reorderDbDestinations`


### UC-044: Delete Admin Destinations
- **Who can use this:** External Client / System Caller
- **How to start:** `DELETE /api/admin/destinations`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.DELETE` (CC=11)
1. Execute `src.deleteDbDestination` (CC=2)
1. Execute `src.getDatabase` (CC=4)
1. Execute `scripts.run` (CC=9)
1. Execute `scripts.send` (CC=2)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `deleteDbDestination` in `DELETE`; State mutation via `pending.delete` in `run`


### UC-045: Modify Admin Destinations
- **Who can use this:** External Client / System Caller
- **How to start:** `PATCH /api/admin/destinations`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.PATCH` (CC=14)
1. Execute `src.toggleDbDestinationPrice` (CC=10)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.ensureDestinationPriceColumn` (CC=4)
1. Execute `src.toggleDbDestinationActive` (CC=7)
1. Execute `scripts.run` (CC=9)
1. Execute `scripts.send` (CC=2)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `pending.delete` in `run`


### UC-046: Get / List Admin Export
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/export`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.GET` (CC=13)
1. Execute `src.getDbStrangersCampInquiries` (CC=6)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initStrangersCampTables` (CC=2)
1. Execute `src.ensureInquiryRetentionSchema` (CC=1)
1. Execute `src.getDatabase` (CC=4)

- **Expected Result:** Returns deterministic response to caller


### UC-047: Create / Submit Admin Retention
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/retention`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=11)
1. Execute `src.normalizeRole` (CC=8)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.anonymizeInquiryPII` (CC=1)
1. Execute `src.runRetentionMaintenance` (CC=2)

- **Expected Result:** Returns deterministic response to caller


### UC-048: Get / List Admin Reviews
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/reviews`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.GET` (CC=9)
1. Execute `src.getDbReviewById` (CC=10)
1. Execute `src.ensureDefaultReviews` (CC=4)
1. Execute `src.ensureReviewsSchema` (CC=6)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.getDbReviews` (CC=12)

- **Expected Result:** State mutation via `insertMany` in `ensureDefaultReviews`; State mutation via `insertStmt.run` in `ensureDefaultReviews`


### UC-049: Create / Submit Admin Reviews
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/reviews`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=39)
1. Execute `src.sanitizeString` (CC=2)
1. Execute `src.sanitizeHtml` (CC=2)
1. Execute `src.createDbReview` (CC=23)
1. Execute `src.ensureReviewsSchema` (CC=6)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.getDatabase` (CC=4)
1. Execute `scripts.run` (CC=9)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `createDbReview` in `POST`; State mutation via `pending.delete` in `run`


### UC-050: Update Admin Reviews
- **Who can use this:** External Client / System Caller
- **How to start:** `PUT /api/admin/reviews`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.PUT` (CC=53)
1. Execute `src.updateDbReview` (CC=26)
1. Execute `src.ensureReviewsSchema` (CC=6)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.getDbReviewById` (CC=10)
1. Execute `src.ensureDefaultReviews` (CC=4)
1. Execute `scripts.run` (CC=9)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `insertMany` in `ensureDefaultReviews`; State mutation via `insertStmt.run` in `ensureDefaultReviews`; State mutation via `pending.delete` in `run`; State mutation via `updateDbReview` in `PUT`


### UC-051: Delete Admin Reviews
- **Who can use this:** External Client / System Caller
- **How to start:** `DELETE /api/admin/reviews`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.DELETE` (CC=8)
1. Execute `src.deleteDbReview` (CC=3)
1. Execute `src.getDatabase` (CC=4)
1. Execute `scripts.run` (CC=9)
1. Execute `scripts.send` (CC=2)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `deleteDbReview` in `DELETE`; State mutation via `pending.delete` in `run`


### UC-052: Get / List Admin Setup 2fa
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/setup-2fa`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.GET` (CC=4)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.setupTOTP` (CC=1)
1. Execute `src.generateTOTPSecret` (CC=1)
1. Execute `src.generateOTPAuthUrl` (CC=1)
1. Execute `src.generateQRCode` (CC=1)

- **Expected Result:** Returns deterministic response to caller


### UC-053: Create / Submit Admin Setup 2fa
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/setup-2fa`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=13)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.verifyTOTP` (CC=2)
1. Execute `src.isPasswordExpired` (CC=3)
1. Execute `src.signSessionJWT` (CC=6)
1. Execute `src.getJWTSecret` (CC=10)
1. Execute `src.normalizeRole` (CC=8)

- **Expected Result:** Returns deterministic response to caller


### UC-054: Get / List Admin Strangers Camp
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/strangers-camp/index`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.GET` (CC=8)
1. Execute `src.getDbStrangersCampById` (CC=26)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initStrangersCampTables` (CC=2)
1. Execute `src.ensureInquiryRetentionSchema` (CC=1)
1. Execute `src.parseJsonArray` (CC=7)
1. Execute `src.getDbStrangersCampBySlug` (CC=4)
1. Execute `src.getDbStrangersCamps` (CC=4)

- **Expected Result:** Returns deterministic response to caller


### UC-055: Create / Submit Admin Strangers Camp
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/strangers-camp/index`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=31)
1. Execute `src.saveDbStrangersCampDetails` (CC=1)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initStrangersCampTables` (CC=2)
1. Execute `src.ensureInquiryRetentionSchema` (CC=1)

- **Expected Result:** State mutation via `saveDbStrangersCampDetails` in `POST`


### UC-056: Update Admin Strangers Camp
- **Who can use this:** External Client / System Caller
- **How to start:** `PUT /api/admin/strangers-camp/index`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.PUT` (CC=31)
1. Execute `src.saveDbStrangersCampDetails` (CC=1)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initStrangersCampTables` (CC=2)
1. Execute `src.ensureInquiryRetentionSchema` (CC=1)

- **Expected Result:** State mutation via `saveDbStrangersCampDetails` in `PUT`


### UC-057: Delete Admin Strangers Camp
- **Who can use this:** External Client / System Caller
- **How to start:** `DELETE /api/admin/strangers-camp/index`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.DELETE` (CC=6)
1. Execute `src.deleteDbStrangersCamp` (CC=2)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initStrangersCampTables` (CC=2)
1. Execute `src.ensureInquiryRetentionSchema` (CC=1)

- **Expected Result:** State mutation via `deleteDbStrangersCamp` in `DELETE`


### UC-058: Modify Admin Strangers Camp
- **Who can use this:** External Client / System Caller
- **How to start:** `PATCH /api/admin/strangers-camp/index`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.PATCH` (CC=10)
1. Execute `src.toggleDbStrangersCampPrice` (CC=10)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initStrangersCampTables` (CC=2)
1. Execute `src.ensureInquiryRetentionSchema` (CC=1)

- **Expected Result:** Returns deterministic response to caller


### UC-059: Create / Submit Admin Strangers Camp Update Status
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/strangers-camp/update-status`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=10)
1. Execute `src.updateDbStrangersCampInquiryStatus` (CC=14)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initStrangersCampTables` (CC=2)
1. Execute `src.ensureInquiryRetentionSchema` (CC=1)

- **Expected Result:** State mutation via `updateDbStrangersCampInquiryStatus` in `POST`


### UC-060: Get / List Admin Themes
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/themes`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.GET` (CC=8)
1. Execute `src.getThemeWithDestinationsAndJourneys` (CC=2)
1. Execute `src.getDbThemeBySlug` (CC=2)
1. Execute `src.getDbThemes` (CC=6)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.getDbDestinations` (CC=14)
1. Execute `src.ensureDestinationPriceColumn` (CC=4)
1. Execute `src.getDbTours` (CC=14)

- **Expected Result:** State mutation via `saveDbTourItinerary` in `ensureTourContentSeeded`


### UC-061: Create / Submit Admin Themes
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/themes`
- **Before you begin:** Guard rule in createDbTheme: if (!data.name) throw new Error('Theme name is required');; Guard rule in createDbTheme: if (!slug) throw new Error('Theme slug is required');
- **Steps:**
1. Execute `src.POST` (CC=13)
1. Execute `src.createDbTheme` (CC=14)
1. Execute `src.getDatabase` (CC=4)
1. Execute `scripts.run` (CC=9)
1. Execute `scripts.send` (CC=2)
1. Execute `src.getDbThemeBySlug` (CC=2)
1. Execute `src.getDbThemes` (CC=6)
1. Execute `src.getDbDestinations` (CC=14)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `createDbTheme` in `POST`; State mutation via `pending.delete` in `run`; State mutation via `saveDbTourItinerary` in `ensureTourContentSeeded`


### UC-062: Update Admin Themes
- **Who can use this:** External Client / System Caller
- **How to start:** `PUT /api/admin/themes`
- **Before you begin:** Guard rule in updateDbTheme: if (!existing) throw new Error(`Theme not found: ${idOrSlug}`);
- **Steps:**
1. Execute `src.PUT` (CC=18)
1. Execute `src.reorderDbThemes` (CC=1)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.toggleDbThemeActive` (CC=7)
1. Execute `scripts.run` (CC=9)
1. Execute `scripts.send` (CC=2)
1. Execute `src.updateDbTheme` (CC=10)
1. Execute `src.getDbThemeBySlug` (CC=2)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `pending.delete` in `run`; State mutation via `saveDbTourItinerary` in `ensureTourContentSeeded`; State mutation via `updateDbTheme` in `PUT`; State mutation via `updateStmt.run` in `reorderDbThemes`


### UC-063: Delete Admin Themes
- **Who can use this:** External Client / System Caller
- **How to start:** `DELETE /api/admin/themes`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.DELETE` (CC=11)
1. Execute `src.deleteDbTheme` (CC=2)
1. Execute `src.getDatabase` (CC=4)
1. Execute `scripts.run` (CC=9)
1. Execute `scripts.send` (CC=2)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `deleteDbTheme` in `DELETE`; State mutation via `pending.delete` in `run`


### UC-064: Get / List Admin Tours
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/tours`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.GET` (CC=12)
1. Execute `src.getDbTourById` (CC=12)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.ensureTourColumns` (CC=4)
1. Execute `src.parseJsonArray` (CC=7)
1. Execute `src.getDbTourBySlug` (CC=17)
1. Execute `src.getDbTours` (CC=14)
1. Execute `src.ensureTourContentSeeded` (CC=21)

- **Expected Result:** State mutation via `saveDbTourItinerary` in `ensureTourContentSeeded`


### UC-065: Create / Submit Admin Tours
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/tours`
- **Before you begin:** Guard rule in createDbTour: if (!data.title) throw new Error('Tour title is required');; Guard rule in createDbTour: if (!slug) throw new Error('Tour slug is required');
- **Steps:**
1. Execute `src.POST` (CC=39)
1. Execute `src.parseItineraryDays` (CC=2)
1. Execute `src.createDbTour` (CC=37)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.ensureTourColumns` (CC=4)
1. Execute `scripts.run` (CC=9)
1. Execute `scripts.send` (CC=2)
1. Execute `src.saveDbTourItinerary` (CC=1)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `createDbTour` in `POST`; State mutation via `insertStmt.run` in `saveDbTourItinerary`; State mutation via `pending.delete` in `run`; State mutation via `saveDbTourItinerary` in `createDbTour`


### UC-066: Update Admin Tours
- **Who can use this:** External Client / System Caller
- **How to start:** `PUT /api/admin/tours`
- **Before you begin:** Guard rule in updateDbTour: if (!existing) throw new Error(`Tour not found: ${idOrSlug}`);
- **Steps:**
1. Execute `src.PUT` (CC=43)
1. Execute `src.reorderDbTours` (CC=1)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.toggleDbTourActive` (CC=7)
1. Execute `scripts.run` (CC=9)
1. Execute `scripts.send` (CC=2)
1. Execute `src.updateDbTour` (CC=37)
1. Execute `src.ensureTourColumns` (CC=4)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `insertStmt.run` in `saveDbTourItinerary`; State mutation via `pending.delete` in `run`; State mutation via `saveDbTourItinerary` in `updateDbTour`; State mutation via `updateDbTour` in `PUT`; State mutation via `updateStmt.run` in `reorderDbTours`


### UC-067: Delete Admin Tours
- **Who can use this:** External Client / System Caller
- **How to start:** `DELETE /api/admin/tours`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.DELETE` (CC=11)
1. Execute `src.deleteDbTour` (CC=2)
1. Execute `src.getDatabase` (CC=4)
1. Execute `scripts.run` (CC=9)
1. Execute `scripts.send` (CC=2)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `deleteDbTour` in `DELETE`; State mutation via `pending.delete` in `run`


### UC-068: Modify Admin Tours
- **Who can use this:** External Client / System Caller
- **How to start:** `PATCH /api/admin/tours`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.PATCH` (CC=14)
1. Execute `src.toggleDbTourPrice` (CC=9)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.ensureTourColumns` (CC=4)
1. Execute `scripts.run` (CC=9)
1. Execute `scripts.send` (CC=2)
1. Execute `src.toggleDbTourActive` (CC=7)

- **Expected Result:** Domain event published via `send` in `run`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `pending.delete` in `run`


### UC-069: Create / Submit Admin Update Status
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/update-status`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=20)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.ensureInquiryRetentionSchema` (CC=1)

- **Expected Result:** Returns deterministic response to caller


### UC-070: Create / Submit Admin Upload
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/upload`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=61)

- **Expected Result:** Returns deterministic response to caller


### UC-071: Update Admin Users By Id
- **Who can use this:** External Client / System Caller
- **How to start:** `PUT /api/admin/users/[id]`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.PUT` (CC=16)
1. Execute `src.normalizeRole` (CC=8)
1. Execute `src.getDatabase` (CC=4)

- **Expected Result:** State mutation via `AdminUserUpdateSchema.safeParse` in `PUT`; State mutation via `updates.join` in `PUT`; State mutation via `updates.push` in `PUT`


### UC-072: Delete Admin Users By Id
- **Who can use this:** External Client / System Caller
- **How to start:** `DELETE /api/admin/users/[id]`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.DELETE` (CC=9)
1. Execute `src.normalizeRole` (CC=8)
1. Execute `src.getDatabase` (CC=4)

- **Expected Result:** Returns deterministic response to caller


### UC-073: Modify Admin Users By Id
- **Who can use this:** External Client / System Caller
- **How to start:** `PATCH /api/admin/users/[id]`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.PATCH` (CC=8)
1. Execute `src.normalizeRole` (CC=8)
1. Execute `src.getDatabase` (CC=4)

- **Expected Result:** Returns deterministic response to caller


### UC-074: Get / List Admin Users
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /api/admin/users/index`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.GET` (CC=4)
1. Execute `src.normalizeRole` (CC=8)
1. Execute `src.getDatabase` (CC=4)

- **Expected Result:** Returns deterministic response to caller


### UC-075: Create / Submit Admin Users
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/users/index`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=9)
1. Execute `src.normalizeRole` (CC=8)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.hashPassword` (CC=1)

- **Expected Result:** State mutation via `AdminUserCreateSchema.safeParse` in `POST`


### UC-076: Create / Submit Admin Users Reset Password
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/admin/users/reset-password`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=7)
1. Execute `src.normalizeRole` (CC=8)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.hashPassword` (CC=1)

- **Expected Result:** Returns deterministic response to caller


### UC-077: Create / Submit Auth Change Password
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/auth/change-password`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=13)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.verifyPassword` (CC=1)
1. Execute `src.hashPassword` (CC=1)
1. Execute `src.signSessionJWT` (CC=6)
1. Execute `src.getJWTSecret` (CC=10)
1. Execute `src.normalizeRole` (CC=8)

- **Expected Result:** Returns deterministic response to caller


### UC-078: Create / Submit Auth Login
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/auth/login`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=30)
1. Execute `src.getClientIp` (CC=7)
1. Execute `src.checkRateLimit` (CC=9)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.verifyPassword` (CC=1)
1. Execute `src.getLockoutTime` (CC=1)
1. Execute `src.signPreAuthJWT` (CC=1)
1. Execute `src.getJWTSecret` (CC=10)

- **Expected Result:** State mutation via `buckets.delete` in `checkRateLimit`; State mutation via `cookies.delete` in `POST`


### UC-079: Create / Submit Auth Verify Totp
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/auth/verify-totp`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=21)
1. Execute `src.verifyPreAuthJWT` (CC=3)
1. Execute `src.getJWTSecret` (CC=10)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.isPasswordExpired` (CC=3)
1. Execute `src.getClientIp` (CC=7)
1. Execute `src.checkRateLimit` (CC=9)
1. Execute `src.verifyTOTP` (CC=2)

- **Expected Result:** State mutation via `buckets.delete` in `checkRateLimit`; State mutation via `cookies.delete` in `POST`


### UC-080: Create / Submit Strangers Camp Inquire
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/strangers-camp/inquire`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=21)
1. Execute `src.getClientIp` (CC=7)
1. Execute `src.checkRateLimit` (CC=9)
1. Execute `src.createStrangersCampInquiry` (CC=7)
1. Execute `src.getDatabase` (CC=4)
1. Execute `src.initStrangersCampTables` (CC=2)
1. Execute `src.ensureInquiryRetentionSchema` (CC=1)
1. Execute `scripts.run` (CC=9)

- **Expected Result:** Domain event published via `sendInquiryEmails` in `POST`; Domain event published via `send` in `run`; Domain event published via `transporter.sendMail` in `sendInquiryEmails`; Domain event published via `ws.send` in `run`; Domain event published via `ws.send` in `send`; Outbound API call `fetch` from `run`; State mutation via `buckets.delete` in `checkRateLimit`; State mutation via `createStrangersCampInquiry` in `POST`; State mutation via `createTransporter` in `sendInquiryEmails`; State mutation via `nodemailer.createTransport` in `createTransporter`; State mutation via `pending.delete` in `run`


### UC-081: Create / Submit Submit Form
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /api/submit-form`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `src.POST` (CC=90)
1. Execute `src.getClientIp` (CC=7)
1. Execute `src.checkRateLimit` (CC=9)

- **Expected Result:** Domain event published via `sendInquiryEmails` in `POST`; State mutation via `buckets.delete` in `checkRateLimit`; State mutation via `insertStmt.run` in `POST`


### UC-082: UI Workflow: Contact
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `contact.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `contact.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-083: UI Workflow: [slug]
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `[slug].astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `[slug].astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-084: UI Workflow: Health
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `health.ts``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `health.ts` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-085: UI Workflow: [...path]
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `[...path].ts``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `[...path].ts` and invoke backend APIs

- **Expected Result:** Updates client UI state

- **Validation Rules to Know:**
- Reject request when !imagePath — Error: "Image not found".



### UC-086: UI Workflow: Index
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `index.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `index.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-087: UI Workflow: Privacy Policy
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `privacy-policy.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `privacy-policy.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-088: UI Workflow: Responsible Travel
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `responsible-travel.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `responsible-travel.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-089: UI Workflow: [slug]
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `[slug].astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `[slug].astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`

- **Validation Rules to Know:**
- Reject request when !camp — Error: "/strangers-camp".



### UC-090: UI Workflow: Index
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `index.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `index.astro` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`


### UC-091: UI Workflow: [slug]
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `[slug].astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `[slug].astro` and invoke backend APIs

- **Expected Result:** Updates client UI state


### UC-092: UI Workflow: Index
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `index.astro``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `index.astro` and invoke backend APIs

- **Expected Result:** Updates client UI state



---

## 5. Status & Lifecycle Guide

| Record / Entity | From Status | To Status | Triggered By |
| :--- | :--- | :--- | :--- |
| `inquiries` | `ANY` | `ARCHIVED` | `SQL UPDATE in scripts/retention-core.mjs` |
| `strangers_camp_inquiries` | `ANY` | `ARCHIVED` | `SQL UPDATE in scripts/retention-core.mjs` |



---

## 6. Validation & Error Message Reference

| Rule ID | Condition | Message / Behavior | Module |
| :--- | :--- | :--- | :--- |
| `BR-001` | Reject request when loginData.redirect !== '/admin/force-password-reset?first_login=1' — Error: "Expected redirect to /admin/force-password-reset?first_login=1". | `Expected redirect to /admin/force-password-reset?first_login=1` | `scripts` |
| `BR-002` | Reject request when dashRes.status !== 302 || !dashRes.headers.get('location')?.includes('/admin/force-password-reset') — Error: "Middleware failed to intercept unreset user navigating to dashboard". | `Middleware failed to intercept unreset user navigating to dashboard` | `scripts` |
| `BR-003` | Reject request when !changeData.requires_2fa_setup || changeData.next_url !== '/admin/setup-2fa?mandatory=1' — Error: "Expected change password to require 2FA next". | `Expected change password to require 2FA next` | `scripts` |
| `BR-004` | Reject request when badChangeRes.status !== 400 || !badChangeData.error — Error: "Self password change should reject incorrect current password". | `Self password change should reject incorrect current password` | `scripts` |
| `BR-005` | Reject request when sadUsersRes.status !== 302 || !sadUsersRes.headers.get('location')?.includes('forbidden=1') — Error: "Site Admin should be redirected from /admin/users". | `Site Admin should be redirected from /admin/users` | `scripts` |
| `BR-006` | Reject request when smContentRes.status !== 302 || !smContentRes.headers.get('location')?.includes('forbidden=1') — Error: "Site Manager should be redirected from /admin/content". | `Site Manager should be redirected from /admin/content` | `scripts` |
| `BR-007` | Reject request when secret.includes('route26_default_secure_jwt_secret') — Error: "SECURITY ERROR: Default placeholder JWT_SECRET cannot be used in production. Please configure a unique, cryptographically secure JWT_SECRET.". | `SECURITY ERROR: Default placeholder JWT_SECRET cannot be used in production. Please configure a unique, cryptographically secure JWT_SECRET.` | `src` |
| `BR-008` | Reject request when code.trim().toUpperCase() === 'INR' — Error: "Cannot delete base currency". | `Cannot delete base currency` | `src` |
| `BR-009` | Reject request when existing?.is_base — Error: "Cannot delete base currency". | `Cannot delete base currency` | `src` |
| `BR-010` | Reject request when !name — Error: "Designer Name is required.". | `Designer Name is required.` | `src` |
| `BR-011` | Reject request when !inserted — Error: "Failed to retrieve newly created designer.". | `Failed to retrieve newly created designer.` | `src` |
| `BR-012` | Reject request when !name — Error: "Designer Name cannot be empty.". | `Designer Name cannot be empty.` | `src` |
| `BR-013` | Reject request when !updated — Error: "Failed to retrieve updated designer.". | `Failed to retrieve updated designer.` | `src` |
| `BR-014` | Reject request when !sessionCookie — Error: "/admin/login". | `/admin/login` | `src` |
| `BR-015` | Reject request when !payload — Error: "/admin/login". | `/admin/login` | `src` |
| `BR-016` | Reject request when pathname === '/admin/force-password-reset' — Error: "/admin/dashboard". | `/admin/dashboard` | `src` |
| `BR-017` | Reject request when !admin — Error: "/admin/login". | `/admin/login` | `src` |
| `BR-018` | Reject request when adminRole !== 'super_admin' — Error: "/admin/dashboard?forbidden=1". | `/admin/dashboard?forbidden=1` | `src` |
| `BR-019` | Reject request when !admin — Error: "/admin/login". | `/admin/login` | `src` |
| `BR-020` | Reject request when !sessionCookie — Error: "/admin/login". | `/admin/login` | `src` |
| `BR-021` | Reject request when !admin — Error: "/admin/login". | `/admin/login` | `src` |
| `BR-022` | Reject request when !admin — Error: "/admin/login". | `/admin/login` | `src` |
| `BR-023` | Reject request when !admin — Error: "/admin/login". | `/admin/login` | `src` |
| `BR-024` | Reject request when effectiveRole !== 'super_admin' — Error: "/admin/dashboard?forbidden=1". | `/admin/dashboard?forbidden=1` | `src` |
| `BR-025` | Reject request when !preAuthCookie — Error: "/admin/login". | `/admin/login` | `src` |
| `BR-026` | Reject request when !imagePath — Error: "Image not found". | `Image not found` | `src` |
| `BR-027` | Reject request when !camp — Error: "/strangers-camp". | `/strangers-camp` | `src` |



---

## 7. Troubleshooting & FAQ

**Q: Why might startup or external integrations fail?**
A: Verify all required environment variables are configured: ADMIN_EMAIL, ADMIN_PASSWORD, ARTIFACT_DIR, DATABASE_PATH, DEV, EMAIL_HOURLY_CAP, EMAIL_RECIPIENT_COOLDOWN_MS, INQUIRY_RATE_LIMIT_MAX, JWT_EXPIRY, JWT_SECRET.

**Q: Why did I receive 'Expected redirect to /admin/force-password-reset?first_login=1'?**
A: This is enforced by business rule BR-001: Reject request when loginData.redirect !== '/admin/force-password-reset?first_login=1' — Error: "Expected redirect to /admin/force-password-reset?first_login=1".

**Q: Why did I receive 'Middleware failed to intercept unreset user navigating to dashboard'?**
A: This is enforced by business rule BR-002: Reject request when dashRes.status !== 302 || !dashRes.headers.get('location')?.includes('/admin/force-password-reset') — Error: "Middleware failed to intercept unreset user navigating to dashboard".

**Q: Why did I receive 'Expected change password to require 2FA next'?**
A: This is enforced by business rule BR-003: Reject request when !changeData.requires_2fa_setup || changeData.next_url !== '/admin/setup-2fa?mandatory=1' — Error: "Expected change password to require 2FA next".

**Q: Why did I receive 'Self password change should reject incorrect current password'?**
A: This is enforced by business rule BR-004: Reject request when badChangeRes.status !== 400 || !badChangeData.error — Error: "Self password change should reject incorrect current password".
