# Low-Level Design (LLD): Route26 (workers)

- **Git HEAD Commit:** `Non-Git Snapshot`

---

## Module: `workers`
- **Languages:** env, json, toml, typescript
- **Frameworks:** Astro, Auth/Security (JWT/OTP/SMTP), Config (ENV), Config (JSON), Config (TOML), Zod Validation
- **Confidence Score:** **80.2%**

### Module Architectural Narrative & Runtime
Module `workers` comprises 11 source/configuration file(s) written in env, json, toml, typescript using Astro, Auth/Security (JWT/OTP/SMTP), Config (ENV), Config (JSON), Config (TOML), Zod Validation. It implements 9 business use case(s), exposes 9 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `04ad28141f4ba7d75421fc7256c70af7550c6c84625ca332412d132cf0cdb0fd`.

- **Dependencies:** Declared third-party dependencies (10): `@cloudflare/workers-types`, `@neondatabase/serverless`, `drizzle-kit`, `drizzle-orm`, `hono`, `resend`, `typescript`, `vitest`, `wrangler`, `zod`
- **Exposed APIs & Messaging Contracts:**
  - `GET /health -> get_health()`
  - `POST /api/forms/:formType -> post_api_forms_formType()`
  - `GET /api/admin/submissions -> get_api_admin_submissions()`
  - `GET /api/admin/submissions/:id -> get_api_admin_submissions_id()`
  - `PATCH /api/admin/submissions/:id -> patch_api_admin_submissions_id()`
  - `GET /api/admin/forms -> get_api_admin_forms()`
  - `POST /api/admin/forms -> post_api_admin_forms()`
  - `GET /api/admin/stats -> get_api_admin_stats()`
  - `POST /api/webhooks/google-forms -> post_api_webhooks_google_forms()`

### Class Diagram
```mermaid
classDiagram
    class Env {
    }
    class Env {
    }
    class EmailConfig {
    }
    class EmailOptions {
    }
    class EmailResult {
    }
    class GoogleFormConfig {
    }
    class SyncResult {
    }
    class RateLimitConfig {
    }
    class RateLimitResult {
    }
    class Env {
    }
```

### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `workers/form-handler/.env.example` | env | 44 | 1 |
| `workers/form-handler/drizzle.config.ts` | typescript | 12 | 1 |
| `workers/form-handler/package.json` | json | 31 | 1 |
| `workers/form-handler/src/db/client.ts` | typescript | 87 | 3 |
| `workers/form-handler/src/db/schema.ts` | typescript | 273 | 3 |
| `workers/form-handler/src/index.ts` | typescript | 507 | 24 |
| `workers/form-handler/src/services/email.ts` | typescript | 315 | 11 |
| `workers/form-handler/src/services/google-forms.ts` | typescript | 262 | 10 |
| `workers/form-handler/src/utils/rate-limit.ts` | typescript | 124 | 9 |
| `workers/form-handler/tsconfig.json` | json | 20 | 1 |
| `workers/form-handler/wrangler.toml` | toml | 41 | 1 |

### Detailed Business Use Cases
#### UC-016: Get Health
- **Trigger:** `GET /health` (`workers/form-handler/src/index.ts`)
- **Actors:** External Client / System Caller
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `workers.get_health` (CC=1)
- **Alternate / Exception Flows:** Standard error propagation on invalid input or downstream failure
- **Post-Conditions:** Returns deterministic response to caller
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `workers.get_health` (Controller / API Layer, `workers/form-handler/src/index.ts:85–89`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as External Client / System Caller
    participant Entry as workers
    Actor->>Entry: GET /health
    Note over Entry: Execute `workers.get_health` (CC=1)
    Entry-->>Actor: Response
```
#### UC-017: Post Api Forms Form Type
- **Trigger:** `POST /api/forms/:formType` (`workers/form-handler/src/index.ts`)
- **Actors:** External Client / System Caller
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `workers.post_api_forms_formType` (CC=24)
1. Execute `workers.getClientIdentifier` (CC=5)
1. Execute `workers.checkRateLimit` (CC=9)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.hashIP` (CC=2)
- **Alternate / Exception Flows:** Branch in `post_api_forms_formType`: if (!rateLimit.allowed) {; Branch in `post_api_forms_formType`: if (!formConfig) {; Branch in `post_api_forms_formType`: if (contentType.includes('multipart/form-data') || contentType.includes('application/x-www-form-urlencoded')) {; Branch in `post_api_forms_formType`: if (contentType.includes('application/json')) {; Exception handling in `post_api_forms_formType`: throw new HTTPException(429, {; Exception handling in `post_api_forms_formType`: throw new HTTPException(404, { message: 'Form not found or inactive' });; Exception handling in `post_api_forms_formType`: throw new HTTPException(400, { message: 'Unsupported Content-Type' });; Exception handling in `post_api_forms_formType`: throw new HTTPException(400, {; Branch in `getClientIdentifier`: if (cfIp) return `ip:${cfIp}`;; Branch in `getClientIdentifier`: if (forwarded) return `ip:${forwarded.split(',')[0].trim()}`;; Branch in `checkRateLimit`: if (env.RATE_LIMIT_KV) {; Branch in `checkRateLimit`: if (!stored || stored.windowStart < windowStart) {; Branch in `checkRateLimit`: if (stored.count >= config.maxRequests) {; Branch in `checkRateLimit`: if (!stored || stored.windowStart < windowStart) {; Branch in `ensureDb`: if (!dbInitialized) {; Branch in `initializeDatabase`: if (env.DATABASE_URL) {; Exception handling in `initializeDatabase`: try {; Exception handling in `initializeDatabase`: catch {; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Post-Conditions:** State mutation via `db
    .insert` in `post_api_forms_formType`; State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `workers.post_api_forms_formType` (Controller / API Layer, `workers/form-handler/src/index.ts:105–206`)    - L106 [`assign`] Computes/assigns `const formType` using `c.req.param`
    - L107 [`assign`] Computes/assigns `const env`
    - L110 [`assign`] Computes/assigns `const identifier` using `getClientIdentifier`
    - L111 [`validation`] Validates input/precondition: const rateLimitMax = parseInt(env.RATE_LIMIT_MAX || '100', 10);
    - L112 [`validation`] Validates input/precondition: const rateLimit = await checkRateLimit(env, identifier, {
    - L118 [`call`] Calls `c.header`
    - L119 [`call`] Calls `c.header`
    - L120 [`call`] Calls `c.header`
    - L122 [`validation`] Validates input/precondition: if (!rateLimit.allowed) {
    - L123 [`call`] Calls `c.header`
    - L124 [`throw`] Raises error/exception to abort flow: throw new HTTPException(429, {
    - L131 [`validation`] Validates input/precondition: const db = await ensureDb(c);
  -   `workers.getClientIdentifier` (Application / Domain Logic, `workers/form-handler/src/utils/rate-limit.ts:89–102`) **[LEAF]**    -   L91 [`assign`] Computes/assigns `const cfIp` using `request.headers.get`
    -   L92 [`conditional`] Evaluates business branch condition: if (cfIp) return `ip:${cfIp}`;
    -   L92 [`return`] Returns result to caller: return `ip:${cfIp}`;
    -   L95 [`assign`] Computes/assigns `const forwarded` using `request.headers.get`
    -   L96 [`conditional`] Evaluates business branch condition: if (forwarded) return `ip:${forwarded.split(',')[0].trim()}`;
    -   L96 [`return`] Returns result to caller: return `ip:${forwarded.split(',')[0].trim()}`;
    -   L99 [`assign`] Computes/assigns `const ua` using `request.headers.get`
    -   L100 [`assign`] Computes/assigns `const lang` using `request.headers.get`
    -   L101 [`return`] Returns result to caller: return `ua:${btoa(ua + lang).slice(0, 32)}`;
  -   `workers.checkRateLimit` (Application / Domain Logic, `workers/form-handler/src/utils/rate-limit.ts:27–83`) **[LEAF]**    -   L32 [`assign`] Computes/assigns `const now` using `Date.now`
    -   L33 [`assign`] Computes/assigns `const windowStart`
    -   L34 [`assign`] Computes/assigns `const key`
    -   L36 [`conditional`] Evaluates business branch condition: if (env.RATE_LIMIT_KV) {
    -   L38 [`assign`] Computes/assigns `const stored` using `env.RATE_LIMIT_KV.get`
    -   L40 [`conditional`] Evaluates business branch condition: if (!stored || stored.windowStart < windowStart) {
    -   L42 [`call`] Calls `env.RATE_LIMIT_KV.put`
    -   L45 [`return`] Returns result to caller: return { allowed: true, remaining: config.maxRequests - 1, resetTime: now + config.windowMs };
    -   L48 [`conditional`] Evaluates business branch condition: if (stored.count >= config.maxRequests) {
    -   L49 [`return`] Returns result to caller: return {
    -   L57 [`expression`] Executes statement: stored.count++;
    -   L58 [`call`] Calls `env.RATE_LIMIT_KV.put`
  -   `workers.ensureDb` (Controller / API Layer, `workers/form-handler/src/index.ts:93–99`)    -   L94 [`conditional`] Evaluates business branch condition: if (!dbInitialized) {
    -   L95 [`call`] Calls `initializeDatabase`
    -   L96 [`expression`] Executes statement: dbInitialized = true;
    -   L98 [`return`] Returns result to caller: return getDb(c.env);
  -     `workers.initializeDatabase` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:36–87`)    -     L37 [`assign`] Computes/assigns `const db` using `getDb`
    -     L39 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L41 [`try_catch`] Enters error-handling boundary
    -     L42 [`call`] Calls `db.run`
    -     L49 [`call`] Calls `db.run`
    -     L50 [`call`] Calls `db.run`
    -     L51 [`call`] Calls `db.run`
    -     L52 [`call`] Calls `db.run`
    -     L53 [`call`] Calls `db.run`
    -     L56 [`state_mutation`] Persists/mutates state via `db.insert` affecting website
    -     L86 [`return`] Returns result to caller: return db;
  -       `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -       L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -       L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -       L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -       L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -       L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -       L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
  -     `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -     L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -     L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -     L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -     L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -     L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
  -   `workers.hashIP` (Controller / API Layer, `workers/form-handler/src/index.ts:260–269`) **[LEAF]**    -   L262 [`assign`] Computes/assigns `let hash`
    -   L263 [`assign`] Computes/assigns `const salted`
    -   L264 [`loop`] Iterates over collection/range: for (let i = 0; i < salted.length; i++) {
    -   L264 [`assign`] Computes/assigns `let i`
    -   L265 [`call`] Calls `salted.charCodeAt`
    -   L266 [`expression`] Executes statement: hash |= 0;
    -   L268 [`return`] Returns result to caller: return Math.abs(hash).toString(16).padStart(16, '0');
- **Terminal / Side-Effect Statements Executed:**
  - `workers.post_api_forms_formType` L111 [validation]: Validates input/precondition: const rateLimitMax = parseInt(env.RATE_LIMIT_MAX || '100', 10);
  - `workers.post_api_forms_formType` L112 [validation]: Validates input/precondition: const rateLimit = await checkRateLimit(env, identifier, {
  - `workers.post_api_forms_formType` L122 [validation]: Validates input/precondition: if (!rateLimit.allowed) {
  - `workers.post_api_forms_formType` L131 [validation]: Validates input/precondition: const db = await ensureDb(c);
  - `workers.post_api_forms_formType` L132 [db_query]: Executes database query/operation: const [formConfig] = await db
  - `workers.post_api_forms_formType` L138 [validation]: Validates input/precondition: if (!formConfig) {
  - `workers.post_api_forms_formType` L149 [validation]: Validates input/precondition: if (contentType.includes('application/json')) {
  - `workers.post_api_forms_formType` L159 [validation]: Validates input/precondition: if (missingFields.length > 0) {
  - `workers.post_api_forms_formType` L182 [state_mutation]: Persists/mutates state via `db
    .insert`
  - `workers.getClientIdentifier` L92 [return]: Returns result to caller: return `ip:${cfIp}`;
  - `workers.getClientIdentifier` L96 [return]: Returns result to caller: return `ip:${forwarded.split(',')[0].trim()}`;
  - `workers.getClientIdentifier` L101 [return]: Returns result to caller: return `ua:${btoa(ua + lang).slice(0, 32)}`;
  - `workers.checkRateLimit` L45 [return]: Returns result to caller: return { allowed: true, remaining: config.maxRequests - 1, resetTime: now + config.windowMs };
  - `workers.checkRateLimit` L49 [return]: Returns result to caller: return {
  - `workers.checkRateLimit` L61 [return]: Returns result to caller: return { allowed: true, remaining: config.maxRequests - stored.count, resetTime: stored.windowStart 
  - `workers.checkRateLimit` L68 [return]: Returns result to caller: return { allowed: true, remaining: config.maxRequests - 1, resetTime: now + config.windowMs };
  - `workers.checkRateLimit` L72 [return]: Returns result to caller: return {
  - `workers.checkRateLimit` L81 [return]: Returns result to caller: return { allowed: true, remaining: config.maxRequests - stored.count, resetTime: stored.windowStart 
  - `workers.initializeDatabase` L56 [state_mutation]: Persists/mutates state via `db.insert` affecting website
  - `workers.getDb` L23 [return]: Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;

```mermaid
sequenceDiagram
    participant Actor as External Client / System Caller
    participant Entry as workers
    Actor->>Entry: POST /api/forms/:formType
    Note over Entry: Execute `workers.post_api_forms_formType` (CC=24)
    Note over Entry: Execute `workers.getClientIdentifier` (CC=5)
    Note over Entry: Execute `workers.checkRateLimit` (CC=9)
    Note over Entry: Execute `workers.ensureDb` (CC=2)
    Note over Entry: Execute `workers.initializeDatabase` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Entry-->>Actor: Response
```
#### UC-018: Get Api Admin Submissions
- **Trigger:** `GET /api/admin/submissions` (`workers/form-handler/src/index.ts`)
- **Actors:** External Client / System Caller
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `workers.get_api_admin_submissions` (CC=10)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)
- **Alternate / Exception Flows:** Branch in `get_api_admin_submissions`: if (formType) conditions.push(eq(formSubmissions.formType, formType));; Branch in `get_api_admin_submissions`: if (status) conditions.push(eq(formSubmissions.status, status));; Branch in `get_api_admin_submissions`: if (email) conditions.push(eq(formSubmissions.email, email));; Branch in `get_api_admin_submissions`: if (dateFrom) conditions.push(sql`${formSubmissions.createdAt} >= ${new Date(dateFrom)}`);; Branch in `ensureDb`: if (!dbInitialized) {; Branch in `initializeDatabase`: if (env.DATABASE_URL) {; Exception handling in `initializeDatabase`: try {; Exception handling in `initializeDatabase`: catch {; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Post-Conditions:** State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`${formSubmissions.createdAt} <= ${new Date` in `get_api_admin_submissions`; State mutation via `sql`${formSubmissions.createdAt} >= ${new Date` in `get_api_admin_submissions`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `workers.get_api_admin_submissions` (Controller / API Layer, `workers/form-handler/src/index.ts:286–326`)    - L287 [`validation`] Validates input/precondition: const db = await ensureDb(c);
    - L289 [`validation`] Validates input/precondition: const page = parseInt(c.req.query('page') || '1', 10);
    - L290 [`assign`] Computes/assigns `const limit` using `Math.min`
    - L291 [`assign`] Computes/assigns `const offset`
    - L293 [`db_query`] Executes database query/operation: const formType = c.req.query('form_type');
    - L294 [`db_query`] Executes database query/operation: const status = c.req.query('status');
    - L295 [`db_query`] Executes database query/operation: const email = c.req.query('email');
    - L296 [`db_query`] Executes database query/operation: const dateFrom = c.req.query('date_from');
    - L297 [`db_query`] Executes database query/operation: const dateTo = c.req.query('date_to');
    - L299 [`db_query`] Executes database query/operation: let query = db.select().from(formSubmissions);
    - L300 [`assign`] Computes/assigns `const conditions`
    - L302 [`conditional`] Evaluates business branch condition: if (formType) conditions.push(eq(formSubmissions.formType, formType));
  -   `workers.ensureDb` (Controller / API Layer, `workers/form-handler/src/index.ts:93–99`)    -   L94 [`conditional`] Evaluates business branch condition: if (!dbInitialized) {
    -   L95 [`call`] Calls `initializeDatabase`
    -   L96 [`expression`] Executes statement: dbInitialized = true;
    -   L98 [`return`] Returns result to caller: return getDb(c.env);
  -     `workers.initializeDatabase` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:36–87`)    -     L37 [`assign`] Computes/assigns `const db` using `getDb`
    -     L39 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L41 [`try_catch`] Enters error-handling boundary
    -     L42 [`call`] Calls `db.run`
    -     L49 [`call`] Calls `db.run`
    -     L50 [`call`] Calls `db.run`
    -     L51 [`call`] Calls `db.run`
    -     L52 [`call`] Calls `db.run`
    -     L53 [`call`] Calls `db.run`
    -     L56 [`state_mutation`] Persists/mutates state via `db.insert` affecting website
    -     L86 [`return`] Returns result to caller: return db;
  -       `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -       L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -       L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -       L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -       L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -       L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -       L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
  -     `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -     L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -     L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -     L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -     L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -     L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Terminal / Side-Effect Statements Executed:**
  - `workers.get_api_admin_submissions` L287 [validation]: Validates input/precondition: const db = await ensureDb(c);
  - `workers.get_api_admin_submissions` L289 [validation]: Validates input/precondition: const page = parseInt(c.req.query('page') || '1', 10);
  - `workers.get_api_admin_submissions` L293 [db_query]: Executes database query/operation: const formType = c.req.query('form_type');
  - `workers.get_api_admin_submissions` L294 [db_query]: Executes database query/operation: const status = c.req.query('status');
  - `workers.get_api_admin_submissions` L295 [db_query]: Executes database query/operation: const email = c.req.query('email');
  - `workers.get_api_admin_submissions` L296 [db_query]: Executes database query/operation: const dateFrom = c.req.query('date_from');
  - `workers.get_api_admin_submissions` L297 [db_query]: Executes database query/operation: const dateTo = c.req.query('date_to');
  - `workers.get_api_admin_submissions` L299 [db_query]: Executes database query/operation: let query = db.select().from(formSubmissions);
  - `workers.get_api_admin_submissions` L309 [db_query]: Executes database query/operation: query = query.where(and(...conditions));
  - `workers.initializeDatabase` L56 [state_mutation]: Persists/mutates state via `db.insert` affecting website
  - `workers.getDb` L23 [return]: Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
  - `workers.getDb` L29 [return]: Returns result to caller: return drizzle(sqlClient, { schema });
  - `workers.getDb` L32 [throw]: Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');

```mermaid
sequenceDiagram
    participant Actor as External Client / System Caller
    participant Entry as workers
    Actor->>Entry: GET /api/admin/submissions
    Note over Entry: Execute `workers.get_api_admin_submissions` (CC=10)
    Note over Entry: Execute `workers.ensureDb` (CC=2)
    Note over Entry: Execute `workers.initializeDatabase` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Entry-->>Actor: Response
```
#### UC-019: Get Api Admin Submissions Id
- **Trigger:** `GET /api/admin/submissions/:id` (`workers/form-handler/src/index.ts`)
- **Actors:** External Client / System Caller
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `workers.get_api_admin_submissions_id` (CC=2)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)
- **Alternate / Exception Flows:** Branch in `get_api_admin_submissions_id`: if (!submission) {; Exception handling in `get_api_admin_submissions_id`: throw new HTTPException(404, { message: 'Submission not found' });; Branch in `ensureDb`: if (!dbInitialized) {; Branch in `initializeDatabase`: if (env.DATABASE_URL) {; Exception handling in `initializeDatabase`: try {; Exception handling in `initializeDatabase`: catch {; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Post-Conditions:** State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `workers.get_api_admin_submissions_id` (Controller / API Layer, `workers/form-handler/src/index.ts:329–344`)    - L330 [`validation`] Validates input/precondition: const db = await ensureDb(c);
    - L331 [`assign`] Computes/assigns `const id` using `c.req.param`
    - L333 [`db_query`] Executes database query/operation: const [submission] = await db
    - L339 [`validation`] Validates input/precondition: if (!submission) {
    - L340 [`throw`] Raises error/exception to abort flow: throw new HTTPException(404, { message: 'Submission not found' });
    - L343 [`return`] Returns result to caller: return c.json({ submission });
  -   `workers.ensureDb` (Controller / API Layer, `workers/form-handler/src/index.ts:93–99`)    -   L94 [`conditional`] Evaluates business branch condition: if (!dbInitialized) {
    -   L95 [`call`] Calls `initializeDatabase`
    -   L96 [`expression`] Executes statement: dbInitialized = true;
    -   L98 [`return`] Returns result to caller: return getDb(c.env);
  -     `workers.initializeDatabase` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:36–87`)    -     L37 [`assign`] Computes/assigns `const db` using `getDb`
    -     L39 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L41 [`try_catch`] Enters error-handling boundary
    -     L42 [`call`] Calls `db.run`
    -     L49 [`call`] Calls `db.run`
    -     L50 [`call`] Calls `db.run`
    -     L51 [`call`] Calls `db.run`
    -     L52 [`call`] Calls `db.run`
    -     L53 [`call`] Calls `db.run`
    -     L56 [`state_mutation`] Persists/mutates state via `db.insert` affecting website
    -     L86 [`return`] Returns result to caller: return db;
  -       `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -       L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -       L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -       L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -       L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -       L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -       L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
  -     `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -     L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -     L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -     L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -     L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -     L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Terminal / Side-Effect Statements Executed:**
  - `workers.get_api_admin_submissions_id` L330 [validation]: Validates input/precondition: const db = await ensureDb(c);
  - `workers.get_api_admin_submissions_id` L333 [db_query]: Executes database query/operation: const [submission] = await db
  - `workers.get_api_admin_submissions_id` L339 [validation]: Validates input/precondition: if (!submission) {
  - `workers.initializeDatabase` L56 [state_mutation]: Persists/mutates state via `db.insert` affecting website
  - `workers.getDb` L23 [return]: Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
  - `workers.getDb` L29 [return]: Returns result to caller: return drizzle(sqlClient, { schema });
  - `workers.getDb` L32 [throw]: Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');

```mermaid
sequenceDiagram
    participant Actor as External Client / System Caller
    participant Entry as workers
    Actor->>Entry: GET /api/admin/submissions/:id
    Note over Entry: Execute `workers.get_api_admin_submissions_id` (CC=2)
    Note over Entry: Execute `workers.ensureDb` (CC=2)
    Note over Entry: Execute `workers.initializeDatabase` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Entry-->>Actor: Response
```
#### UC-020: Patch Api Admin Submissions Id
- **Trigger:** `PATCH /api/admin/submissions/:id` (`workers/form-handler/src/index.ts`)
- **Actors:** External Client / System Caller
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `workers.patch_api_admin_submissions_id` (CC=4)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)
- **Alternate / Exception Flows:** Branch in `patch_api_admin_submissions_id`: if (body.status && !allowedStatuses.includes(body.status)) {; Branch in `patch_api_admin_submissions_id`: if (!updated) {; Exception handling in `patch_api_admin_submissions_id`: throw new HTTPException(400, { message: 'Invalid status' });; Exception handling in `patch_api_admin_submissions_id`: throw new HTTPException(404, { message: 'Submission not found' });; Branch in `ensureDb`: if (!dbInitialized) {; Branch in `initializeDatabase`: if (env.DATABASE_URL) {; Exception handling in `initializeDatabase`: try {; Exception handling in `initializeDatabase`: catch {; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Post-Conditions:** State mutation via `db
    .update` in `patch_api_admin_submissions_id`; State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `workers.patch_api_admin_submissions_id` (Controller / API Layer, `workers/form-handler/src/index.ts:347–371`)    - L348 [`validation`] Validates input/precondition: const db = await ensureDb(c);
    - L349 [`assign`] Computes/assigns `const id` using `c.req.param`
    - L350 [`assign`] Computes/assigns `const body` using `c.req.json`
    - L352 [`assign`] Computes/assigns `const allowedStatuses`
    - L353 [`validation`] Validates input/precondition: if (body.status && !allowedStatuses.includes(body.status)) {
    - L354 [`throw`] Raises error/exception to abort flow: throw new HTTPException(400, { message: 'Invalid status' });
    - L357 [`state_mutation`] Persists/mutates state via `db
    .update`
    - L366 [`validation`] Validates input/precondition: if (!updated) {
    - L367 [`throw`] Raises error/exception to abort flow: throw new HTTPException(404, { message: 'Submission not found' });
    - L370 [`return`] Returns result to caller: return c.json({ submission: updated });
  -   `workers.ensureDb` (Controller / API Layer, `workers/form-handler/src/index.ts:93–99`)    -   L94 [`conditional`] Evaluates business branch condition: if (!dbInitialized) {
    -   L95 [`call`] Calls `initializeDatabase`
    -   L96 [`expression`] Executes statement: dbInitialized = true;
    -   L98 [`return`] Returns result to caller: return getDb(c.env);
  -     `workers.initializeDatabase` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:36–87`)    -     L37 [`assign`] Computes/assigns `const db` using `getDb`
    -     L39 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L41 [`try_catch`] Enters error-handling boundary
    -     L42 [`call`] Calls `db.run`
    -     L49 [`call`] Calls `db.run`
    -     L50 [`call`] Calls `db.run`
    -     L51 [`call`] Calls `db.run`
    -     L52 [`call`] Calls `db.run`
    -     L53 [`call`] Calls `db.run`
    -     L56 [`state_mutation`] Persists/mutates state via `db.insert` affecting website
    -     L86 [`return`] Returns result to caller: return db;
  -       `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -       L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -       L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -       L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -       L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -       L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -       L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
  -     `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -     L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -     L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -     L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -     L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -     L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Terminal / Side-Effect Statements Executed:**
  - `workers.patch_api_admin_submissions_id` L348 [validation]: Validates input/precondition: const db = await ensureDb(c);
  - `workers.patch_api_admin_submissions_id` L353 [validation]: Validates input/precondition: if (body.status && !allowedStatuses.includes(body.status)) {
  - `workers.patch_api_admin_submissions_id` L357 [state_mutation]: Persists/mutates state via `db
    .update`
  - `workers.patch_api_admin_submissions_id` L366 [validation]: Validates input/precondition: if (!updated) {
  - `workers.initializeDatabase` L56 [state_mutation]: Persists/mutates state via `db.insert` affecting website
  - `workers.getDb` L23 [return]: Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
  - `workers.getDb` L29 [return]: Returns result to caller: return drizzle(sqlClient, { schema });
  - `workers.getDb` L32 [throw]: Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');

```mermaid
sequenceDiagram
    participant Actor as External Client / System Caller
    participant Entry as workers
    Actor->>Entry: PATCH /api/admin/submissions/:id
    Note over Entry: Execute `workers.patch_api_admin_submissions_id` (CC=4)
    Note over Entry: Execute `workers.ensureDb` (CC=2)
    Note over Entry: Execute `workers.initializeDatabase` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Entry-->>Actor: Response
```
#### UC-021: Get Api Admin Forms
- **Trigger:** `GET /api/admin/forms` (`workers/form-handler/src/index.ts`)
- **Actors:** External Client / System Caller
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `workers.get_api_admin_forms` (CC=1)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)
- **Alternate / Exception Flows:** Branch in `ensureDb`: if (!dbInitialized) {; Branch in `initializeDatabase`: if (env.DATABASE_URL) {; Exception handling in `initializeDatabase`: try {; Exception handling in `initializeDatabase`: catch {; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Post-Conditions:** State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `workers.get_api_admin_forms` (Controller / API Layer, `workers/form-handler/src/index.ts:374–378`)    - L375 [`validation`] Validates input/precondition: const db = await ensureDb(c);
    - L376 [`db_query`] Executes database query/operation: const configs = await db.select().from(formConfigs).orderBy(formConfigs.name);
    - L377 [`return`] Returns result to caller: return c.json({ forms: configs });
  -   `workers.ensureDb` (Controller / API Layer, `workers/form-handler/src/index.ts:93–99`)    -   L94 [`conditional`] Evaluates business branch condition: if (!dbInitialized) {
    -   L95 [`call`] Calls `initializeDatabase`
    -   L96 [`expression`] Executes statement: dbInitialized = true;
    -   L98 [`return`] Returns result to caller: return getDb(c.env);
  -     `workers.initializeDatabase` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:36–87`)    -     L37 [`assign`] Computes/assigns `const db` using `getDb`
    -     L39 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L41 [`try_catch`] Enters error-handling boundary
    -     L42 [`call`] Calls `db.run`
    -     L49 [`call`] Calls `db.run`
    -     L50 [`call`] Calls `db.run`
    -     L51 [`call`] Calls `db.run`
    -     L52 [`call`] Calls `db.run`
    -     L53 [`call`] Calls `db.run`
    -     L56 [`state_mutation`] Persists/mutates state via `db.insert` affecting website
    -     L86 [`return`] Returns result to caller: return db;
  -       `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -       L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -       L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -       L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -       L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -       L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -       L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
  -     `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -     L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -     L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -     L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -     L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -     L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Terminal / Side-Effect Statements Executed:**
  - `workers.get_api_admin_forms` L375 [validation]: Validates input/precondition: const db = await ensureDb(c);
  - `workers.get_api_admin_forms` L376 [db_query]: Executes database query/operation: const configs = await db.select().from(formConfigs).orderBy(formConfigs.name);
  - `workers.initializeDatabase` L56 [state_mutation]: Persists/mutates state via `db.insert` affecting website
  - `workers.getDb` L23 [return]: Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
  - `workers.getDb` L29 [return]: Returns result to caller: return drizzle(sqlClient, { schema });
  - `workers.getDb` L32 [throw]: Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');

```mermaid
sequenceDiagram
    participant Actor as External Client / System Caller
    participant Entry as workers
    Actor->>Entry: GET /api/admin/forms
    Note over Entry: Execute `workers.get_api_admin_forms` (CC=1)
    Note over Entry: Execute `workers.ensureDb` (CC=2)
    Note over Entry: Execute `workers.initializeDatabase` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Entry-->>Actor: Response
```
#### UC-022: Post Api Admin Forms
- **Trigger:** `POST /api/admin/forms` (`workers/form-handler/src/index.ts`)
- **Actors:** External Client / System Caller
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `workers.post_api_admin_forms` (CC=7)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)
- **Alternate / Exception Flows:** Branch in `ensureDb`: if (!dbInitialized) {; Branch in `initializeDatabase`: if (env.DATABASE_URL) {; Exception handling in `initializeDatabase`: try {; Exception handling in `initializeDatabase`: catch {; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Post-Conditions:** State mutation via `db
    .insert` in `post_api_admin_forms`; State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `workers.post_api_admin_forms` (Controller / API Layer, `workers/form-handler/src/index.ts:381–415`)    - L382 [`validation`] Validates input/precondition: const db = await ensureDb(c);
    - L383 [`assign`] Computes/assigns `const body` using `c.req.json`
    - L385 [`state_mutation`] Persists/mutates state via `db
    .insert`
    - L414 [`return`] Returns result to caller: return c.json({ form: config });
  -   `workers.ensureDb` (Controller / API Layer, `workers/form-handler/src/index.ts:93–99`)    -   L94 [`conditional`] Evaluates business branch condition: if (!dbInitialized) {
    -   L95 [`call`] Calls `initializeDatabase`
    -   L96 [`expression`] Executes statement: dbInitialized = true;
    -   L98 [`return`] Returns result to caller: return getDb(c.env);
  -     `workers.initializeDatabase` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:36–87`)    -     L37 [`assign`] Computes/assigns `const db` using `getDb`
    -     L39 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L41 [`try_catch`] Enters error-handling boundary
    -     L42 [`call`] Calls `db.run`
    -     L49 [`call`] Calls `db.run`
    -     L50 [`call`] Calls `db.run`
    -     L51 [`call`] Calls `db.run`
    -     L52 [`call`] Calls `db.run`
    -     L53 [`call`] Calls `db.run`
    -     L56 [`state_mutation`] Persists/mutates state via `db.insert` affecting website
    -     L86 [`return`] Returns result to caller: return db;
  -       `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -       L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -       L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -       L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -       L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -       L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -       L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
  -     `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -     L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -     L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -     L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -     L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -     L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Terminal / Side-Effect Statements Executed:**
  - `workers.post_api_admin_forms` L382 [validation]: Validates input/precondition: const db = await ensureDb(c);
  - `workers.post_api_admin_forms` L385 [state_mutation]: Persists/mutates state via `db
    .insert`
  - `workers.initializeDatabase` L56 [state_mutation]: Persists/mutates state via `db.insert` affecting website
  - `workers.getDb` L23 [return]: Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
  - `workers.getDb` L29 [return]: Returns result to caller: return drizzle(sqlClient, { schema });
  - `workers.getDb` L32 [throw]: Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');

```mermaid
sequenceDiagram
    participant Actor as External Client / System Caller
    participant Entry as workers
    Actor->>Entry: POST /api/admin/forms
    Note over Entry: Execute `workers.post_api_admin_forms` (CC=7)
    Note over Entry: Execute `workers.ensureDb` (CC=2)
    Note over Entry: Execute `workers.initializeDatabase` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Entry-->>Actor: Response
```
#### UC-023: Get Api Admin Stats
- **Trigger:** `GET /api/admin/stats` (`workers/form-handler/src/index.ts`)
- **Actors:** External Client / System Caller
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `workers.get_api_admin_stats` (CC=6)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)
- **Alternate / Exception Flows:** Branch in `ensureDb`: if (!dbInitialized) {; Branch in `initializeDatabase`: if (env.DATABASE_URL) {; Exception handling in `initializeDatabase`: try {; Exception handling in `initializeDatabase`: catch {; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Post-Conditions:** State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `workers.get_api_admin_stats` (Controller / API Layer, `workers/form-handler/src/index.ts:418–458`)    - L419 [`validation`] Validates input/precondition: const db = await ensureDb(c);
    - L421 [`assign`] Computes/assigns `const [totalResult, byType, byStatus, re` using `Promise.all`
    - L433 [`db_query`] Executes database query/operation: const travelSubmissions = await db
    - L438 [`assign`] Computes/assigns `const destinationCounts: Record<string, `
    - L446 [`assign`] Computes/assigns `const topDestinations` using `Object.entries`
    - L451 [`return`] Returns result to caller: return c.json({
  -   `workers.ensureDb` (Controller / API Layer, `workers/form-handler/src/index.ts:93–99`)    -   L94 [`conditional`] Evaluates business branch condition: if (!dbInitialized) {
    -   L95 [`call`] Calls `initializeDatabase`
    -   L96 [`expression`] Executes statement: dbInitialized = true;
    -   L98 [`return`] Returns result to caller: return getDb(c.env);
  -     `workers.initializeDatabase` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:36–87`)    -     L37 [`assign`] Computes/assigns `const db` using `getDb`
    -     L39 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L41 [`try_catch`] Enters error-handling boundary
    -     L42 [`call`] Calls `db.run`
    -     L49 [`call`] Calls `db.run`
    -     L50 [`call`] Calls `db.run`
    -     L51 [`call`] Calls `db.run`
    -     L52 [`call`] Calls `db.run`
    -     L53 [`call`] Calls `db.run`
    -     L56 [`state_mutation`] Persists/mutates state via `db.insert` affecting website
    -     L86 [`return`] Returns result to caller: return db;
  -       `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -       L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -       L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -       L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -       L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -       L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -       L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
  -     `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -     L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -     L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -     L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -     L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -     L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Terminal / Side-Effect Statements Executed:**
  - `workers.get_api_admin_stats` L419 [validation]: Validates input/precondition: const db = await ensureDb(c);
  - `workers.get_api_admin_stats` L433 [db_query]: Executes database query/operation: const travelSubmissions = await db
  - `workers.initializeDatabase` L56 [state_mutation]: Persists/mutates state via `db.insert` affecting website
  - `workers.getDb` L23 [return]: Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
  - `workers.getDb` L29 [return]: Returns result to caller: return drizzle(sqlClient, { schema });
  - `workers.getDb` L32 [throw]: Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');

```mermaid
sequenceDiagram
    participant Actor as External Client / System Caller
    participant Entry as workers
    Actor->>Entry: GET /api/admin/stats
    Note over Entry: Execute `workers.get_api_admin_stats` (CC=6)
    Note over Entry: Execute `workers.ensureDb` (CC=2)
    Note over Entry: Execute `workers.initializeDatabase` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Entry-->>Actor: Response
```
#### UC-024: Post Api Webhooks Google Forms
- **Trigger:** `POST /api/webhooks/google-forms` (`workers/form-handler/src/index.ts`)
- **Actors:** External Client / System Caller
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `workers.post_api_webhooks_google_forms` (CC=3)
1. Execute `workers.ensureDb` (CC=2)
1. Execute `workers.initializeDatabase` (CC=3)
1. Execute `workers.getDb` (CC=3)
1. Execute `workers.getDb` (CC=3)
- **Alternate / Exception Flows:** Branch in `post_api_webhooks_google_forms`: if (body.submission_id && body.response_id) {; Branch in `ensureDb`: if (!dbInitialized) {; Branch in `initializeDatabase`: if (env.DATABASE_URL) {; Exception handling in `initializeDatabase`: try {; Exception handling in `initializeDatabase`: catch {; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');; Branch in `getDb`: if (env.DB) {; Branch in `getDb`: if (env.DATABASE_URL) {; Exception handling in `getDb`: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Post-Conditions:** State mutation via `db
      .update` in `post_api_webhooks_google_forms`; State mutation via `db.insert` in `initializeDatabase`; State mutation via `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`` in `initializeDatabase`
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `workers.post_api_webhooks_google_forms` (Controller / API Layer, `workers/form-handler/src/index.ts:465–482`)    - L466 [`validation`] Validates input/precondition: const db = await ensureDb(c);
    - L467 [`assign`] Computes/assigns `const body` using `c.req.json`
    - L470 [`conditional`] Evaluates business branch condition: if (body.submission_id && body.response_id) {
    - L471 [`state_mutation`] Persists/mutates state via `db
      .update`
    - L481 [`return`] Returns result to caller: return c.json({ success: true });
  -   `workers.ensureDb` (Controller / API Layer, `workers/form-handler/src/index.ts:93–99`)    -   L94 [`conditional`] Evaluates business branch condition: if (!dbInitialized) {
    -   L95 [`call`] Calls `initializeDatabase`
    -   L96 [`expression`] Executes statement: dbInitialized = true;
    -   L98 [`return`] Returns result to caller: return getDb(c.env);
  -     `workers.initializeDatabase` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:36–87`)    -     L37 [`assign`] Computes/assigns `const db` using `getDb`
    -     L39 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L41 [`try_catch`] Enters error-handling boundary
    -     L42 [`call`] Calls `db.run`
    -     L49 [`call`] Calls `db.run`
    -     L50 [`call`] Calls `db.run`
    -     L51 [`call`] Calls `db.run`
    -     L52 [`call`] Calls `db.run`
    -     L53 [`call`] Calls `db.run`
    -     L56 [`state_mutation`] Persists/mutates state via `db.insert` affecting website
    -     L86 [`return`] Returns result to caller: return db;
  -       `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -       L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -       L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -       L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -       L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -       L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -       L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
  -     `workers.getDb` (Application / Domain Logic, `workers/form-handler/src/db/client.ts:20–33`) **[LEAF]**    -     L21 [`conditional`] Evaluates business branch condition: if (env.DB) {
    -     L23 [`return`] Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
    -     L26 [`conditional`] Evaluates business branch condition: if (env.DATABASE_URL) {
    -     L28 [`assign`] Computes/assigns `const sqlClient` using `neon`
    -     L29 [`return`] Returns result to caller: return drizzle(sqlClient, { schema });
    -     L32 [`throw`] Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
- **Terminal / Side-Effect Statements Executed:**
  - `workers.post_api_webhooks_google_forms` L466 [validation]: Validates input/precondition: const db = await ensureDb(c);
  - `workers.post_api_webhooks_google_forms` L471 [state_mutation]: Persists/mutates state via `db
      .update`
  - `workers.initializeDatabase` L56 [state_mutation]: Persists/mutates state via `db.insert` affecting website
  - `workers.getDb` L23 [return]: Returns result to caller: return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
  - `workers.getDb` L29 [return]: Returns result to caller: return drizzle(sqlClient, { schema });
  - `workers.getDb` L32 [throw]: Raises error/exception to abort flow: throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');

```mermaid
sequenceDiagram
    participant Actor as External Client / System Caller
    participant Entry as workers
    Actor->>Entry: POST /api/webhooks/google-forms
    Note over Entry: Execute `workers.post_api_webhooks_google_forms` (CC=3)
    Note over Entry: Execute `workers.ensureDb` (CC=2)
    Note over Entry: Execute `workers.initializeDatabase` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Note over Entry: Execute `workers.getDb` (CC=3)
    Entry-->>Actor: Response
```

### SQL & Data Layer Table Lineage
| Table | Operation | File | Line |
| :--- | :--- | :--- | :---: |
| `website` | `SELECT` | `workers/form-handler/src/db/client.ts` | 60 |
| `the` | `SELECT` | `workers/form-handler/src/db/schema.ts` | 250 |
| `SQLite` | `SELECT` | `workers/form-handler/src/db/schema.ts` | 265 |
| `travel` | `SELECT` | `workers/form-handler/src/index.ts` | 432 |
### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
| `workers/form-handler/.env.example` | `DATABASE_URL` | `postgresql://user:password@ep-xxx.us-east-1.aws.neon.tech/neondb?sslmode=require` | env |
| `workers/form-handler/.env.example` | `RESEND_API_KEY` | `***REDACTED***` | env |
| `workers/form-handler/.env.example` | `FROM_EMAIL` | `forms@route26holidays.com` | env |
| `workers/form-handler/.env.example` | `FROM_NAME` | `Route26Holidays` | env |
| `workers/form-handler/.env.example` | `GOOGLE_FORMS_WEBHOOK_URL` | `https://script.google.com/macros/s/AKfycbx_xxxxxxxxxxxx/exec` | env |
| `workers/form-handler/.env.example` | `ADMIN_API_KEY` | `***REDACTED***` | env |
| `workers/form-handler/.env.example` | `RATE_LIMIT_MAX` | `100` | env |
| `workers/form-handler/.env.example` | `ALLOWED_ORIGINS` | `https://route26holidays.com,https://www.route26holidays.com,http://localhost:4321` | env |
| `workers/form-handler/.env.example` | `ENVIRONMENT` | `production` | env |
| `workers/form-handler/package.json` | `name` | `route26-form-handler` | json |
| `workers/form-handler/package.json` | `version` | `1.0.0` | json |
| `workers/form-handler/package.json` | `private` | `True` | json |
| `workers/form-handler/package.json` | `type` | `module` | json |
| `workers/form-handler/package.json` | `scripts.dev` | `wrangler dev` | json |
| `workers/form-handler/package.json` | `scripts.deploy` | `wrangler deploy` | json |
| `workers/form-handler/package.json` | `scripts.deploy:staging` | `wrangler deploy --env staging` | json |
| `workers/form-handler/package.json` | `scripts.db:push` | `drizzle-kit push` | json |
| `workers/form-handler/package.json` | `scripts.db:studio` | `drizzle-kit studio` | json |
| `workers/form-handler/package.json` | `scripts.db:generate` | `drizzle-kit generate` | json |
| `workers/form-handler/package.json` | `scripts.db:migrate` | `drizzle-kit migrate` | json |
| `workers/form-handler/package.json` | `scripts.test` | `vitest run` | json |
| `workers/form-handler/package.json` | `scripts.typecheck` | `tsc --noEmit` | json |
| `workers/form-handler/package.json` | `dependencies.hono` | `^4.6.0` | json |
| `workers/form-handler/package.json` | `dependencies.drizzle-orm` | `^0.33.0` | json |
| `workers/form-handler/package.json` | `dependencies.@neondatabase/serverless` | `^0.9.0` | json |
| `workers/form-handler/package.json` | `dependencies.zod` | `^3.23.0` | json |
| `workers/form-handler/package.json` | `dependencies.resend` | `^3.5.0` | json |
| `workers/form-handler/package.json` | `devDependencies.@cloudflare/workers-types` | `^4.20240909.0` | json |
| `workers/form-handler/package.json` | `devDependencies.drizzle-kit` | `^0.24.0` | json |
| `workers/form-handler/package.json` | `devDependencies.typescript` | `^5.6.0` | json |
| `workers/form-handler/package.json` | `devDependencies.vitest` | `^2.1.0` | json |
| `workers/form-handler/package.json` | `devDependencies.wrangler` | `^3.78.0` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.target` | `ES2022` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.module` | `ESNext` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.moduleResolution` | `bundler` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.lib` | `ES2022` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.types` | `@cloudflare/workers-types, vitest/globals` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.strict` | `True` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.noEmit` | `True` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.resolveJsonModule` | `True` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.isolatedModules` | `True` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.esModuleInterop` | `True` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.skipLibCheck` | `True` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.forceConsistentCasingInFileNames` | `True` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.allowImportingTsExtensions` | `True` | json |
| `workers/form-handler/tsconfig.json` | `compilerOptions.noUncheckedIndexedAccess` | `True` | json |
| `workers/form-handler/tsconfig.json` | `include` | `src/**/*, worker-configuration.d.ts` | json |
| `workers/form-handler/tsconfig.json` | `exclude` | `node_modules, dist` | json |
| `workers/form-handler/wrangler.toml` | `name` | `route26-form-handler` | toml |
| `workers/form-handler/wrangler.toml` | `main` | `src/index.ts` | toml |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `workers/form-handler/.env.example` (env)
`workers/form-handler/.env.example` is a 44-line `env` file belonging to module `workers`. It uses Config (ENV) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```env
DATABASE_URL = postgresql://user:password@ep-xxx.us-east-1.aws.neon.tech/neondb?sslmode=require
RESEND_API_KEY = ***REDACTED***
FROM_EMAIL = forms@route26holidays.com
FROM_NAME = Route26Holidays
GOOGLE_FORMS_WEBHOOK_URL = https://script.google.com/macros/s/AKfycbx_xxxxxxxxxxxx/exec
ADMIN_API_KEY = ***REDACTED***
RATE_LIMIT_MAX = 100
ALLOWED_ORIGINS = https://route26holidays.com,https://www.route26holidays.com,http://localhost:4321
ENVIRONMENT = production
```
#### File: `workers/form-handler/drizzle.config.ts` (typescript)
`workers/form-handler/drizzle.config.ts` is a 12-line `typescript` file belonging to module `workers`. It uses standard language runtime and fulfills the architectural role(s) of general source module. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { defineConfig } from 'drizzle-kit';`


```typescript
   1 | import { defineConfig } from 'drizzle-kit';
   2 | 
   3 | export default defineConfig({
   4 |   schema: './src/db/schema.ts',
   5 |   out: './drizzle',
   6 |   dialect: 'postgresql',
   7 |   dbCredentials: {
   8 |     url: process.env.DATABASE_URL!,
   9 |   },
  10 |   verbose: true,
  11 |   strict: true,
  12 | });
```
#### File: `workers/form-handler/package.json` (json)
`workers/form-handler/package.json` is a 31-line `json` file belonging to module `workers`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = route26-form-handler
version = 1.0.0
private = True
type = module
scripts.dev = wrangler dev
scripts.deploy = wrangler deploy
scripts.deploy:staging = wrangler deploy --env staging
scripts.db:push = drizzle-kit push
scripts.db:studio = drizzle-kit studio
scripts.db:generate = drizzle-kit generate
scripts.db:migrate = drizzle-kit migrate
scripts.test = vitest run
scripts.typecheck = tsc --noEmit
dependencies.hono = ^4.6.0
dependencies.drizzle-orm = ^0.33.0
dependencies.@neondatabase/serverless = ^0.9.0
dependencies.zod = ^3.23.0
dependencies.resend = ^3.5.0
devDependencies.@cloudflare/workers-types = ^4.20240909.0
devDependencies.drizzle-kit = ^0.24.0
devDependencies.typescript = ^5.6.0
devDependencies.vitest = ^2.1.0
devDependencies.wrangler = ^3.78.0
```
#### File: `workers/form-handler/src/db/client.ts` (typescript)
`workers/form-handler/src/db/client.ts` is a 87-line `typescript` file belonging to module `workers`. It uses standard language runtime and fulfills the architectural role(s) of general source module. It defines 1 class(es)/type(s), 2 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import * as schema from './schema';`, `import { D1Database } from '@cloudflare/workers-types';`, `import { DrizzleD1Database, drizzle as drizzleD1 } from 'drizzle-orm/d1';`, `import { drizzle } from 'drizzle-orm/neon-http';`, `import { neon } from '@neondatabase/serverless';`, `import { sql } from 'drizzle-orm';`
- **`Env`** (lines 8–17): exposes no methods.

##### Function/Method: `workers.getDb` (Lines 20–33, CC=3)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Database connection - supports both Neon (production) and D1 (local/dev)
- **Signature & Contract:** Public `typescript` routine `getDb` (lines 20–33, CC=3) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (env.DB) {`; `if (env.DATABASE_URL) {`. Invokes: `drizzle`, `drizzleD1`, `neon`.- **Error Handling:** Handles errors/exceptions via: `throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');`.
```typescript
  20 | export function getDb(env: Env) {
  21 |   if (env.DB) {
  22 |     // Local development: use Cloudflare D1
  23 |     return drizzleD1(env.DB, { schema }) as DrizzleD1Database<typeof schema>;
  24 |   }
  25 | 
  26 |   if (env.DATABASE_URL) {
  27 |     // Production: use Neon PostgreSQL
  28 |     const sqlClient = neon(env.DATABASE_URL);
  29 |     return drizzle(sqlClient, { schema });
  30 |   }
  31 | 
  32 |   throw new Error('No database configured. Set DATABASE_URL or provide D1 binding.');
  33 | }
```
##### Function/Method: `workers.initializeDatabase` (Lines 36–87, CC=3)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Initialize tables (run once on deploy or via migration)
- **Signature & Contract:** Public asynchronous `typescript` routine `initializeDatabase` (lines 36–87, CC=3) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (env.DATABASE_URL) {`. Invokes: `db.insert`, `db.run`, `getDb`, `sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";``.- **Error Handling:** Handles errors/exceptions via: `try {`; `catch {`.- **Side Effects & Post-Conditions:** Persists/mutates state via `db.insert`, `sql`create extension if not exists "pgcrypto";``.
```typescript
  36 | export async function initializeDatabase(env: Env) {
  37 |   const db = getDb(env);
  38 | 
  39 |   if (env.DATABASE_URL) {
  40 |     // Only run PostgreSQL-specific extensions on Neon
  41 |     try {
  42 |       await db.run(sql`CREATE EXTENSION IF NOT EXISTS "pgcrypto";`);
  43 |     } catch {
  44 |       // Extension might not be available or already exists
  45 |     }
  46 |   }
  47 | 
  48 |   // These work on both D1 and Neon
  49 |   await db.run(schema.schema.formSubmissions);
  50 |   await db.run(schema.schema.indexes);
  51 |   await db.run(schema.schema.adminUsers);
  52 |   await db.run(schema.schema.formConfigs);
  53 |   await db.run(schema.schema.rateLimits);
  54 | 
  55 |   // Insert default form configs
  56 |   await db.insert(schema.formConfigs).values([
  57 |     {
  58 |       id: 'contact',
  59 |       name: 'Contact Form',
  60 |       description: 'General contact form from website',
  61 |       requiredFields: ['fullName', 'email', 'message'],
  62 |       notificationEmails: ['hello@route26holidays.com'],
  63 |       autoReplyTemplate: 'Thank you for contacting Route26Holidays! We\'ll get back to you within 24 hours.',
  64 |       isActive: true,
  65 |     },
  66 |     {
  67 |       id: 'travel-inquiry',
  68 |       name: 'Travel Inquiry',
  69 |       description: 'Multi-step travel planning form',
  70 |       requiredFields: ['fullName', 'email', 'nationality', 'phoneNumber', 'destinations'],
  71 |       notificationEmails: ['travel@route26holidays.com', 'hello@route26holidays.com'],
  72 |       autoReplyTemplate: 'Thanks for your travel inquiry! Our experts are crafting your custom itinerary and will contact you within 24 hours.',
  73 |       isActive: true,
  74 |     },
  75 |     {
  76 |       id: 'camp-registration',
  77 |       name: 'CAMP Registration',
  78 |       description: 'Stranger\'s CAMP group trip registration',
  79 |       requiredFields: ['fullName', 'email', 'nationality', 'phoneNumber', 'campId'],
  80 |       notificationEmails: ['camps@route26holidays.com', 'hello@route26holidays.com'],
  81 | ... (7 more lines truncated)
```

#### File: `workers/form-handler/src/db/schema.ts` (typescript)
`workers/form-handler/src/db/schema.ts` is a 273-line `typescript` file belonging to module `workers`. It uses standard language runtime and fulfills the architectural role(s) of general source module. It defines 0 class(es)/type(s), 5 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { pgTable, uuid, varchar, jsonb, timestamp, boolean, text, index, uniqueIndex } from 'drizzle-orm/pg-core';`, `import { sql } from 'drizzle-orm';`, `import { sqliteTable, integer, text as sqliteText, real } from 'drizzle-orm/sqlite-core';`
- Database table `form_submissions` mapped to table/object `form_submissions` (SQLite/SQL).
- Database table `admin_users` mapped to table/object `admin_users` (SQLite/SQL).
- Database table `form_configs` mapped to table/object `form_configs` (SQLite/SQL).
- Database table `rate_limits` mapped to table/object `rate_limits` (SQLite/SQL).
- Database table `form_submissions` mapped to table/object `form_submissions` (SQLite/SQL).
- Database table `admin_users` mapped to table/object `admin_users` (SQLite/SQL).
- Database table `form_configs` mapped to table/object `form_configs` (SQLite/SQL).
- Database table `rate_limits` mapped to table/object `rate_limits` (SQLite/SQL).

##### Function/Method: `workers.pgTable_cb_100` (Lines 100–105, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Pg Table Cb 100** by orchestrating `index`.
- **Signature & Contract:** Public `typescript` routine `pgTable_cb_100` (lines 100–105, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `index`.
```typescript
 100 | }, (table) => ({
 101 |   emailIdx: index('idx_submissions_email').on(table.email),
 102 |   typeCreatedIdx: index('idx_submissions_type_created').on(table.formType, table.createdAt),
 103 |   statusIdx: index('idx_submissions_status').on(table.status),
 104 |   googleSyncedIdx: index('idx_submissions_google_synced').on(table.googleFormSynced),
 105 | }));
```
##### Function/Method: `workers.sqliteTable_cb_216` (Lines 216–221, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Sqlite Table Cb 216** by orchestrating `index`.
- **Signature & Contract:** Public `typescript` routine `sqliteTable_cb_216` (lines 216–221, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `index`.
```typescript
 216 | }, (table) => ({
 217 |   emailIdx: index('idx_submissions_email').on(table.email),
 218 |   typeCreatedIdx: index('idx_submissions_type_created').on(table.formType, table.createdAt),
 219 |   statusIdx: index('idx_submissions_status').on(table.status),
 220 |   googleSyncedIdx: index('idx_submissions_google_synced').on(table.googleFormSynced),
 221 | }));
```
##### Function/Method: `workers.generateId` (Lines 256–258, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Helper to generate UUID in SQLite
- **Signature & Contract:** Public `typescript` routine `generateId` (lines 256–258, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `crypto.randomUUID`.
```typescript
 256 | export function generateId(): string {
 257 |   return crypto.randomUUID();
 258 | }
```
##### Function/Method: `workers.serializeJson` (Lines 261–263, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Helper to serialize JSON for SQLite
- **Signature & Contract:** Public `typescript` routine `serializeJson` (lines 261–263, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `JSON.stringify`.
```typescript
 261 | export function serializeJson(obj: unknown): string {
 262 |   return JSON.stringify(obj);
 263 | }
```
##### Function/Method: `workers.deserializeJson` (Lines 266–273, CC=3)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Helper to deserialize JSON from SQLite
- **Signature & Contract:** Public `typescript` routine `deserializeJson` (lines 266–273, CC=3) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!str) return null;`. Invokes: `JSON.parse`.- **Error Handling:** Handles errors/exceptions via: `try {`; `catch {`.
```typescript
 266 | export function deserializeJson<T>(str: string | null): T | null {
 267 |   if (!str) return null;
 268 |   try {
 269 |     return JSON.parse(str) as T;
 270 |   } catch {
 271 |     return null;
 272 |   }
 273 | }
```

#### File: `workers/form-handler/src/index.ts` (typescript)
`workers/form-handler/src/index.ts` is a 507-line `typescript` file belonging to module `workers`. It uses Zod Validation and fulfills the architectural role(s) of API_Controller. It defines 1 class(es)/type(s), 23 function(s)/method(s), 9 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { HTTPException } from 'hono/http-exception';`, `import { Hono } from 'hono';`, `import { checkRateLimit, getClientIdentifier } from './utils/rate-limit';`, `import { cors } from 'hono/cors';`, `import { eq, desc, and, sql, count } from 'drizzle-orm';`, `import { formSubmissions, formConfigs, adminUsers, generateId, serializeJson, deserializeJson } from './db/schema';`, `import { getDb, initializeDatabase } from './db/client';`, `import { logger } from 'hono/logger';`, `import { prettyJSON } from 'hono/pretty-json';`, `import { sendSubmissionNotification, sendAutoReply } from './services/email';`
- **`Env`** (lines 26–38): exposes no methods.

##### Function/Method: `workers.getCorsOrigins` (Lines 58–68, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** CORS configuration
- **Signature & Contract:** Public `typescript` routine `getCorsOrigins` (lines 58–68, CC=2) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (env.ALLOWED_ORIGINS) {`. Invokes: `env.ALLOWED_ORIGINS.split`, `o.trim`.
```typescript
  58 | const getCorsOrigins = (env: Env): string[] => {
  59 |   if (env.ALLOWED_ORIGINS) {
  60 |     return env.ALLOWED_ORIGINS.split(',').map(o => o.trim());
  61 |   }
  62 |   return [
  63 |     'https://route26holidays.com',
  64 |     'https://www.route26holidays.com',
  65 |     'http://localhost:4321',
  66 |     'http://localhost:3000',
  67 |   ];
  68 | };
```
##### Function/Method: `workers.o` (Lines 60–60, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **O** by orchestrating `o.trim`.
- **Signature & Contract:** Public `typescript` routine `o` (lines 60–60, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `o.trim`.
```typescript
  60 |     return env.ALLOWED_ORIGINS.split(',').map(o => o.trim());
```
##### Function/Method: `workers.origin` (Lines 71–77, CC=4)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Origin** by orchestrating `allowed.includes`, `getCorsOrigins`.
- **Signature & Contract:** Public `typescript` routine `origin` (lines 71–77, CC=4) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!origin || allowed.includes(origin) || allowed.includes('*')) {`. Invokes: `allowed.includes`, `getCorsOrigins`.
```typescript
  71 |   origin: (origin, c) => {
  72 |     const allowed = getCorsOrigins(c.env);
  73 |     if (!origin || allowed.includes(origin) || allowed.includes('*')) {
  74 |       return origin;
  75 |     }
  76 |     return allowed[0]; // Return first allowed origin
  77 |   },
```
##### Function/Method: `workers.get_health` (Lines 85–89, CC=1)
- **Business & Architectural Role:** Middle-Tier API Handler for `GET /health` (Express/Hono)
- **Purpose:** Health check
- **Signature & Contract:** Public `typescript` routine `get_health` (lines 85–89, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `c.json`, `new Date`.
```typescript
  85 | app.get('/health', (c) => c.json({
  86 |   status: 'healthy',
  87 |   timestamp: new Date().toISOString(),
  88 |   version: '1.0.0',
  89 | }));
```
##### Function/Method: `workers.ensureDb` (Lines 93–99, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Ensure Db** by orchestrating `getDb`, `initializeDatabase`.
- **Signature & Contract:** Public asynchronous `typescript` routine `ensureDb` (lines 93–99, CC=2) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!dbInitialized) {`. Invokes: `getDb`, `initializeDatabase`.
```typescript
  93 | async function ensureDb(c: any) {
  94 |   if (!dbInitialized) {
  95 |     await initializeDatabase(c.env);
  96 |     dbInitialized = true;
  97 |   }
  98 |   return getDb(c.env);
  99 | }
```
##### Function/Method: `workers.post_api_forms_formType` (Lines 105–206, CC=24)
- **Business & Architectural Role:** Middle-Tier API Handler for `POST /api/forms/:formType` (Express/Hono)
- **Purpose:** Implements **Post Api Forms Form Type** by orchestrating `Math.ceil`, `Object.fromEntries`, `and`, `c.executionCtx.waitUntil`.
- **Signature & Contract:** Public asynchronous `typescript` routine `post_api_forms_formType` (lines 105–206, CC=24) taking `none`.
- **Control Flow & Calls:** Branches on 6 condition(s): `if (!rateLimit.allowed) {`; `if (!formConfig) {`; `if (contentType.includes('multipart/form-data') || contentType.includes('application/x-www-form-urlencoded')) {`; `if (contentType.includes('application/json')) {`. Invokes: `Math.ceil`, `Object.fromEntries`, `and`, `c.executionCtx.waitUntil`, `c.header`, `c.json`.- **Error Handling:** Handles errors/exceptions via: `throw new HTTPException(429, {`; `throw new HTTPException(404, { message: 'Form not found or inactive' });`; `throw new HTTPException(400, { message: 'Unsupported Content-Type' });`; `throw new HTTPException(400, {`.- **Side Effects & Post-Conditions:** Persists/mutates state via `db
    .insert`.
```typescript
 105 | app.post('/api/forms/:formType', async (c) => {
 106 |   const formType = c.req.param('formType');
 107 |   const env = c.env;
 108 | 
 109 |   // Rate limiting
 110 |   const identifier = getClientIdentifier(c.req.raw, env);
 111 |   const rateLimitMax = parseInt(env.RATE_LIMIT_MAX || '100', 10);
 112 |   const rateLimit = await checkRateLimit(env, identifier, {
 113 |     maxRequests: rateLimitMax,
 114 |     windowMs: 60000
 115 |   });
 116 | 
 117 |   // Set rate limit headers
 118 |   c.header('X-RateLimit-Limit', rateLimitMax.toString());
 119 |   c.header('X-RateLimit-Remaining', rateLimit.remaining.toString());
 120 |   c.header('X-RateLimit-Reset', Math.ceil(rateLimit.resetTime / 1000).toString());
 121 | 
 122 |   if (!rateLimit.allowed) {
 123 |     c.header('Retry-After', rateLimit.retryAfter?.toString() || '60');
 124 |     throw new HTTPException(429, {
 125 |       message: 'Too many requests. Please try again later.',
 126 |       cause: { retryAfter: rateLimit.retryAfter }
 127 |     });
 128 |   }
 129 | 
 130 |   // Get form config
 131 |   const db = await ensureDb(c);
 132 |   const [formConfig] = await db
 133 |     .select()
 134 |     .from(formConfigs)
 135 |     .where(and(eq(formConfigs.id, formType), eq(formConfigs.isActive, true)))
 136 |     .limit(1);
 137 | 
 138 |   if (!formConfig) {
 139 |     throw new HTTPException(404, { message: 'Form not found or inactive' });
 140 |   }
 141 | 
 142 |   // Parse form data
 143 |   let payload: Record<string, unknown>;
 144 |   const contentType = c.req.header('Content-Type') || '';
 145 | 
 146 |   if (contentType.includes('multipart/form-data') || contentType.includes('application/x-www-form-urlencoded')) {
 147 |     const formData = await c.req.formData();
 148 |     payload = Object.fromEntries(formData);
 149 |   } else if (contentType.includes('application/json')) {
 150 | ... (57 more lines truncated)
```
##### Function/Method: `workers.field` (Lines 157–157, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Field** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `field` (lines 157–157, CC=2) taking `none`.

```typescript
 157 |   const missingFields = requiredFields.filter(field => !payload[field] || payload[field] === '');
```
##### Function/Method: `workers.handleBackgroundTasks` (Lines 209–258, CC=11)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Background tasks: notifications, Google Forms sync, auto-reply
- **Signature & Contract:** Public asynchronous `typescript` routine `handleBackgroundTasks` (lines 209–258, CC=11) taking `none`.
- **Control Flow & Calls:** Branches on 5 condition(s): `if (formConfig.notificationEmails && (formConfig.notificationEmails as string[]).length > 0) {`; `if (email && formConfig.autoReplyTemplate) {`; `if (formConfig.googleFormId && env.GOOGLE_FORMS_WEBHOOK_URL) {`; `if (Object.keys(fieldMap).length > 0) {`. Invokes: `Object.keys`, `console.error`, `db
            .update`, `eq`, `getDb`, `sendAutoReply`.- **Error Handling:** Handles errors/exceptions via: `try {`; `catch (error) {`.- **Side Effects & Post-Conditions:** Persists/mutates state via `db
            .update`; publishes events via `sendautoreply`, `sendsubmissionnotification`.
```typescript
 209 | async function handleBackgroundTasks(
 210 |   env: Env,
 211 |   submissionId: string,
 212 |   formType: string,
 213 |   payload: Record<string, unknown>,
 214 |   email: string | undefined,
 215 |   formConfig: any
 216 | ) {
 217 |   try {
 218 |     const db = getDb(env);
 219 | 
 220 |     // 1. Send notification emails
 221 |     if (formConfig.notificationEmails && (formConfig.notificationEmails as string[]).length > 0) {
 222 |       await sendSubmissionNotification(env, { id: submissionId, formType, payload, email },
 223 |         formConfig.notificationEmails as string[], formConfig.name);
 224 |     }
 225 | 
 226 |     // 2. Send auto-reply to submitter
 227 |     if (email && formConfig.autoReplyTemplate) {
 228 |       await sendAutoReply(env, { id: submissionId, formType, payload, email },
 229 |         formConfig.autoReplyTemplate, formConfig.name);
 230 |     }
 231 | 
 232 |     // 3. Sync to Google Forms (if configured)
 233 |     if (formConfig.googleFormId && env.GOOGLE_FORMS_WEBHOOK_URL) {
 234 |       const fieldMap = (formConfig.googleFormFieldMap as Record<string, string>) || {};
 235 |       if (Object.keys(fieldMap).length > 0) {
 236 |         const result = await syncToGoogleFormsWebApp(
 237 |           { id: submissionId, formType, payload, email },
 238 |           { webhookUrl: env.GOOGLE_FORMS_WEBHOOK_URL, fieldMap }
 239 |         );
 240 | 
 241 |         if (result.success) {
 242 |           await db
 243 |             .update(formSubmissions)
 244 |             .set({
 245 |               googleFormSynced: true,
 246 |               googleFormResponseId: result.responseId,
 247 |               updatedAt: new Date()
 248 |             })
 249 |             .where(eq(formSubmissions.id, submissionId));
 250 |         } else {
 251 |           console.error('Google Forms sync failed:', result.error);
 252 |         }
 253 |       }
 254 | ... (5 more lines truncated)
```
##### Function/Method: `workers.hashIP` (Lines 260–269, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Hash Ip** by orchestrating `Math.abs`, `salted.charCodeAt`.
- **Signature & Contract:** Public `typescript` routine `hashIP` (lines 260–269, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `Math.abs`, `salted.charCodeAt`.
```typescript
 260 | function hashIP(ip: string): string {
 261 |   // Simple hash - in production use crypto.subtle
 262 |   let hash = 0;
 263 |   const salted = ip + 'route26-salt-2024';
 264 |   for (let i = 0; i < salted.length; i++) {
 265 |     hash = ((hash << 5) - hash) + salted.charCodeAt(i);
 266 |     hash |= 0;
 267 |   }
 268 |   return Math.abs(hash).toString(16).padStart(16, '0');
 269 | }
```
##### Function/Method: `workers.adminMiddleware` (Lines 275–281, CC=4)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Admin Middleware** by orchestrating `c.req.header`, `c.req.query`, `next`.
- **Signature & Contract:** Public asynchronous `typescript` routine `adminMiddleware` (lines 275–281, CC=4) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!apiKey || apiKey !== c.env.ADMIN_API_KEY) {`. Invokes: `c.req.header`, `c.req.query`, `next`.- **Error Handling:** Handles errors/exceptions via: `throw new HTTPException(401, { message: 'Invalid or missing API key' });`.
```typescript
 275 | const adminMiddleware = async (c: any, next: any) => {
 276 |   const apiKey = c.req.header('X-API-Key') || c.req.query('api_key');
 277 |   if (!apiKey || apiKey !== c.env.ADMIN_API_KEY) {
 278 |     throw new HTTPException(401, { message: 'Invalid or missing API key' });
 279 |   }
 280 |   await next();
 281 | };
```
##### Function/Method: `workers.get_api_admin_submissions` (Lines 286–326, CC=10)
- **Business & Architectural Role:** Middle-Tier API Handler for `GET /api/admin/submissions` (Express/Hono)
- **Purpose:** List submissions with pagination & filters
- **Signature & Contract:** Public asynchronous `typescript` routine `get_api_admin_submissions` (lines 286–326, CC=10) taking `none`.
- **Control Flow & Calls:** Branches on 6 condition(s): `if (formType) conditions.push(eq(formSubmissions.formType, formType));`; `if (status) conditions.push(eq(formSubmissions.status, status));`; `if (email) conditions.push(eq(formSubmissions.email, email));`; `if (dateFrom) conditions.push(sql`${formSubmissions.createdAt} >= ${new Date(dateFrom)}`);`. Invokes: `Math.ceil`, `Math.min`, `Promise.all`, `and`, `c.json`, `c.req.query`.- **Side Effects & Post-Conditions:** Persists/mutates state via `sql`${formsubmissions.createdat} <= ${new date`, `sql`${formsubmissions.createdat} >= ${new date`.
```typescript
 286 | app.get('/api/admin/submissions', async (c) => {
 287 |   const db = await ensureDb(c);
 288 | 
 289 |   const page = parseInt(c.req.query('page') || '1', 10);
 290 |   const limit = Math.min(parseInt(c.req.query('limit') || '50', 10), 100);
 291 |   const offset = (page - 1) * limit;
 292 | 
 293 |   const formType = c.req.query('form_type');
 294 |   const status = c.req.query('status');
 295 |   const email = c.req.query('email');
 296 |   const dateFrom = c.req.query('date_from');
 297 |   const dateTo = c.req.query('date_to');
 298 | 
 299 |   let query = db.select().from(formSubmissions);
 300 |   const conditions = [];
 301 | 
 302 |   if (formType) conditions.push(eq(formSubmissions.formType, formType));
 303 |   if (status) conditions.push(eq(formSubmissions.status, status));
 304 |   if (email) conditions.push(eq(formSubmissions.email, email));
 305 |   if (dateFrom) conditions.push(sql`${formSubmissions.createdAt} >= ${new Date(dateFrom)}`);
 306 |   if (dateTo) conditions.push(sql`${formSubmissions.createdAt} <= ${new Date(dateTo)}`);
 307 | 
 308 |   if (conditions.length > 0) {
 309 |     query = query.where(and(...conditions));
 310 |   }
 311 | 
 312 |   const [submissions, [{ total }]] = await Promise.all([
 313 |     query.orderBy(desc(formSubmissions.createdAt)).limit(limit).offset(offset),
 314 |     db.select({ total: count() }).from(formSubmissions).where(conditions.length > 0 ? and(...conditions) : undefined),
 315 |   ]);
 316 | 
 317 |   return c.json({
 318 |     submissions,
 319 |     pagination: {
 320 |       page,
 321 |       limit,
 322 |       total,
 323 |       totalPages: Math.ceil(total / limit),
 324 |     },
 325 |   });
 326 | });
```
##### Function/Method: `workers.get_api_admin_submissions_id` (Lines 329–344, CC=2)
- **Business & Architectural Role:** Middle-Tier API Handler for `GET /api/admin/submissions/:id` (Express/Hono)
- **Purpose:** Get single submission
- **Signature & Contract:** Public asynchronous `typescript` routine `get_api_admin_submissions_id` (lines 329–344, CC=2) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!submission) {`. Invokes: `c.json`, `c.req.param`, `db
    .select`, `ensureDb`, `eq`.- **Error Handling:** Handles errors/exceptions via: `throw new HTTPException(404, { message: 'Submission not found' });`.
```typescript
 329 | app.get('/api/admin/submissions/:id', async (c) => {
 330 |   const db = await ensureDb(c);
 331 |   const id = c.req.param('id');
 332 | 
 333 |   const [submission] = await db
 334 |     .select()
 335 |     .from(formSubmissions)
 336 |     .where(eq(formSubmissions.id, id))
 337 |     .limit(1);
 338 | 
 339 |   if (!submission) {
 340 |     throw new HTTPException(404, { message: 'Submission not found' });
 341 |   }
 342 | 
 343 |   return c.json({ submission });
 344 | });
```
##### Function/Method: `workers.patch_api_admin_submissions_id` (Lines 347–371, CC=4)
- **Business & Architectural Role:** Middle-Tier API Handler for `PATCH /api/admin/submissions/:id` (Express/Hono)
- **Purpose:** Update submission status
- **Signature & Contract:** Public asynchronous `typescript` routine `patch_api_admin_submissions_id` (lines 347–371, CC=4) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (body.status && !allowedStatuses.includes(body.status)) {`; `if (!updated) {`. Invokes: `allowedStatuses.includes`, `c.json`, `c.req.json`, `c.req.param`, `db
    .update`, `ensureDb`.- **Error Handling:** Handles errors/exceptions via: `throw new HTTPException(400, { message: 'Invalid status' });`; `throw new HTTPException(404, { message: 'Submission not found' });`.- **Side Effects & Post-Conditions:** Persists/mutates state via `db
    .update`.
```typescript
 347 | app.patch('/api/admin/submissions/:id', async (c) => {
 348 |   const db = await ensureDb(c);
 349 |   const id = c.req.param('id');
 350 |   const body = await c.req.json();
 351 | 
 352 |   const allowedStatuses = ['new', 'contacted', 'qualified', 'spam', 'archived'];
 353 |   if (body.status && !allowedStatuses.includes(body.status)) {
 354 |     throw new HTTPException(400, { message: 'Invalid status' });
 355 |   }
 356 | 
 357 |   const [updated] = await db
 358 |     .update(formSubmissions)
 359 |     .set({
 360 |       status: body.status,
 361 |       updatedAt: new Date()
 362 |     })
 363 |     .where(eq(formSubmissions.id, id))
 364 |     .returning();
 365 | 
 366 |   if (!updated) {
 367 |     throw new HTTPException(404, { message: 'Submission not found' });
 368 |   }
 369 | 
 370 |   return c.json({ submission: updated });
 371 | });
```
##### Function/Method: `workers.get_api_admin_forms` (Lines 374–378, CC=1)
- **Business & Architectural Role:** Middle-Tier API Handler for `GET /api/admin/forms` (Express/Hono)
- **Purpose:** Get form configs
- **Signature & Contract:** Public asynchronous `typescript` routine `get_api_admin_forms` (lines 374–378, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `c.json`, `db.select`, `ensureDb`.
```typescript
 374 | app.get('/api/admin/forms', async (c) => {
 375 |   const db = await ensureDb(c);
 376 |   const configs = await db.select().from(formConfigs).orderBy(formConfigs.name);
 377 |   return c.json({ forms: configs });
 378 | });
```
##### Function/Method: `workers.post_api_admin_forms` (Lines 381–415, CC=7)
- **Business & Architectural Role:** Middle-Tier API Handler for `POST /api/admin/forms` (Express/Hono)
- **Purpose:** Create/update form config
- **Signature & Contract:** Public asynchronous `typescript` routine `post_api_admin_forms` (lines 381–415, CC=7) taking `none`.
- **Control Flow & Calls:** Invokes: `c.json`, `c.req.json`, `db
    .insert`, `ensureDb`.- **Side Effects & Post-Conditions:** Persists/mutates state via `db
    .insert`.
```typescript
 381 | app.post('/api/admin/forms', async (c) => {
 382 |   const db = await ensureDb(c);
 383 |   const body = await c.req.json();
 384 | 
 385 |   const [config] = await db
 386 |     .insert(formConfigs)
 387 |     .values({
 388 |       id: body.id,
 389 |       name: body.name,
 390 |       description: body.description,
 391 |       requiredFields: body.requiredFields || [],
 392 |       googleFormId: body.googleFormId,
 393 |       googleFormFieldMap: body.googleFormFieldMap || {},
 394 |       notificationEmails: body.notificationEmails || [],
 395 |       autoReplyTemplate: body.autoReplyTemplate,
 396 |       isActive: body.isActive !== false,
 397 |     })
 398 |     .onConflictDoUpdate({
 399 |       target: formConfigs.id,
 400 |       set: {
 401 |         name: body.name,
 402 |         description: body.description,
 403 |         requiredFields: body.requiredFields || [],
 404 |         googleFormId: body.googleFormId,
 405 |         googleFormFieldMap: body.googleFormFieldMap || {},
 406 |         notificationEmails: body.notificationEmails || [],
 407 |         autoReplyTemplate: body.autoReplyTemplate,
 408 |         isActive: body.isActive !== false,
 409 |         updatedAt: new Date(),
 410 |       },
 411 |     })
 412 |     .returning();
 413 | 
 414 |   return c.json({ form: config });
 415 | });
```
##### Function/Method: `workers.get_api_admin_stats` (Lines 418–458, CC=6)
- **Business & Architectural Role:** Middle-Tier API Handler for `GET /api/admin/stats` (Express/Hono)
- **Purpose:** Get submission stats
- **Signature & Contract:** Public asynchronous `typescript` routine `get_api_admin_stats` (lines 418–458, CC=6) taking `none`.
- **Control Flow & Calls:** Invokes: `Object.entries`, `Promise.all`, `byStatus.reduce`, `byType.reduce`, `c.json`, `count`.
```typescript
 418 | app.get('/api/admin/stats', async (c) => {
 419 |   const db = await ensureDb(c);
 420 | 
 421 |   const [totalResult, byType, byStatus, recent] = await Promise.all([
 422 |     db.select({ total: count() }).from(formSubmissions),
 423 |     db.select({ formType: formSubmissions.formType, count: count() })
 424 |       .from(formSubmissions)
 425 |       .groupBy(formSubmissions.formType),
 426 |     db.select({ status: formSubmissions.status, count: count() })
 427 |       .from(formSubmissions)
 428 |       .groupBy(formSubmissions.status),
 429 |     db.select().from(formSubmissions).orderBy(desc(formSubmissions.createdAt)).limit(10),
 430 |   ]);
 431 | 
 432 |   // Top destinations from travel-inquiry forms
 433 |   const travelSubmissions = await db
 434 |     .select({ payload: formSubmissions.payload })
 435 |     .from(formSubmissions)
 436 |     .where(eq(formSubmissions.formType, 'travel-inquiry'));
 437 | 
 438 |   const destinationCounts: Record<string, number> = {};
 439 |   for (const s of travelSubmissions) {
 440 |     const dests = (s.payload.destinations as string[]) || [];
 441 |     for (const d of dests) {
 442 |       destinationCounts[d] = (destinationCounts[d] || 0) + 1;
 443 |     }
 444 |   }
 445 | 
 446 |   const topDestinations = Object.entries(destinationCounts)
 447 |     .sort((a, b) => b[1] - a[1])
 448 |     .slice(0, 10)
 449 |     .map(([destination, count]) => ({ destination, count }));
 450 | 
 451 |   return c.json({
 452 |     total: totalResult[0]?.total || 0,
 453 |     byType: byType.reduce((acc, r) => ({ ...acc, [r.formType]: r.count }), {}),
 454 |     byStatus: byStatus.reduce((acc, r) => ({ ...acc, [r.status]: r.count }), {}),
 455 |     topDestinations,
 456 |     recent,
 457 |   });
 458 | });
```
##### Function/Method: `workers.entries_cb_447` (Lines 447–447, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Entries Cb 447** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `entries_cb_447` (lines 447–447, CC=1) taking `none`.

```typescript
 447 |     .sort((a, b) => b[1] - a[1])
```
##### Function/Method: `workers.entries_cb_449` (Lines 449–449, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Entries Cb 449** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `entries_cb_449` (lines 449–449, CC=1) taking `none`.

```typescript
 449 |     .map(([destination, count]) => ({ destination, count }));
```
##### Function/Method: `workers.reduce_cb_453` (Lines 453–453, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Reduce Cb 453** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `reduce_cb_453` (lines 453–453, CC=1) taking `none`.

```typescript
 453 |     byType: byType.reduce((acc, r) => ({ ...acc, [r.formType]: r.count }), {}),
```
##### Function/Method: `workers.reduce_cb_454` (Lines 454–454, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Reduce Cb 454** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `reduce_cb_454` (lines 454–454, CC=1) taking `none`.

```typescript
 454 |     byStatus: byStatus.reduce((acc, r) => ({ ...acc, [r.status]: r.count }), {}),
```
##### Function/Method: `workers.post_api_webhooks_google_forms` (Lines 465–482, CC=3)
- **Business & Architectural Role:** Middle-Tier API Handler for `POST /api/webhooks/google-forms` (Express/Hono)
- **Purpose:** If Google Forms sends webhook back to us (for confirmation)
- **Signature & Contract:** Public asynchronous `typescript` routine `post_api_webhooks_google_forms` (lines 465–482, CC=3) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (body.submission_id && body.response_id) {`. Invokes: `c.json`, `c.req.json`, `db
      .update`, `ensureDb`, `eq`.- **Side Effects & Post-Conditions:** Persists/mutates state via `db
      .update`.
```typescript
 465 | app.post('/api/webhooks/google-forms', async (c) => {
 466 |   const db = await ensureDb(c);
 467 |   const body = await c.req.json();
 468 | 
 469 |   // Update submission with Google Forms response ID
 470 |   if (body.submission_id && body.response_id) {
 471 |     await db
 472 |       .update(formSubmissions)
 473 |       .set({
 474 |         googleFormSynced: true,
 475 |         googleFormResponseId: body.response_id,
 476 |         updatedAt: new Date()
 477 |       })
 478 |       .where(eq(formSubmissions.id, body.submission_id));
 479 |   }
 480 | 
 481 |   return c.json({ success: true });
 482 | });
```
##### Function/Method: `workers.onError_cb_488` (Lines 488–503, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **On Error Cb 488** by orchestrating `c.json`, `console.error`.
- **Signature & Contract:** Public `typescript` routine `onError_cb_488` (lines 488–503, CC=2) taking `none`.
- **Input Validation & Guards:** Validates business pre-conditions via: `if (err instanceof HTTPException) {`.- **Control Flow & Calls:** Branches on 1 condition(s): `if (err instanceof HTTPException) {`. Invokes: `c.json`, `console.error`.
```typescript
 488 | app.onError((err, c) => {
 489 |   console.error('Worker error:', err);
 490 | 
 491 |   if (err instanceof HTTPException) {
 492 |     return c.json({
 493 |       success: false,
 494 |       message: err.message,
 495 |       cause: err.cause
 496 |     }, err.status);
 497 |   }
 498 | 
 499 |   return c.json({
 500 |     success: false,
 501 |     message: 'Internal server error'
 502 |   }, 500);
 503 | });
```
##### Function/Method: `workers.notFound_cb_505` (Lines 505–505, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Not Found Cb 505** by orchestrating `c.json`.
- **Signature & Contract:** Public `typescript` routine `notFound_cb_505` (lines 505–505, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `c.json`.
```typescript
 505 | app.notFound((c) => c.json({ success: false, message: 'Not found' }, 404));
```

#### File: `workers/form-handler/src/services/email.ts` (typescript)
`workers/form-handler/src/services/email.ts` is a 315-line `typescript` file belonging to module `workers`. It uses standard language runtime and fulfills the architectural role(s) of Service_Layer. It defines 3 class(es)/type(s), 19 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { Resend } from 'resend';`
- **`EmailConfig`** (lines 9–13): exposes no methods.
- **`EmailOptions`** (lines 15–24): exposes no methods.
- **`EmailResult`** (lines 26–30): exposes no methods.

##### Function/Method: `workers.getResend` (Lines 34–39, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Get Resend** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `getResend` (lines 34–39, CC=2) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!resendInstance) {`.
```typescript
  34 | function getResend(apiKey: string): Resend {
  35 |   if (!resendInstance) {
  36 |     resendInstance = new Resend(apiKey);
  37 |   }
  38 |   return resendInstance;
  39 | }
```
##### Function/Method: `workers.sendEmail` (Lines 41–68, CC=11)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Send Email** by orchestrating `Array.isArray`, `getResend`, `resend.emails.send`.
- **Signature & Contract:** Public asynchronous `typescript` routine `sendEmail` (lines 41–68, CC=11) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (error) {`. Invokes: `Array.isArray`, `getResend`, `resend.emails.send`.- **Error Handling:** Handles errors/exceptions via: `try {`; `catch (error) {`.- **Side Effects & Post-Conditions:** Publishes events via `getresend`, `resend.emails.send`.
```typescript
  41 | export async function sendEmail(
  42 |   env: { RESEND_API_KEY: string; FROM_EMAIL?: string; FROM_NAME?: string },
  43 |   options: EmailOptions
  44 | ): Promise<EmailResult> {
  45 |   try {
  46 |     const resend = getResend(env.RESEND_API_KEY);
  47 | 
  48 |     const { data, error } = await resend.emails.send({
  49 |       from: `${env.FROM_NAME || 'Route26Holidays'} <${env.FROM_EMAIL || 'forms@route26holidays.com'}>`,
  50 |       to: Array.isArray(options.to) ? options.to : [options.to],
  51 |       subject: options.subject,
  52 |       text: options.text,
  53 |       html: options.html,
  54 |       replyTo: options.replyTo,
  55 |       cc: options.cc ? (Array.isArray(options.cc) ? options.cc : [options.cc]) : undefined,
  56 |       bcc: options.bcc ? (Array.isArray(options.bcc) ? options.bcc : [options.bcc]) : undefined,
  57 |       tags: options.tags,
  58 |     });
  59 | 
  60 |     if (error) {
  61 |       return { success: false, error: error.message };
  62 |     }
  63 | 
  64 |     return { success: true, id: data?.id };
  65 |   } catch (error) {
  66 |     return { success: false, error: error instanceof Error ? error.message : 'Unknown error' };
  67 |   }
  68 | }
```
##### Function/Method: `workers.sendSubmissionNotification` (Lines 73–157, CC=9)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Notification email for new form submission
- **Signature & Contract:** Public asynchronous `typescript` routine `sendSubmissionNotification` (lines 73–157, CC=9) taking `none`.
- **Control Flow & Calls:** Invokes: `Array.isArray`, `Object.entries`, `formatFieldName`, `new Date`, `results.push`, `sendEmail`.- **Side Effects & Post-Conditions:** Publishes events via `sendemail`.
```typescript
  73 | export async function sendSubmissionNotification(
  74 |   env: { RESEND_API_KEY: string; FROM_EMAIL?: string; FROM_NAME?: string },
  75 |   submission: { id: string; formType: string; payload: Record<string, unknown>; email?: string },
  76 |   notificationEmails: string[],
  77 |   formName: string
  78 | ): Promise<EmailResult[]> {
  79 |   const results: EmailResult[] = [];
  80 | 
  81 |   const formattedPayload = Object.entries(submission.payload)
  82 |     .filter(([_, v]) => v !== undefined && v !== null && v !== '')
  83 |     .map(([k, v]) => `<tr><td style="padding: 8px; font-weight: bold; color: #374151;">${formatFieldName(k)}</td><td style="padding: 8px; color: #1f2937;">${Array.isArray(v) ? v.join(', ') : v}</td></tr>`)
  84 |     .join('');
  85 | 
  86 |   const html = `
  87 |     <!DOCTYPE html>
  88 |     <html>
  89 |     <head>
  90 |       <meta charset="utf-8">
  91 |       <meta name="viewport" content="width=device-width, initial-scale=1.0">
  92 |     </head>
  93 |     <body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.6; color: #1f2937; max-width: 600px; margin: 0 auto; padding: 20px;">
  94 |       <div style="background: linear-gradient(135deg, #0c93e7 0%, #064f84 100%); padding: 30px; border-radius: 12px 12px 0 0;">
  95 |         <h1 style="color: white; margin: 0; font-size: 24px;">New ${formName} Submission</h1>
  96 |         <p style="color: rgba(255,255,255,0.9); margin: 8px 0 0;">Received at ${new Date().toLocaleString()}</p>
  97 |       </div>
  98 | 
  99 |       <div style="background: #f9fafb; padding: 30px; border-radius: 0 0 12px 12px; border: 1px solid #e5e7eb; border-top: none;">
 100 |         <table style="width: 100%; border-collapse: collapse; background: white; border-radius: 8px; overflow: hidden; box-shadow: 0 1px 3px rgba(0,0,0,0.1);">
 101 |           ${formattedPayload}
 102 |         </table>
 103 | 
 104 |         <div style="margin-top: 24px; padding: 16px; background: #eff6ff; border-radius: 8px; border-left: 4px solid #0c93e7;">
 105 |           <p style="margin: 0; font-size: 14px; color: #1e40af;">
 106 |             <strong>Submission ID:</strong> ${submission.id}<br>
 107 |             <strong>Form Type:</strong> ${submission.formType}<br>
 108 |             ${submission.email ? `<strong>Contact Email:</strong> ${submission.email}` : ''}
 109 |           </p>
 110 |         </div>
 111 | 
 112 |         <div style="margin-top: 24px; text-align: center;">
 113 |           <a href="https://admin.route26holidays.com/submissions/${submission.id}"
 114 |              style="display: inline-block; padding: 12px 24px; background: #0c93e7; color: white; text-decoration: none; border-radius: 8px; font-weight: 600;">
 115 |             View in Admin Dashboard
 116 |           </a>
 117 |         </div>
 118 | ... (40 more lines truncated)
```
##### Function/Method: `workers.entries_cb_82` (Lines 82–82, CC=3)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Entries Cb 82** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `entries_cb_82` (lines 82–82, CC=3) taking `none`.

```typescript
  82 |     .filter(([_, v]) => v !== undefined && v !== null && v !== '')
```
##### Function/Method: `workers.entries_cb_83` (Lines 83–83, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Entries Cb 83** by orchestrating `Array.isArray`, `formatFieldName`, `v.join`.
- **Signature & Contract:** Public `typescript` routine `entries_cb_83` (lines 83–83, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `Array.isArray`, `formatFieldName`, `v.join`.
```typescript
  83 |     .map(([k, v]) => `<tr><td style="padding: 8px; font-weight: bold; color: #374151;">${formatFieldName(k)}</td><td style="padding: 8px; color: #1f2937;">${Array.isArray(v) ? v.join(', ') : v}</td></tr>`)
```
##### Function/Method: `workers.entries_cb_131` (Lines 131–131, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Entries Cb 131** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `entries_cb_131` (lines 131–131, CC=1) taking `none`.

```typescript
 131 |   .filter(([_, v]) => v !== undefined && v !== null && v !== '')
```
##### Function/Method: `workers.entries_cb_132` (Lines 132–132, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Entries Cb 132** by orchestrating `Array.isArray`, `formatFieldName`, `v.join`.
- **Signature & Contract:** Public `typescript` routine `entries_cb_132` (lines 132–132, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `Array.isArray`, `formatFieldName`, `v.join`.
```typescript
 132 |   .map(([k, v]) => `${formatFieldName(k)}: ${Array.isArray(v) ? v.join(', ') : v}`)
```
##### Function/Method: `workers.sendAutoReply` (Lines 162–224, CC=6)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Auto-reply email to form submitter
- **Signature & Contract:** Public asynchronous `typescript` routine `sendAutoReply` (lines 162–224, CC=6) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!submission.email) {`. Invokes: `Array.isArray`, `Object.entries`, `['_gotcha', 'newsletter'].includes`, `formName.toLowerCase`, `formatFieldName`, `sendEmail`.- **Side Effects & Post-Conditions:** Publishes events via `sendemail`.
```typescript
 162 | export async function sendAutoReply(
 163 |   env: { RESEND_API_KEY: string; FROM_EMAIL?: string; FROM_NAME?: string },
 164 |   submission: { id: string; formType: string; payload: Record<string, unknown>; email?: string },
 165 |   template: string,
 166 |   formName: string
 167 | ): Promise<EmailResult> {
 168 |   if (!submission.email) {
 169 |     return { success: false, error: 'No email provided for auto-reply' };
 170 |   }
 171 | 
 172 |   const html = `
 173 |     <!DOCTYPE html>
 174 |     <html>
 175 |     <head>
 176 |       <meta charset="utf-8">
 177 |       <meta name="viewport" content="width=device-width, initial-scale=1.0">
 178 |     </head>
 179 |     <body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.6; color: #1f2937; max-width: 600px; margin: 0 auto; padding: 20px;">
 180 |       <div style="background: linear-gradient(135deg, #0c93e7 0%, #064f84 100%); padding: 30px; border-radius: 12px 12px 0 0; text-align: center;">
 181 |         <h1 style="color: white; margin: 0; font-size: 28px;">Thank You!</h1>
 182 |         <p style="color: rgba(255,255,255,0.9); margin: 8px 0 0;">We received your ${formName.toLowerCase()}</p>
 183 |       </div>
 184 | 
 185 |       <div style="background: #f9fafb; padding: 30px; border-radius: 0 0 12px 12px; border: 1px solid #e5e7eb; border-top: none;">
 186 |         <p style="font-size: 16px; color: #374151;">${template}</p>
 187 | 
 188 |         <div style="margin-top: 24px; padding: 20px; background: white; border-radius: 8px; border: 1px solid #e5e7eb;">
 189 |           <p style="margin: 0 0 12px; font-weight: 600; color: #1f2937;">What you submitted:</p>
 190 |           <ul style="margin: 0; padding-left: 20px; color: #4b5563;">
 191 |             ${Object.entries(submission.payload)
 192 |               .filter(([k, v]) => v !== undefined && v !== null && v !== '' && !['_gotcha', 'newsletter'].includes(k))
 193 |               .map(([k, v]) => `<li><strong>${formatFieldName(k)}:</strong> ${Array.isArray(v) ? v.join(', ') : v}</li>`)
 194 |               .join('')}
 195 |           </ul>
 196 |         </div>
 197 | 
 198 |         <div style="margin-top: 24px; padding: 16px; background: #fef3c7; border-radius: 8px; border-left: 4px solid #f59e0b;">
 199 |           <p style="margin: 0; font-size: 14px; color: #92400e;">
 200 |             <strong>Reference ID:</strong> ${submission.id}<br>
 201 |             Save this ID for any follow-up inquiries.
 202 |           </p>
 203 |         </div>
 204 |       </div>
 205 | 
 206 |       <p style="text-align: center; color: #9ca3af; font-size: 12px; margin-top: 20px;">
 207 | ... (18 more lines truncated)
```
##### Function/Method: `workers.entries_cb_192` (Lines 192–192, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Entries Cb 192** by orchestrating `['_gotcha', 'newsletter'].includes`.
- **Signature & Contract:** Public `typescript` routine `entries_cb_192` (lines 192–192, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `['_gotcha', 'newsletter'].includes`.
```typescript
 192 |               .filter(([k, v]) => v !== undefined && v !== null && v !== '' && !['_gotcha', 'newsletter'].includes(k))
```
##### Function/Method: `workers.entries_cb_193` (Lines 193–193, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Entries Cb 193** by orchestrating `Array.isArray`, `formatFieldName`, `v.join`.
- **Signature & Contract:** Public `typescript` routine `entries_cb_193` (lines 193–193, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `Array.isArray`, `formatFieldName`, `v.join`.
```typescript
 193 |               .map(([k, v]) => `<li><strong>${formatFieldName(k)}:</strong> ${Array.isArray(v) ? v.join(', ') : v}</li>`)
```
##### Function/Method: `workers.v` (Lines 217–217, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **V** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `v` (lines 217–217, CC=1) taking `none`.

```typescript
 217 |     text: `${template}\n\nReference ID: ${submission.id}\n\nWhat you submitted:\n${Object.entries(submission.payload).filter(([_, v]) => v).map(([k, v]) => `${k}: ${v}`).join('\n')}`,
```
##### Function/Method: `workers.entries_cb_217` (Lines 217–217, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Entries Cb 217** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `entries_cb_217` (lines 217–217, CC=1) taking `none`.

```typescript
 217 |     text: `${template}\n\nReference ID: ${submission.id}\n\nWhat you submitted:\n${Object.entries(submission.payload).filter(([_, v]) => v).map(([k, v]) => `${k}: ${v}`).join('\n')}`,
```
##### Function/Method: `workers.formatFieldName` (Lines 226–232, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Format Field Name** by orchestrating `c.toUpperCase`, `field
    .replace`.
- **Signature & Contract:** Public `typescript` routine `formatFieldName` (lines 226–232, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `c.toUpperCase`, `field
    .replace`.
```typescript
 226 | function formatFieldName(field: string): string {
 227 |   return field
 228 |     .replace(/([A-Z])/g, ' $1')
 229 |     .replace(/_/g, ' ')
 230 |     .replace(/^\w/, c => c.toUpperCase())
 231 |     .replace(/\b\w/g, c => c.toUpperCase());
 232 | }
```
##### Function/Method: `workers.c` (Lines 230–230, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **C** by orchestrating `c.toUpperCase`.
- **Signature & Contract:** Public `typescript` routine `c` (lines 230–230, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `c.toUpperCase`.
```typescript
 230 |     .replace(/^\w/, c => c.toUpperCase())
```
##### Function/Method: `workers.c` (Lines 231–231, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **C** by orchestrating `c.toUpperCase`.
- **Signature & Contract:** Public `typescript` routine `c` (lines 231–231, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `c.toUpperCase`.
```typescript
 231 |     .replace(/\b\w/g, c => c.toUpperCase());
```
##### Function/Method: `workers.sendWeeklyDigest` (Lines 237–315, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Weekly digest email for admin
- **Signature & Contract:** Public asynchronous `typescript` routine `sendWeeklyDigest` (lines 237–315, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `Object.entries`, `Object.values`, `results.push`, `sendEmail`, `stats.period.end.toLocaleDateString`, `stats.period.start.toLocaleDateString`.- **Side Effects & Post-Conditions:** Publishes events via `sendemail`.
```typescript
 237 | export async function sendWeeklyDigest(
 238 |   env: { RESEND_API_KEY: string; FROM_EMAIL?: string; FROM_NAME?: string },
 239 |   stats: {
 240 |     totalSubmissions: number;
 241 |     byType: Record<string, number>;
 242 |     byStatus: Record<string, number>;
 243 |     topDestinations: Array<{ destination: string; count: number }>;
 244 |     period: { start: Date; end: Date };
 245 |   },
 246 |   adminEmails: string[]
 247 | ): Promise<EmailResult[]> {
 248 |   const results: EmailResult[] = [];
 249 | 
 250 |   const html = `
 251 |     <!DOCTYPE html>
 252 |     <html>
 253 |     <body style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; line-height: 1.6; color: #1f2937; max-width: 600px; margin: 0 auto; padding: 20px;">
 254 |       <div style="background: linear-gradient(135deg, #0c93e7 0%, #064f84 100%); padding: 30px; border-radius: 12px 12px 0 0;">
 255 |         <h1 style="color: white; margin: 0;">Weekly Submissions Digest</h1>
 256 |         <p style="color: rgba(255,255,255,0.9); margin: 8px 0 0;">
 257 |           ${stats.period.start.toLocaleDateString()} - ${stats.period.end.toLocaleDateString()}
 258 |         </p>
 259 |       </div>
 260 | 
 261 |       <div style="background: #f9fafb; padding: 30px; border-radius: 0 0 12px 12px; border: 1px solid #e5e7eb; border-top: none;">
 262 |         <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin-bottom: 24px;">
 263 |           <div style="background: white; padding: 20px; border-radius: 8px; text-align: center;">
 264 |             <div style="font-size: 32px; font-weight: bold; color: #0c93e7;">${stats.totalSubmissions}</div>
 265 |             <div style="color: #6b7280; font-size: 14px;">Total Submissions</div>
 266 |           </div>
 267 |           <div style="background: white; padding: 20px; border-radius: 8px; text-align: center;">
 268 |             <div style="font-size: 32px; font-weight: bold; color: #059669;">${Object.values(stats.byStatus).reduce((a, b) => a + b, 0)}</div>
 269 |             <div style="color: #6b7280; font-size: 14px;">New Leads</div>
 270 |           </div>
 271 |         </div>
 272 | 
 273 |         <h3 style="color: #1f2937; margin-bottom: 16px;">By Form Type</h3>
 274 |         <table style="width: 100%; border-collapse: collapse; margin-bottom: 24px;">
 275 |           ${Object.entries(stats.byType).map(([type, count]) => `
 276 |             <tr style="border-bottom: 1px solid #e5e7eb;">
 277 |               <td style="padding: 12px; font-weight: 500;">${type}</td>
 278 |               <td style="padding: 12px; text-align: right; color: #0c93e7; font-weight: 600;">${count}</td>
 279 |             </tr>
 280 |           `).join('')}
 281 |         </table>
 282 | ... (34 more lines truncated)
```
##### Function/Method: `workers.values_cb_268` (Lines 268–268, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Values Cb 268** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `values_cb_268` (lines 268–268, CC=1) taking `none`.

```typescript
 268 |             <div style="font-size: 32px; font-weight: bold; color: #059669;">${Object.values(stats.byStatus).reduce((a, b) => a + b, 0)}</div>
```
##### Function/Method: `workers.entries_cb_275` (Lines 275–280, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Entries Cb 275** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `entries_cb_275` (lines 275–280, CC=1) taking `none`.

```typescript
 275 |           ${Object.entries(stats.byType).map(([type, count]) => `
 276 |             <tr style="border-bottom: 1px solid #e5e7eb;">
 277 |               <td style="padding: 12px; font-weight: 500;">${type}</td>
 278 |               <td style="padding: 12px; text-align: right; color: #0c93e7; font-weight: 600;">${count}</td>
 279 |             </tr>
 280 |           `).join('')}
```
##### Function/Method: `workers.slice_cb_285` (Lines 285–290, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Slice Cb 285** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `slice_cb_285` (lines 285–290, CC=1) taking `none`.

```typescript
 285 |           ${stats.topDestinations.slice(0, 5).map((d, i) => `
 286 |             <tr style="border-bottom: 1px solid #e5e7eb;">
 287 |               <td style="padding: 12px;">${i + 1}. ${d.destination}</td>
 288 |               <td style="padding: 12px; text-align: right; font-weight: 600;">${d.count}</td>
 289 |             </tr>
 290 |           `).join('')}
```

#### File: `workers/form-handler/src/services/google-forms.ts` (typescript)
`workers/form-handler/src/services/google-forms.ts` is a 262-line `typescript` file belonging to module `workers`. It uses Astro, Auth/Security (JWT/OTP/SMTP) and fulfills the architectural role(s) of Service_Layer. It defines 2 class(es)/type(s), 7 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- **`GoogleFormConfig`** (lines 14–19): exposes no methods.
- **`SyncResult`** (lines 21–25): exposes no methods.

##### Function/Method: `workers.syncToGoogleFormsWebApp` (Lines 31–68, CC=10)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Sync submission to Google Forms via Web App (Google Apps Script) This is the simpler, free approach that works with personal Google accounts
- **Signature & Contract:** Public asynchronous `typescript` routine `syncToGoogleFormsWebApp` (lines 31–68, CC=10) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (value !== undefined && value !== null && value !== '') {`; `if (!response.ok) {`. Invokes: `Array.isArray`, `Object.entries`, `String`, `fetch`, `formData.append`, `new Date`.- **Error Handling:** Handles errors/exceptions via: `try {`; `throw new Error(`Google Forms webhook failed: ${response.status} ${text}`);`; `catch (error) {`.- **Side Effects & Post-Conditions:** Calls external apis via `fetch`.
```typescript
  31 | export async function syncToGoogleFormsWebApp(
  32 |   submission: { id: string; formType: string; payload: Record<string, unknown>; email?: string },
  33 |   config: GoogleFormConfig
  34 | ): Promise<SyncResult> {
  35 |   try {
  36 |     // Map our fields to Google Form entry IDs
  37 |     const formData = new FormData();
  38 | 
  39 |     // Add all mapped fields
  40 |     for (const [ourField, googleEntryId] of Object.entries(config.fieldMap)) {
  41 |       const value = submission.payload[ourField];
  42 |       if (value !== undefined && value !== null && value !== '') {
  43 |         formData.append(`entry.${googleEntryId}`, Array.isArray(value) ? value.join(', ') : String(value));
  44 |       }
  45 |     }
  46 | 
  47 |     // Add metadata
  48 |     formData.append('submission_id', submission.id);
  49 |     formData.append('form_type', submission.formType);
  50 |     formData.append('submitted_at', new Date().toISOString());
  51 | 
  52 |     const response = await fetch(config.webhookUrl, {
  53 |       method: 'POST',
  54 |       body: formData,
  55 |       // Google Apps Script web apps don't need CORS headers when deployed as "Anyone"
  56 |     });
  57 | 
  58 |     if (!response.ok) {
  59 |       const text = await response.text();
  60 |       throw new Error(`Google Forms webhook failed: ${response.status} ${text}`);
  61 |     }
  62 | 
  63 |     const result = await response.json().catch(() => ({}));
  64 |     return { success: true, responseId: result.responseId || result.id };
  65 |   } catch (error) {
  66 |     return { success: false, error: error instanceof Error ? error.message : 'Unknown error' };
  67 |   }
  68 | }
```
##### Function/Method: `workers.json_cb_63` (Lines 63–63, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Json Cb 63** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `json_cb_63` (lines 63–63, CC=1) taking `none`.

```typescript
  63 |     const result = await response.json().catch(() => ({}));
```
##### Function/Method: `workers.syncToGoogleFormsAPI` (Lines 74–116, CC=6)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Sync submission to Google Forms via Forms API (requires Google Workspace) More reliable but requires OAuth2 service account setup
- **Signature & Contract:** Public asynchronous `typescript` routine `syncToGoogleFormsAPI` (lines 74–116, CC=6) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (!config.formId || !config.accessToken) {`; `if (!response.ok) {`. Invokes: `Array.isArray`, `JSON.stringify`, `Object.entries`, `String`, `fetch`, `response.json`.- **Error Handling:** Handles errors/exceptions via: `try {`; `throw new Error(`Forms API error: ${response.status} ${JSON.stringify(error)}`);`; `catch (error) {`.- **Side Effects & Post-Conditions:** Calls external apis via `fetch`.
```typescript
  74 | export async function syncToGoogleFormsAPI(
  75 |   submission: { id: string; formType: string; payload: Record<string, unknown>; email?: string },
  76 |   config: GoogleFormConfig & { accessToken: string }
  77 | ): Promise<SyncResult> {
  78 |   if (!config.formId || !config.accessToken) {
  79 |     return { success: false, error: 'Missing formId or accessToken for Forms API' };
  80 |   }
  81 | 
  82 |   try {
  83 |     // Build the form response
  84 |     const responses = Object.entries(config.fieldMap).map(([ourField, googleEntryId]) => {
  85 |       const value = submission.payload[ourField];
  86 |       return {
  87 |         questionId: googleEntryId,
  88 |         textAnswers: {
  89 |           answers: [{ value: Array.isArray(value) ? value.join(', ') : String(value) }],
  90 |         },
  91 |       };
  92 |     });
  93 | 
  94 |     const response = await fetch(
  95 |       `https://forms.googleapis.com/v1/forms/${config.formId}/responses`,
  96 |       {
  97 |         method: 'POST',
  98 |         headers: {
  99 |           'Authorization': `Bearer ${config.accessToken}`,
 100 |           'Content-Type': 'application/json',
 101 |         },
 102 |         body: JSON.stringify({ responses }),
 103 |       }
 104 |     );
 105 | 
 106 |     if (!response.ok) {
 107 |       const error = await response.json();
 108 |       throw new Error(`Forms API error: ${response.status} ${JSON.stringify(error)}`);
 109 |     }
 110 | 
 111 |     const result = await response.json();
 112 |     return { success: true, responseId: result.responseId };
 113 |   } catch (error) {
 114 |     return { success: false, error: error instanceof Error ? error.message : 'Unknown error' };
 115 |   }
 116 | }
```
##### Function/Method: `workers.entries_cb_84` (Lines 84–92, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Build the form response
- **Signature & Contract:** Public `typescript` routine `entries_cb_84` (lines 84–92, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `Array.isArray`, `String`, `value.join`.
```typescript
  84 |     const responses = Object.entries(config.fieldMap).map(([ourField, googleEntryId]) => {
  85 |       const value = submission.payload[ourField];
  86 |       return {
  87 |         questionId: googleEntryId,
  88 |         textAnswers: {
  89 |           answers: [{ value: Array.isArray(value) ? value.join(', ') : String(value) }],
  90 |         },
  91 |       };
  92 |     });
```
##### Function/Method: `workers.getGoogleAccessToken` (Lines 122–156, CC=3)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Get Google OAuth2 access token for service account Requires: Google Cloud project, Forms API enabled, Service Account with domain-wide delegation
- **Signature & Contract:** Public asynchronous `typescript` routine `getGoogleAccessToken` (lines 122–156, CC=3) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!response.ok) {`. Invokes: `Date.now`, `Math.floor`, `fetch`, `response.json`, `response.text`, `scopes.join`.- **Error Handling:** Handles errors/exceptions via: `throw new Error(`Failed to get access token: ${await response.text()}`);`.- **Side Effects & Post-Conditions:** Calls external apis via `fetch`.
```typescript
 122 | export async function getGoogleAccessToken(
 123 |   serviceAccountEmail: string,
 124 |   privateKey: string,
 125 |   scopes: string[] = ['https://www.googleapis.com/auth/forms.responses.readonly']
 126 | ): Promise<string> {
 127 |   const now = Math.floor(Date.now() / 1000);
 128 |   const header = { alg: 'RS256', typ: 'JWT' };
 129 |   const claim = {
 130 |     iss: serviceAccountEmail,
 131 |     scope: scopes.join(' '),
 132 |     aud: 'https://oauth2.googleapis.com/token',
 133 |     exp: now + 3600,
 134 |     iat: now,
 135 |   };
 136 | 
 137 |   // In production, use proper JWT signing (jose library or Web Crypto API)
 138 |   // This is a simplified example - use @cfworker/jwt or similar in production
 139 |   const jwt = await signJWT(header, claim, privateKey);
 140 | 
 141 |   const response = await fetch('https://oauth2.googleapis.com/token', {
 142 |     method: 'POST',
 143 |     headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
 144 |     body: new URLSearchParams({
 145 |       grant_type: 'urn:ietf:params:oauth:grant-type:jwt-bearer',
 146 |       assertion: jwt,
 147 |     }),
 148 |   });
 149 | 
 150 |   if (!response.ok) {
 151 |     throw new Error(`Failed to get access token: ${await response.text()}`);
 152 |   }
 153 | 
 154 |   const data = await response.json();
 155 |   return data.access_token;
 156 | }
```
##### Function/Method: `workers.signJWT` (Lines 159–179, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Simplified JWT signing for Cloudflare Workers (use jose in production)
- **Signature & Contract:** Public asynchronous `typescript` routine `signJWT` (lines 159–179, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `JSON.stringify`, `String.fromCharCode`, `btoa`, `crypto.subtle.importKey`, `crypto.subtle.sign`, `encoder.encode`.
```typescript
 159 | async function signJWT(header: object, claim: object, privateKey: string): Promise<string> {
 160 |   const encoder = new TextEncoder();
 161 |   const headerB64 = btoa(JSON.stringify(header)).replace(/=/g, '').replace(/\+/g, '-').replace(/\//g, '_');
 162 |   const claimB64 = btoa(JSON.stringify(claim)).replace(/=/g, '').replace(/\+/g, '-').replace(/\//g, '_');
 163 |   const signingInput = `${headerB64}.${claimB64}`;
 164 | 
 165 |   // Import private key
 166 |   const key = await crypto.subtle.importKey(
 167 |     'pkcs8',
 168 |     pemToArrayBuffer(privateKey),
 169 |     { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' },
 170 |     false,
 171 |     ['sign']
 172 |   );
 173 | 
 174 |   const signature = await crypto.subtle.sign('RSASSA-PKCS1-v1_5', key, encoder.encode(signingInput));
 175 |   const signatureB64 = btoa(String.fromCharCode(...new Uint8Array(signature)))
 176 |     .replace(/=/g, '').replace(/\+/g, '-').replace(/\//g, '_');
 177 | 
 178 |   return `${signingInput}.${signatureB64}`;
 179 | }
```
##### Function/Method: `workers.pemToArrayBuffer` (Lines 181–190, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Pem To Array Buffer** by orchestrating `atob`, `binary.charCodeAt`, `pem
    .replace`.
- **Signature & Contract:** Public `typescript` routine `pemToArrayBuffer` (lines 181–190, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `atob`, `binary.charCodeAt`, `pem
    .replace`.
```typescript
 181 | function pemToArrayBuffer(pem: string): ArrayBuffer {
 182 |   const b64 = pem
 183 |     .replace(/-----BEGIN PRIVATE KEY-----/, '')
 184 |     .replace(/-----END PRIVATE KEY-----/, '')
 185 |     .replace(/\s/g, '');
 186 |   const binary = atob(b64);
 187 |   const bytes = new Uint8Array(binary.length);
 188 |   for (let i = 0; i < binary.length; i++) bytes[i] = binary.charCodeAt(i);
 189 |   return bytes.buffer;
 190 | }
```

#### File: `workers/form-handler/src/utils/rate-limit.ts` (typescript)
`workers/form-handler/src/utils/rate-limit.ts` is a 124-line `typescript` file belonging to module `workers`. It uses standard language runtime and fulfills the architectural role(s) of general source module. It defines 3 class(es)/type(s), 3 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- **`RateLimitConfig`** (lines 6–9): exposes no methods.
- **`RateLimitResult`** (lines 11–16): exposes no methods.
- **`Env`** (lines 19–21): exposes no methods.

##### Function/Method: `workers.checkRateLimit` (Lines 27–83, CC=9)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Check Rate Limit** by orchestrating `Date.now`, `JSON.stringify`, `Math.ceil`, `env.RATE_LIMIT_KV.get`.
- **Signature & Contract:** Public asynchronous `typescript` routine `checkRateLimit` (lines 27–83, CC=9) taking `none`.
- **Control Flow & Calls:** Branches on 5 condition(s): `if (env.RATE_LIMIT_KV) {`; `if (!stored || stored.windowStart < windowStart) {`; `if (stored.count >= config.maxRequests) {`; `if (!stored || stored.windowStart < windowStart) {`. Invokes: `Date.now`, `JSON.stringify`, `Math.ceil`, `env.RATE_LIMIT_KV.get`, `env.RATE_LIMIT_KV.put`, `memoryStore.get`.
```typescript
  27 | export async function checkRateLimit(
  28 |   env: Env,
  29 |   identifier: string,
  30 |   config: RateLimitConfig = { maxRequests: 100, windowMs: 60000 }
  31 | ): Promise<RateLimitResult> {
  32 |   const now = Date.now();
  33 |   const windowStart = now - config.windowMs;
  34 |   const key = `ratelimit:${identifier}`;
  35 | 
  36 |   if (env.RATE_LIMIT_KV) {
  37 |     // Production: use Cloudflare KV
  38 |     const stored = await env.RATE_LIMIT_KV.get(key, 'json') as { count: number; windowStart: number } | null;
  39 | 
  40 |     if (!stored || stored.windowStart < windowStart) {
  41 |       // New window
  42 |       await env.RATE_LIMIT_KV.put(key, JSON.stringify({ count: 1, windowStart: now }), {
  43 |         expirationTtl: Math.ceil(config.windowMs / 1000) + 10,
  44 |       });
  45 |       return { allowed: true, remaining: config.maxRequests - 1, resetTime: now + config.windowMs };
  46 |     }
  47 | 
  48 |     if (stored.count >= config.maxRequests) {
  49 |       return {
  50 |         allowed: false,
  51 |         remaining: 0,
  52 |         resetTime: stored.windowStart + config.windowMs,
  53 |         retryAfter: Math.ceil((stored.windowStart + config.windowMs - now) / 1000),
  54 |       };
  55 |     }
  56 | 
  57 |     stored.count++;
  58 |     await env.RATE_LIMIT_KV.put(key, JSON.stringify(stored), {
  59 |       expirationTtl: Math.ceil(config.windowMs / 1000) + 10,
  60 |     });
  61 |     return { allowed: true, remaining: config.maxRequests - stored.count, resetTime: stored.windowStart + config.windowMs };
  62 |   } else {
  63 |     // Local development: use memory
  64 |     const stored = memoryStore.get(key);
  65 | 
  66 |     if (!stored || stored.windowStart < windowStart) {
  67 |       memoryStore.set(key, { count: 1, windowStart: now });
  68 |       return { allowed: true, remaining: config.maxRequests - 1, resetTime: now + config.windowMs };
  69 |     }
  70 | 
  71 |     if (stored.count >= config.maxRequests) {
  72 | ... (12 more lines truncated)
```
##### Function/Method: `workers.getClientIdentifier` (Lines 89–102, CC=5)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Get client identifier for rate limiting Uses CF-Connecting-IP header (Cloudflare) or falls back to IP
- **Signature & Contract:** Public `typescript` routine `getClientIdentifier` (lines 89–102, CC=5) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (cfIp) return `ip:${cfIp}`;`; `if (forwarded) return `ip:${forwarded.split(',')[0].trim()}`;`. Invokes: `btoa`, `forwarded.split`, `request.headers.get`.
```typescript
  89 | export function getClientIdentifier(request: Request, env: Env): string {
  90 |   // Cloudflare provides real IP
  91 |   const cfIp = request.headers.get('CF-Connecting-IP');
  92 |   if (cfIp) return `ip:${cfIp}`;
  93 | 
  94 |   // Fallback to forwarded for
  95 |   const forwarded = request.headers.get('X-Forwarded-For');
  96 |   if (forwarded) return `ip:${forwarded.split(',')[0].trim()}`;
  97 | 
  98 |   // Last resort: use a hash of user agent + accept language (not great but works for dev)
  99 |   const ua = request.headers.get('User-Agent') || '';
 100 |   const lang = request.headers.get('Accept-Language') || '';
 101 |   return `ua:${btoa(ua + lang).slice(0, 32)}`;
 102 | }
```
##### Function/Method: `workers.cleanupRateLimits` (Lines 107–124, CC=4)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Clean up expired rate limit entries (run periodically)
- **Signature & Contract:** Public asynchronous `typescript` routine `cleanupRateLimits` (lines 107–124, CC=4) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (!env.RATE_LIMIT_KV) {`; `if (value.windowStart < now - 3600000) { // older than 1 hour`. Invokes: `Date.now`, `memoryStore.delete`, `memoryStore.entries`.- **Side Effects & Post-Conditions:** Persists/mutates state via `memorystore.delete`.
```typescript
 107 | export async function cleanupRateLimits(env: Env): Promise<number> {
 108 |   if (!env.RATE_LIMIT_KV) {
 109 |     // Clean memory store
 110 |     const now = Date.now();
 111 |     let cleaned = 0;
 112 |     for (const [key, value] of memoryStore.entries()) {
 113 |       if (value.windowStart < now - 3600000) { // older than 1 hour
 114 |         memoryStore.delete(key);
 115 |         cleaned++;
 116 |       }
 117 |     }
 118 |     return cleaned;
 119 |   }
 120 | 
 121 |   // KV auto-expires via TTL, but we can list and clean if needed
 122 |   // Note: KV list operations are slow, better to rely on TTL
 123 |   return 0;
 124 | }
```

#### File: `workers/form-handler/tsconfig.json` (json)
`workers/form-handler/tsconfig.json` is a 20-line `json` file belonging to module `workers`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
compilerOptions.target = ES2022
compilerOptions.module = ESNext
compilerOptions.moduleResolution = bundler
compilerOptions.lib = ES2022
compilerOptions.types = @cloudflare/workers-types, vitest/globals
compilerOptions.strict = True
compilerOptions.noEmit = True
compilerOptions.resolveJsonModule = True
compilerOptions.isolatedModules = True
compilerOptions.esModuleInterop = True
compilerOptions.skipLibCheck = True
compilerOptions.forceConsistentCasingInFileNames = True
compilerOptions.allowImportingTsExtensions = True
compilerOptions.noUncheckedIndexedAccess = True
include = src/**/*, worker-configuration.d.ts
exclude = node_modules, dist
```
#### File: `workers/form-handler/wrangler.toml` (toml)
`workers/form-handler/wrangler.toml` is a 41-line `toml` file belonging to module `workers`. It uses Config (TOML) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```toml
name = route26-form-handler
main = src/index.ts
compatibility_date = 2024-09-09
compatibility_flags = nodejs_compat
vars.ENVIRONMENT = production
vars.RATE_LIMIT_MAX = 100
d1_databases = [1 items]
observability.enabled = True
limits.cpu_ms = 50000
env.staging.name = route26-form-handler-staging
env.staging.vars.ENVIRONMENT = staging
```

---
