# Low-Level Design (LLD): ThailandHolidays_Codex (scripts)

- **Git HEAD Commit:** `949cf593517648741adc150670a06f44b700d11b`

---

## Module: `scripts`
- **Languages:** bash, javascript
- **Frameworks:** Astro, Auth/Security (JWT/OTP/SMTP), React/Next.js, SQLite (better-sqlite3)
- **Confidence Score:** **63.77%**

### Module Architectural Narrative & Runtime
Module `scripts` comprises 18 source/configuration file(s) written in bash, javascript using Astro, Auth/Security (JWT/OTP/SMTP), React/Next.js, SQLite (better-sqlite3). It implements 0 business use case(s), exposes 0 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `ea5eeca97bdfdde4561d7b66497905018e20d2aa8d6be41bc6c67e2a69b38b09`.

- **Dependencies:** No external package manifest dependencies declared.


### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `scripts/convert-manual-to-pdf.js` | javascript | 86 | 2 |
| `scripts/db-sync.sh` | bash | 361 | 1 |
| `scripts/generate-admin-360-pdf.js` | javascript | 162 | 3 |
| `scripts/generate-admin-user-manual-pdf.js` | javascript | 282 | 2 |
| `scripts/generate-client-release-summary-pdf.js` | javascript | 157 | 1 |
| `scripts/generate-client-testing-pdf.js` | javascript | 640 | 24 |
| `scripts/generate-login-2fa-report-pdf.js` | javascript | 176 | 2 |
| `scripts/generate-maintenance-pdf.js` | javascript | 547 | 1 |
| `scripts/generate-master-html-manual.js` | javascript | 1079 | 1 |
| `scripts/generate-release-report-pdf.js` | javascript | 265 | 2 |
| `scripts/generate-retention-docs.js` | javascript | 181 | 3 |
| `scripts/migrate-destinations-crud.js` | javascript | 406 | 1 |
| `scripts/migrate.js` | javascript | 20 | 1 |
| `scripts/reset-admin.js` | javascript | 67 | 1 |
| `scripts/retention-core.mjs` | javascript | 356 | 11 |
| `scripts/run-retention-maintenance.js` | javascript | 27 | 1 |
| `scripts/seed.js` | javascript | 3607 | 2 |
| `scripts/sync-prod-data.js` | javascript | 169 | 10 |


### SQL & Data Layer Table Lineage
| Table | Operation | File | Line |
| :--- | :--- | :--- | :---: |
| `production...` | `SELECT` | `scripts/db-sync.sh` | 151 |
| `production` | `SELECT` | `scripts/db-sync.sh` | 221 |
| `production` | `SELECT` | `scripts/db-sync.sh` | 226 |
| `production` | `SELECT` | `scripts/db-sync.sh` | 252 |
| `production` | `SELECT` | `scripts/db-sync.sh` | 290 |
| `Prod` | `SELECT` | `scripts/db-sync.sh` | 355 |
| `the` | `SELECT` | `scripts/generate-admin-user-manual-pdf.js` | 132 |
| `text` | `SELECT` | `scripts/generate-admin-user-manual-pdf.js` | 195 |
| `for` | `REFERENCES` | `scripts/generate-client-release-summary-pdf.js` | 98 |
| `catalog` | `SELECT` | `scripts/generate-client-testing-pdf.js` | 476 |
| `local` | `SELECT` | `scripts/generate-maintenance-pdf.js` | 237 |
| `GCP` | `SELECT` | `scripts/generate-maintenance-pdf.js` | 284 |
| `Dev` | `SELECT` | `scripts/generate-maintenance-pdf.js` | 367 |
| `users` | `UPDATE` | `scripts/generate-maintenance-pdf.js` | 474 |
| `public` | `SELECT` | `scripts/generate-master-html-manual.js` | 607 |
| `Dev` | `SELECT` | `scripts/generate-master-html-manual.js` | 933 |
| `Production` | `SELECT` | `scripts/generate-master-html-manual.js` | 939 |
| `Google` | `SELECT` | `scripts/generate-master-html-manual.js` | 960 |
| `the` | `SELECT` | `scripts/generate-master-html-manual.js` | 1038 |
| `users` | `UPDATE` | `scripts/generate-master-html-manual.js` | 1009 |
| `users` | `UPDATE` | `scripts/generate-master-html-manual.js` | 1013 |
| `tangible` | `REFERENCES` | `scripts/generate-master-html-manual.js` | 541 |
| `default` | `SELECT` | `scripts/generate-retention-docs.js` | 131 |
| `the` | `SELECT` | `scripts/generate-retention-docs.js` | 148 |
| `sqlite_master` | `SELECT` | `scripts/migrate-destinations-crud.js` | 38 |
| `tours` | `SELECT` | `scripts/migrate-destinations-crud.js` | 74 |
| `turquoise` | `SELECT` | `scripts/migrate-destinations-crud.js` | 303 |
| `tours_new` | `INSERT` | `scripts/migrate-destinations-crud.js` | 74 |
| `travel_themes` | `INSERT` | `scripts/migrate-destinations-crud.js` | 174 |
| `destinations` | `UPDATE` | `scripts/migrate-destinations-crud.js` | 390 |
| `destinations` | `ALTER` | `scripts/migrate-destinations-crud.js` | 14 |
| `destinations` | `ALTER` | `scripts/migrate-destinations-crud.js` | 19 |
| `destinations` | `ALTER` | `scripts/migrate-destinations-crud.js` | 24 |
| `destinations` | `ALTER` | `scripts/migrate-destinations-crud.js` | 29 |
| `destinations` | `ALTER` | `scripts/migrate-destinations-crud.js` | 34 |
| `tours_new` | `ALTER` | `scripts/migrate-destinations-crud.js` | 76 |
| `users` | `SELECT` | `scripts/reset-admin.js` | 22 |
| `users` | `INSERT` | `scripts/reset-admin.js` | 45 |
| `users` | `UPDATE` | `scripts/reset-admin.js` | 26 |
| `users` | `ALTER` | `scripts/reset-admin.js` | 19 |
| `sqlite_master` | `SELECT` | `scripts/retention-core.mjs` | 45 |
| `inquiries` | `SELECT` | `scripts/retention-core.mjs` | 113 |
| `sqlite_master` | `SELECT` | `scripts/retention-core.mjs` | 137 |
| `strangers_camp_inquiries` | `SELECT` | `scripts/retention-core.mjs` | 183 |
| `inquiries` | `SELECT` | `scripts/retention-core.mjs` | 290 |
| `strangers_camp_inquiries` | `SELECT` | `scripts/retention-core.mjs` | 291 |
| `inquiries` | `SELECT` | `scripts/retention-core.mjs` | 292 |
| `strangers_camp_inquiries` | `SELECT` | `scripts/retention-core.mjs` | 293 |
| `inquiries` | `SELECT` | `scripts/retention-core.mjs` | 294 |
| `strangers_camp_inquiries` | `SELECT` | `scripts/retention-core.mjs` | 295 |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `scripts/convert-manual-to-pdf.js` (javascript)
`scripts/convert-manual-to-pdf.js` is a 86-line `javascript` file belonging to module `scripts`. It uses standard language runtime and fulfills the architectural role(s) of CLI_Script. It defines 0 class(es)/type(s), 2 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { chromium } from 'playwright';`, `import { join, resolve } from 'path';`, `import { readFileSync, existsSync, mkdirSync, copyFileSync } from 'fs';`

##### Function/Method: `scripts.convertHtmlToPdf` (Lines 19–81, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Convert Html To Pdf** by orchestrating `browser.close`, `browser.newContext`, `chromium.launch`, `console.log`.
- **Signature & Contract:** Public asynchronous `javascript` routine `convertHtmlToPdf` (lines 19–81, CC=2) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!existsSync(htmlPath)) {`. Invokes: `browser.close`, `browser.newContext`, `chromium.launch`, `console.log`, `context.newPage`, `copyFileSync`.- **Error Handling:** Handles errors/exceptions via: `throw new Error(`HTML manual not found at: ${htmlPath}`);`.
```javascript
  19 | async function convertHtmlToPdf() {
  20 |   console.log('=================================================================');
  21 |   console.log(' Converting Route26 Holidays Master Manual HTML to PDF');
  22 |   console.log('=================================================================\n');
  23 | 
  24 |   const htmlPath = join(REPORTS_DIR, 'Route26_Holidays_Master_Architecture_and_Operations_Manual.html');
  25 |   if (!existsSync(htmlPath)) {
  26 |     throw new Error(`HTML manual not found at: ${htmlPath}`);
  27 |   }
  28 | 
  29 |   console.log(`1. Reading HTML source from ${htmlPath}...`);
  30 |   const htmlContent = readFileSync(htmlPath, 'utf8');
  31 | 
  32 |   console.log('2. Launching headless Chromium browser...');
  33 |   const browser = await chromium.launch({ headless: true });
  34 |   const context = await browser.newContext({
  35 |     viewport: { width: 1280, height: 900 },
  36 |     deviceScaleFactor: 2
  37 |   });
  38 |   const page = await context.newPage();
  39 | 
  40 |   console.log('3. Loading HTML content and waiting for fonts & resources...');
  41 |   await page.setContent(htmlContent, { waitUntil: 'networkidle' });
  42 |   await page.evaluateHandle('document.fonts.ready');
  43 | 
  44 |   const pdfPath = join(REPORTS_DIR, 'Route26_Holidays_Master_Architecture_and_Operations_Manual.pdf');
  45 |   const artifactPdfPath = join(ARTIFACT_DIR, 'Route26_Holidays_Master_Architecture_and_Operations_Manual.pdf');
  46 | 
  47 |   console.log('4. Rendering publication-grade PDF (A4 format with background styling)...');
  48 |   await page.pdf({
  49 |     path: pdfPath,
  50 |     format: 'A4',
  51 |     printBackground: true,
  52 |     displayHeaderFooter: true,
  53 |     headerTemplate: `
  54 |       <div style="font-size: 8px; font-family: 'Plus Jakarta Sans', -apple-system, sans-serif; color: #64748b; width: 100%; display: flex; justify-content: space-between; padding: 0 14mm; margin-top: 4mm;">
  55 |         <span style="font-weight: 600; color: #f26122;">ROUTE26 HOLIDAYS — MASTER TECHNICAL ARCHITECTURE &amp; OPERATIONS MANUAL</span>
  56 |         <span>CONFIDENTIAL &amp; PROPRIETARY</span>
  57 |       </div>
  58 |     `,
  59 |     footerTemplate: `
  60 |       <div style="font-size: 8px; font-family: 'Plus Jakarta Sans', -apple-system, sans-serif; color: #64748b; width: 100%; display: flex; justify-content: space-between; padding: 0 14mm; margin-bottom: 4mm;">
  61 |         <span>Route26 Holidays India Pvt. Ltd. • Production Architecture Release</span>
  62 |         <span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>
  63 |       </div>
  64 | ... (18 more lines truncated)
```
##### Function/Method: `scripts.err` (Lines 83–86, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Err** by orchestrating `console.error`, `process.exit`.
- **Signature & Contract:** Public `javascript` routine `err` (lines 83–86, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `console.error`, `process.exit`.
```javascript
  83 | convertHtmlToPdf().catch(err => {
  84 |   console.error('PDF conversion failed:', err);
  85 |   process.exit(1);
  86 | });
```

#### File: `scripts/db-sync.sh` (bash)
`scripts/db-sync.sh` is a 361-line `bash` file belonging to module `scripts`. It uses standard language runtime and fulfills the architectural role(s) of general source module. It defines 0 class(es)/type(s), 10 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.

##### Function/Method: `scripts.log_info` (Lines 34–34, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Log Info** by orchestrating `echo -e "${BLUE}[INFO]${NC} $1"`.
- **Signature & Contract:** Public `bash` routine `log_info` (lines 34–34, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `echo -e "${BLUE}[INFO]${NC} $1"`.
```bash
  34 | log_info() { echo -e "${BLUE}[INFO]${NC} $1"; }
```
##### Function/Method: `scripts.log_success` (Lines 35–35, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Log Success** by orchestrating `echo -e "${GREEN}[SUCCESS]${NC} $1"`.
- **Signature & Contract:** Public `bash` routine `log_success` (lines 35–35, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `echo -e "${GREEN}[SUCCESS]${NC} $1"`.
```bash
  35 | log_success() { echo -e "${GREEN}[SUCCESS]${NC} $1"; }
```
##### Function/Method: `scripts.log_warning` (Lines 36–36, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Log Warning** by orchestrating `echo -e "${YELLOW}[WARNING]${NC} $1"`.
- **Signature & Contract:** Public `bash` routine `log_warning` (lines 36–36, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `echo -e "${YELLOW}[WARNING]${NC} $1"`.
```bash
  36 | log_warning() { echo -e "${YELLOW}[WARNING]${NC} $1"; }
```
##### Function/Method: `scripts.log_error` (Lines 37–37, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Log Error** by orchestrating `echo -e "${RED}[ERROR]${NC} $1"`.
- **Signature & Contract:** Public `bash` routine `log_error` (lines 37–37, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `echo -e "${RED}[ERROR]${NC} $1"`.
```bash
  37 | log_error() { echo -e "${RED}[ERROR]${NC} $1"; }
```
##### Function/Method: `scripts.cmd_backup` (Lines 42–74, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** ----------------------------------------------------------------------------- Function: Atomic Online Backup -----------------------------------------------------------------------------
- **Signature & Contract:** Public `bash` routine `cmd_backup` (lines 42–74, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if [ ! -f "$target_db" ]; then`; `if command -v gzip >/dev/null 2>&1; then`. Invokes: `command -v gzip`, `date +%Y%m%d_%H%M%S`, `exit 1`, `find "$BACKUP_DIR" -name "route26_backup_*.db*" -mtime +14 -delete`, `gzip -k "$backup_file"`, `log_error "Database file not found: $target_db"`.- **Side Effects & Post-Conditions:** Persists/mutates state via `find "$backup_dir" -name "route26_backup_*.db*" -mtime +14 -delete`, `log_info "compressed backup saved: ${backup_file}.gz"`, `log_success "backup created: $backup_file"`.
```bash
  42 | cmd_backup() {
  43 |   local target_db="${1:-$LOCAL_DB}"
  44 |   local timestamp
  45 |   timestamp=$(date +%Y%m%d_%H%M%S)
  46 |   local backup_file="${BACKUP_DIR}/route26_backup_${timestamp}.db"
  47 | 
  48 |   if [ ! -f "$target_db" ]; then
  49 |     log_error "Database file not found: $target_db"
  50 |     exit 1
  51 |   fi
  52 | 
  53 |   log_info "Creating atomic online backup of: $target_db"
  54 |   
  55 |   # SQLite VACUUM INTO creates an atomic, transactionally clean copy without locking writers
  56 |   node -e "
  57 |     const Database = require('better-sqlite3');
  58 |     const db = new Database('$target_db');
  59 |     db.pragma('wal_checkpoint(TRUNCATE)');
  60 |     db.prepare(\"VACUUM INTO '$backup_file'\").run();
  61 |     db.close();
  62 |   "
  63 | 
  64 |   log_success "Backup created: $backup_file"
  65 |   
  66 |   # Compress backup to save disk space
  67 |   if command -v gzip >/dev/null 2>&1; then
  68 |     gzip -k "$backup_file"
  69 |     log_info "Compressed backup saved: ${backup_file}.gz"
  70 |   fi
  71 | 
  72 |   # Retain last 14 backups, delete older
  73 |   find "$BACKUP_DIR" -name "route26_backup_*.db*" -mtime +14 -delete 2>/dev/null || true
  74 | }
```
##### Function/Method: `scripts.cmd_integrity_check` (Lines 79–128, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** ----------------------------------------------------------------------------- Function: Integrity & Diagnostic Verification -----------------------------------------------------------------------------
- **Signature & Contract:** Public `bash` routine `cmd_integrity_check` (lines 79–128, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if [ ! -f "$db_file" ]; then`. Invokes: `exit 1`, `log_error "Database file not found: $db_file"`, `log_info "Running SQLite diagnostics on: $db_file"`, `log_success "Diagnostic check completed successfully."`, `node -e "
    const Database = require`.
```bash
  79 | cmd_integrity_check() {
  80 |   local db_file="${1:-$LOCAL_DB}"
  81 | 
  82 |   if [ ! -f "$db_file" ]; then
  83 |     log_error "Database file not found: $db_file"
  84 |     exit 1
  85 |   fi
  86 | 
  87 |   log_info "Running SQLite diagnostics on: $db_file"
  88 | 
  89 |   node -e "
  90 |     const Database = require('better-sqlite3');
  91 |     const db = new Database('$db_file');
  92 |     
  93 |     // 1. Check WAL & Flush
  94 |     try {
  95 |       db.pragma('wal_checkpoint(PASSIVE)');
  96 |     } catch (e) {
  97 |       console.warn('WAL checkpoint note:', e.message);
  98 |     }
  99 | 
 100 |     // 2. Integrity Check
 101 |     const integrity = db.pragma('integrity_check');
 102 |     if (!integrity || integrity[0]?.integrity_check !== 'ok') {
 103 |       console.error('❌ INTEGRITY CHECK FAILED:', integrity);
 104 |       process.exit(1);
 105 |     }
 106 |     console.log('✓ SQLite Integrity Check: OK');
 107 | 
 108 |     // 3. Foreign Key Check
 109 |     const fkErrors = db.pragma('foreign_key_check');
 110 |     if (fkErrors && fkErrors.length > 0) {
 111 |       console.warn('⚠️ Foreign Key Warnings:', fkErrors);
 112 |     } else {
 113 |       console.log('✓ Foreign Key Integrity: OK');
 114 |     }
 115 | 
 116 |     // 4. Print Table Stats
 117 |     const tables = ['users', 'site_content', 'tours', 'destinations', 'inquiries', 'advisors', 'reviews'];
 118 |     console.log('\n--- Row Counts ---');
 119 |     for (const t of tables) {
 120 |       try {
 121 |         const count = db.prepare(\`SELECT COUNT(*) as c FROM \${t}\`).get()?.c;
 122 |         console.log(\`  \${t.padEnd(16)} : \${count}\`);
 123 |       } catch {}
 124 | ... (5 more lines truncated)
```
##### Function/Method: `scripts.cmd_push_content` (Lines 134–206, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** ----------------------------------------------------------------------------- Function: Push Content (Dev -> Production) Preserves production users, inquiries, audit logs while updating catalog/content -----------------------------------------------------------------------------
- **Signature & Contract:** Public `bash` routine `cmd_push_content` (lines 134–206, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if [ -z "$remote" ]; then`. Invokes: `cmd_backup "$LOCAL_DB"`, `cmd_integrity_check "$LOCAL_DB"`, `cmd_integrity_check "$temp_prod_db"`, `cmd_sync_images "$remote" "push" "$remote_dir"`, `exit 1`, `log_error "Usage: $0 push-content <user@gcp-host> [remote-dir]"`.
```bash
 134 | cmd_push_content() {
 135 |   local remote="$1"
 136 |   local remote_dir="${2:-~/Route26_Holidays}"
 137 | 
 138 |   if [ -z "$remote" ]; then
 139 |     log_error "Usage: $0 push-content <user@gcp-host> [remote-dir]"
 140 |     exit 1
 141 |   fi
 142 | 
 143 |   log_info "Initiating safe content push to production: $remote"
 144 | 
 145 |   # Step 1: Pre-push local backup and verification
 146 |   cmd_backup "$LOCAL_DB"
 147 |   cmd_integrity_check "$LOCAL_DB"
 148 | 
 149 |   # Step 2: Snapshot production DB via SSH
 150 |   local temp_prod_db="${DATA_DIR}/prod_remote_snapshot.db"
 151 |   log_info "Requesting atomic remote snapshot from production..."
 152 |   ssh "$remote" "cd $remote_dir && node -e \"
 153 |     const Database = require('better-sqlite3');
 154 |     const db = new Database('data/route26.db');
 155 |     db.pragma('wal_checkpoint(TRUNCATE)');
 156 |     db.prepare(\\\"VACUUM INTO 'data/route26_prod_snapshot.db'\\\").run();
 157 |     db.close();
 158 |   \""
 159 | 
 160 |   log_info "Downloading production snapshot to local workspace..."
 161 |   scp "${remote}:${remote_dir}/data/route26_prod_snapshot.db" "$temp_prod_db"
 162 |   ssh "$remote" "rm -f ${remote_dir}/data/route26_prod_snapshot.db"
 163 | 
 164 |   # Step 3: Merge local content into production snapshot
 165 |   log_info "Merging local catalog (tours, content, destinations) into production snapshot..."
 166 |   node "${SCRIPT_DIR}/sync-prod-data.js" \
 167 |     --source="$LOCAL_DB" \
 168 |     --target="$temp_prod_db" \
 169 |     --mode=content-only
 170 | 
 171 |   cmd_integrity_check "$temp_prod_db"
 172 | 
 173 |   # Step 4: Safely upload merged database to production with atomic swap
 174 |   log_info "Uploading merged database to production staging..."
 175 |   scp "$temp_prod_db" "${remote}:${remote_dir}/data/route26.db.staging"
 176 | 
 177 |   log_info "Performing atomic database swap on production..."
 178 |   ssh "$remote" "cd $remote_dir && bash -c '
 179 | ... (28 more lines truncated)
```
##### Function/Method: `scripts.cmd_pull_live` (Lines 212–255, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** ----------------------------------------------------------------------------- Function: Pull Live Data (Production -> Dev) Pulls inquiries and test reviews without overwriting local content drafts -----------------------------------------------------------------------------
- **Signature & Contract:** Public `bash` routine `cmd_pull_live` (lines 212–255, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if [ -z "$remote" ]; then`. Invokes: `cmd_backup "$LOCAL_DB"`, `cmd_integrity_check "$LOCAL_DB"`, `cmd_sync_images "$remote" "pull" "$remote_dir"`, `exit 1`, `log_error "Usage: $0 pull-live <user@gcp-host> [remote-dir]"`, `log_info "Downloading production inquiries snapshot..."`.- **Side Effects & Post-Conditions:** Persists/mutates state via `log_success "live data sync completed! local db updated with production inquiries."`.
```bash
 212 | cmd_pull_live() {
 213 |   local remote="$1"
 214 |   local remote_dir="${2:-~/Route26_Holidays}"
 215 | 
 216 |   if [ -z "$remote" ]; then
 217 |     log_error "Usage: $0 pull-live <user@gcp-host> [remote-dir]"
 218 |     exit 1
 219 |   fi
 220 | 
 221 |   log_info "Initiating live data pull from production: $remote"
 222 | 
 223 |   # Step 1: Pre-pull local backup
 224 |   cmd_backup "$LOCAL_DB"
 225 | 
 226 |   # Step 2: Request remote snapshot from production
 227 |   local temp_prod_db="${DATA_DIR}/prod_live_inquiries.db"
 228 |   ssh "$remote" "cd $remote_dir && node -e \"
 229 |     const Database = require('better-sqlite3');
 230 |     const db = new Database('data/route26.db');
 231 |     db.pragma('wal_checkpoint(TRUNCATE)');
 232 |     db.prepare(\\\"VACUUM INTO 'data/route26_live_temp.db'\\\").run();
 233 |     db.close();
 234 |   \""
 235 | 
 236 |   log_info "Downloading production inquiries snapshot..."
 237 |   scp "${remote}:${remote_dir}/data/route26_live_temp.db" "$temp_prod_db"
 238 |   ssh "$remote" "rm -f ${remote_dir}/data/route26_live_temp.db"
 239 | 
 240 |   # Step 3: Merge live inquiries into local DB
 241 |   log_info "Merging production live inquiries & users into local DB..."
 242 |   node "${SCRIPT_DIR}/sync-prod-data.js" \
 243 |     --source="$temp_prod_db" \
 244 |     --target="$LOCAL_DB" \
 245 |     --mode=live-data
 246 | 
 247 |   cmd_integrity_check "$LOCAL_DB"
 248 |   rm -f "$temp_prod_db"
 249 | 
 250 |   log_success "Live data sync completed! Local DB updated with production inquiries."
 251 | 
 252 |   # Step 4: Automatically sync user-uploaded images from production to dev
 253 |   log_info "Synchronizing production user-uploaded images to local development..."
 254 |   cmd_sync_images "$remote" "pull" "$remote_dir"
 255 | }
```
##### Function/Method: `scripts.cmd_sync_images` (Lines 260–292, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** ----------------------------------------------------------------------------- Function: Sync Images Between Local and Remote (public/images) -----------------------------------------------------------------------------
- **Signature & Contract:** Public `bash` routine `cmd_sync_images` (lines 260–292, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 4 condition(s): `if [ -z "$remote" ]; then`; `if [ "$direction" = "push" ]; then`; `if command -v rsync >/dev/null 2>&1; then`; `if command -v rsync >/dev/null 2>&1; then`. Invokes: `command -v rsync`, `exit 1`, `log_error "Usage: $0 sync-images <user@gcp-host> [push|pull] [remote-dir]"`, `log_info "Pulling production images -> Local Dev: $local_images"`, `log_info "Pushing local images -> Production: ${remote}:${remote_dir}/public/images/"`, `log_success "Image assets pulled from production successfully!"`.- **Side Effects & Post-Conditions:** Persists/mutates state via `rsync -avz --update "$local_images" "${remote}:${remote_dir}/public/images/"`, `rsync -avz --update "${remote}:${remote_dir}/public/images/" "$local_images"`.
```bash
 260 | cmd_sync_images() {
 261 |   local remote="$1"
 262 |   local direction="${2:-pull}" # 'push' (dev->prod) or 'pull' (prod->dev)
 263 |   local remote_dir="${3:-~/Route26_Holidays}"
 264 |   local local_images="${PROJECT_ROOT}/public/images/"
 265 | 
 266 |   if [ -z "$remote" ]; then
 267 |     log_error "Usage: $0 sync-images <user@gcp-host> [push|pull] [remote-dir]"
 268 |     exit 1
 269 |   fi
 270 | 
 271 |   mkdir -p "$local_images"
 272 | 
 273 |   if [ "$direction" = "push" ]; then
 274 |     log_info "Pushing local images -> Production: ${remote}:${remote_dir}/public/images/"
 275 |     if command -v rsync >/dev/null 2>&1; then
 276 |       rsync -avz --update "$local_images" "${remote}:${remote_dir}/public/images/"
 277 |     else
 278 |       log_warning "rsync not found, using scp..."
 279 |       scp -r "$local_images"* "${remote}:${remote_dir}/public/images/"
 280 |     fi
 281 |     log_success "Image assets pushed to production successfully!"
 282 |   else
 283 |     log_info "Pulling production images -> Local Dev: $local_images"
 284 |     if command -v rsync >/dev/null 2>&1; then
 285 |       rsync -avz --update "${remote}:${remote_dir}/public/images/" "$local_images"
 286 |     else
 287 |       log_warning "rsync not found, using scp..."
 288 |       scp -r "${remote}:${remote_dir}/public/images/"* "$local_images"
 289 |     fi
 290 |     log_success "Image assets pulled from production successfully!"
 291 |   fi
 292 | }
```
##### Function/Method: `scripts.cmd_docker_safe_restart` (Lines 297–323, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** ----------------------------------------------------------------------------- Function: Docker Safe Rolling Restart -----------------------------------------------------------------------------
- **Signature & Contract:** Public `bash` routine `cmd_docker_safe_restart` (lines 297–323, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if [ -f "$LOCAL_DB" ]; then`; `if curl -sf http://localhost:4321/health >/dev/null 2>&1; then`. Invokes: `curl -sf http://localhost:4321/health`, `docker compose down`, `docker compose ps`, `docker compose up -d`, `exit 0`, `log_info "Executing safe container restart with SQLite WAL checkpoint..."`.- **Side Effects & Post-Conditions:** Calls external apis via `curl -sf http://localhost:4321/health`.
```bash
 297 | cmd_docker_safe_restart() {
 298 |   log_info "Executing safe container restart with SQLite WAL checkpoint..."
 299 |   
 300 |   if [ -f "$LOCAL_DB" ]; then
 301 |     node -e "
 302 |       const Database = require('better-sqlite3');
 303 |       const db = new Database('$LOCAL_DB');
 304 |       db.pragma('wal_checkpoint(TRUNCATE)');
 305 |       db.close();
 306 |     "
 307 |   fi
 308 | 
 309 |   docker compose down
 310 |   docker compose up -d
 311 |   log_info "Waiting for container health check..."
 312 |   
 313 |   for i in {1..20}; do
 314 |     if curl -sf http://localhost:4321/health >/dev/null 2>&1; then
 315 |       log_success "Route26 Holidays application is healthy!"
 316 |       exit 0
 317 |     fi
 318 |     sleep 2
 319 |   done
 320 | 
 321 |   log_warning "Application taking longer than expected to respond. Checking container status:"
 322 |   docker compose ps
 323 | }
```

#### File: `scripts/generate-admin-360-pdf.js` (javascript)
`scripts/generate-admin-360-pdf.js` is a 162-line `javascript` file belonging to module `scripts`. It uses standard language runtime and fulfills the architectural role(s) of CLI_Script. It defines 0 class(es)/type(s), 7 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { chromium } from 'playwright';`, `import { readFileSync, writeFileSync, copyFileSync, mkdirSync, existsSync } from 'node:fs';`, `import { resolve } from 'node:path';`

##### Function/Method: `scripts.toDataUri` (Lines 13–18, CC=3)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **To Data Uri** by orchestrating `existsSync`, `readFileSync`, `resolve`.
- **Signature & Contract:** Public `javascript` routine `toDataUri` (lines 13–18, CC=3) taking `relPath`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (!relPath) return '';`; `if (!existsSync(abs)) return '';`. Invokes: `existsSync`, `readFileSync`, `resolve`.
```javascript
  13 | function toDataUri(relPath) {
  14 |   if (!relPath) return '';
  15 |   const abs = resolve(relPath);
  16 |   if (!existsSync(abs)) return '';
  17 |   return `data:image/png;base64,${readFileSync(abs).toString('base64')}`;
  18 | }
```
##### Function/Method: `scripts.esc` (Lines 20–26, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Esc** by orchestrating `String`.
- **Signature & Contract:** Public `javascript` routine `esc` (lines 20–26, CC=2) taking `s`.
- **Control Flow & Calls:** Invokes: `String`.
```javascript
  20 | function esc(s) {
  21 |   return String(s ?? '')
  22 |     .replace(/&/g, '&amp;')
  23 |     .replace(/</g, '&lt;')
  24 |     .replace(/>/g, '&gt;')
  25 |     .replace(/"/g, '&quot;');
  26 | }
```
##### Function/Method: `scripts.filter_cb_29` (Lines 29–29, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Filter Cb 29** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `filter_cb_29` (lines 29–29, CC=1) taking `r`.

```javascript
  29 |   .filter((r) => r.screenshot)
```
##### Function/Method: `scripts.filter_cb_30` (Lines 30–36, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Filter Cb 30** by orchestrating `toDataUri`.
- **Signature & Contract:** Public `javascript` routine `filter_cb_30` (lines 30–36, CC=1) taking `r`.
- **Control Flow & Calls:** Invokes: `toDataUri`.
```javascript
  30 |   .map((r) => ({
  31 |     id: r.id,
  32 |     category: r.category,
  33 |     title: r.title,
  34 |     detail: r.detail,
  35 |     uri: toDataUri(r.screenshot),
  36 |   }))
```
##### Function/Method: `scripts.filter_cb_37` (Lines 37–37, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Filter Cb 37** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `filter_cb_37` (lines 37–37, CC=1) taking `e`.

```javascript
  37 |   .filter((e) => e.uri);
```
##### Function/Method: `scripts.map_cb_113` (Lines 113–119, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Map Cb 113** by orchestrating `esc`.
- **Signature & Contract:** Public `javascript` routine `map_cb_113` (lines 113–119, CC=1) taking `r`.
- **Control Flow & Calls:** Invokes: `esc`.
```javascript
 113 |           (r) => `<tr>
 114 |             <td><strong>${esc(r.id)}</strong></td>
 115 |             <td>${esc(r.category)}</td>
 116 |             <td>${esc(r.title)}</td>
 117 |             <td><span class="badge ${r.status === 'PASS' ? 'badge-pass' : 'badge-fail'}">${esc(r.status)}</span></td>
 118 |             <td>${esc(r.detail)}</td>
 119 |           </tr>`
```
##### Function/Method: `scripts.map_cb_130` (Lines 130–136, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Map Cb 130** by orchestrating `esc`.
- **Signature & Contract:** Public `javascript` routine `map_cb_130` (lines 130–136, CC=1) taking `e`.
- **Control Flow & Calls:** Invokes: `esc`.
```javascript
 130 |         (e) => `<div class="shot-card">
 131 |           <img src="${e.uri}" alt="${esc(e.id)}" />
 132 |           <div class="shot-cap">
 133 |             <strong>${esc(e.id)} — ${esc(e.title)}</strong>
 134 |             <span>${esc(e.detail)}</span>
 135 |           </div>
 136 |         </div>`
```

#### File: `scripts/generate-admin-user-manual-pdf.js` (javascript)
`scripts/generate-admin-user-manual-pdf.js` is a 282-line `javascript` file belonging to module `scripts`. It uses standard language runtime and fulfills the architectural role(s) of CLI_Script. It defines 0 class(es)/type(s), 2 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { chromium } from 'playwright';`, `import { readFileSync, copyFileSync, mkdirSync, existsSync } from 'node:fs';`, `import { resolve } from 'node:path';`

##### Function/Method: `scripts.imgUri` (Lines 11–15, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Img Uri** by orchestrating `existsSync`, `readFileSync`, `resolve`.
- **Signature & Contract:** Public `javascript` routine `imgUri` (lines 11–15, CC=2) taking `rel`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!existsSync(p)) return '';`. Invokes: `existsSync`, `readFileSync`, `resolve`.
```javascript
  11 | function imgUri(rel) {
  12 |   const p = resolve(rel);
  13 |   if (!existsSync(p)) return '';
  14 |   return `data:image/png;base64,${readFileSync(p).toString('base64')}`;
  15 | }
```
##### Function/Method: `scripts.shot` (Lines 17–21, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Shot** by orchestrating `imgUri`.
- **Signature & Contract:** Public `javascript` routine `shot` (lines 17–21, CC=2) taking `rel, caption`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!uri) return '';`. Invokes: `imgUri`.
```javascript
  17 | function shot(rel, caption) {
  18 |   const uri = imgUri(rel);
  19 |   if (!uri) return '';
  20 |   return `<div class="shot"><img src="${uri}" alt="${caption}" /><div class="shot-cap">${caption}</div></div>`;
  21 | }
```

#### File: `scripts/generate-client-release-summary-pdf.js` (javascript)
`scripts/generate-client-release-summary-pdf.js` is a 157-line `javascript` file belonging to module `scripts`. It uses Astro and fulfills the architectural role(s) of CLI_Script. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { chromium } from 'playwright';`, `import { copyFileSync, mkdirSync } from 'node:fs';`, `import { resolve } from 'node:path';`


```javascript
   1 | #!/usr/bin/env node
   2 | import { copyFileSync, mkdirSync } from 'node:fs';
   3 | import { resolve } from 'node:path';
   4 | import { chromium } from 'playwright';
   5 | 
   6 | const ARTIFACT_DIR = '/home/prabhu/.gemini/antigravity/brain/ad35d6d6-052a-4a4a-a0ec-873b7a567be0';
   7 | const REPORTS_DIR = resolve('reports');
   8 | mkdirSync(REPORTS_DIR, { recursive: true });
   9 | mkdirSync(ARTIFACT_DIR, { recursive: true });
  10 | 
  11 | const html = `<!DOCTYPE html>
  12 | <html lang="en">
  13 | <head>
  14 | <meta charset="UTF-8" />
  15 | <title>Route26 Holidays — Client Production Release Summary</title>
  16 | <style>
  17 |   @page { size: A4; margin: 15mm 14mm; }
  18 |   * { box-sizing: border-box; }
  19 |   body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color: #1e293b; margin: 0; font-size: 10.2px; line-height: 1.48; }
  20 |   .cover { background: linear-gradient(135deg, #0f172a 0%, #1e293b 65%, #334155 100%); color: #fff; padding: 24px 26px; border-radius: 10px; margin-bottom: 16px; }
  21 |   .kicker { font-size: 9px; letter-spacing: 1.6px; text-transform: uppercase; color: #f97316; font-weight: 700; margin-bottom: 6px; }
  22 |   .cover h1 { margin: 0 0 8px 0; font-size: 20px; font-weight: 700; letter-spacing: -0.2px; }
  23 |   .cover p { margin: 0; color: #cbd5e1; font-size: 11px; max-width: 680px; }
  24 |   .meta { display: flex; gap: 18px; margin-top: 12px; font-size: 9.2px; color: #94a3b8; }
  25 |   .kpi-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin-bottom: 16px; }
  26 |   .kpi { border: 1px solid #e2e8f0; border-radius: 8px; padding: 10px 12px; background: #f8fafc; }
  27 |   .kpi-val { font-size: 18px; font-weight: 800; color: #0f172a; }
  28 |   .kpi-val.pass { color: #15803d; }
  29 |   .kpi-lbl { font-size: 8.5px; color: #64748b; text-transform: uppercase; letter-spacing: 0.6px; margin-top: 2px; }
  30 |   h2 { font-size: 13px; color: #0f172a; border-bottom: 2px solid #f97316; padding-bottom: 4px; margin: 15px 0 8px 0; }
  31 |   table { width: 100%; border-collapse: collapse; margin-bottom: 12px; font-size: 9.5px; }
  32 |   th { background: #0f172a; color: #fff; text-align: left; padding: 6.5px 8px; font-weight: 600; }
  33 |   td { border-bottom: 1px solid #e2e8f0; padding: 6.5px 8px; vertical-align: top; }
  34 |   tr:nth-child(even) td { background: #f8fafc; }
  35 |   ul { margin: 4px 0 10px 18px; padding: 0; }
  36 |   li { margin-bottom: 4px; }
  37 |   .box { background: #f0fdf4; border: 1px solid #bbf7d0; border-left: 4px solid #16a34a; border-radius: 6px; padding: 10px 12px; margin-top: 10px; font-size: 9.8px; color: #14532d; }
  38 |   .tag { display: inline-block; padding: 1.5px 6px; border-radius: 999px; font-size: 8px; font-weight: 700; background: #fff7ed; color: #c2410c; border: 1px solid #fed7aa; }
  39 |   .page-break { page-break-before: always; }
  40 | </style>
  41 | </head>
  42 | <body>
  43 |   <div class="cover">
  44 |     <div class="kicker">Route26 Holidays • Production Release Notes</div>
  45 |     <h1>Production Deployment Upgrade Summary</h1>
```
#### File: `scripts/generate-client-testing-pdf.js` (javascript)
`scripts/generate-client-testing-pdf.js` is a 640-line `javascript` file belonging to module `scripts`. It uses Astro and fulfills the architectural role(s) of CLI_Script. It defines 0 class(es)/type(s), 3 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { chromium } from 'playwright';`, `import { join, resolve } from 'path';`, `import { readFileSync, existsSync, mkdirSync, copyFileSync, writeFileSync } from 'fs';`

##### Function/Method: `scripts.getBase64Image` (Lines 21–26, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Get Base64 Image** by orchestrating `buf.toString`, `existsSync`, `join`, `readFileSync`.
- **Signature & Contract:** Public `javascript` routine `getBase64Image` (lines 21–26, CC=2) taking `filename`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!existsSync(filePath)) return null;`. Invokes: `buf.toString`, `existsSync`, `join`, `readFileSync`.
```javascript
  21 | function getBase64Image(filename) {
  22 |   const filePath = join(EVIDENCE_DIR, filename);
  23 |   if (!existsSync(filePath)) return null;
  24 |   const buf = readFileSync(filePath);
  25 |   return `data:image/png;base64,${buf.toString('base64')}`;
  26 | }
```
##### Function/Method: `scripts.generatePdf` (Lines 28–635, CC=24)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Generate Pdf** by orchestrating `browser.close`, `browser.newPage`, `chromium.launch`, `console.log`.
- **Signature & Contract:** Public asynchronous `javascript` routine `generatePdf` (lines 28–635, CC=24) taking `none`.
- **Control Flow & Calls:** Invokes: `browser.close`, `browser.newPage`, `chromium.launch`, `console.log`, `copyFileSync`, `getBase64Image`.
```javascript
  28 | async function generatePdf() {
  29 |   console.log('=================================================================');
  30 |   console.log(' Generating Route26 Holidays Client Testing Dossier PDF');
  31 |   console.log('=================================================================\n');
  32 | 
  33 |   console.log('1. Loading evidence screenshots and encoding to high-res data URIs...');
  34 |   const imgHomeDesktop = getBase64Image('01_homepage_desktop.png');
  35 |   const imgMobileDrawer = getBase64Image('02_homepage_mobile_drawer.png');
  36 |   const imgDestFilter = getBase64Image('03_destination_filter_grid.png');
  37 |   const imgTourDetail = getBase64Image('04_tour_detail_itinerary.png');
  38 |   const imgTourInquiry = getBase64Image('05_tour_inquiry_submitted.png');
  39 |   const imgWizard = getBase64Image('06_journey_wizard.png');
  40 |   const imgCamp = getBase64Image('07_strangers_camp_retreats.png');
  41 |   const imgContact = getBase64Image('08_contact_page_inquiry.png');
  42 |   const imgResponsible = getBase64Image('09_responsible_travel.png');
  43 |   const imgAdminLogin = getBase64Image('10_admin_login_screen.png');
  44 |   const imgLockout = getBase64Image('11_admin_brute_force_lockout.png');
  45 |   const img2faSetup = getBase64Image('12_admin_2fa_setup.png');
  46 |   const imgDashboard = getBase64Image('13_admin_dashboard_inquiries.png');
  47 |   const imgContent = getBase64Image('14_admin_content_editor.png');
  48 |   const imgTours = getBase64Image('15_admin_tours_manager.png');
  49 |   const imgReviews = getBase64Image('16_admin_reviews_moderation.png');
  50 |   const imgCurrencies = getBase64Image('17_admin_currencies.png');
  51 |   const imgTotpEntry = getBase64Image('18_admin_2fa_totp_entry.png');
  52 |   const imgContentMut = getBase64Image('19_admin_content_cms_mutation.png');
  53 |   const imgReviewToggled = getBase64Image('20_admin_review_moderation_toggled.png');
  54 |   const imgUsersMut = getBase64Image('21_admin_users_provisioned.png');
  55 |   const imgTourMut = getBase64Image('22_admin_tours_toggle_mutation.png');
  56 |   const imgSubBangkok = getBase64Image('23_destination_subroute_bangkok.png');
  57 |   const imgSubRajasthan = getBase64Image('24_tour_subroute_rajasthan.png');
  58 |   const imgSubCamp = getBase64Image('25_strangers_camp_detail_slug.png');
  59 |   const imgAboutUs = getBase64Image('26_about_us_page.png');
  60 |   const imgTerms = getBase64Image('27_terms_conditions_page.png');
  61 |   const imgPublicReviews = getBase64Image('28_traveler_reviews_page.png');
  62 |   const img404 = getBase64Image('29_custom_404_error_page.png');
  63 |   const imgSlowNet = getBase64Image('30_slow_network_inquiry_submitted.png');
  64 |   const imgIPhoneTouch = getBase64Image('31_iphone14_pro_touch_drawer.png');
  65 |   const imgPixelTouch = getBase64Image('32_pixel7_android_touch_accordion.png');
  66 |   const imgLandscape = getBase64Image('33_iphone_landscape_wizard.png');
  67 |   const imgEdgeGeo = getBase64Image('34_edge_geoip_currency_usd.png');
  68 |   const imgEmailProof = getBase64Image('35_transactional_email_preview.png');
  69 | 
  70 |   console.log('2. Constructing publication-grade print HTML document...');
  71 | 
  72 |   const htmlContent = `<!DOCTYPE html>
  73 | ... (563 more lines truncated)
```
##### Function/Method: `scripts.err` (Lines 637–640, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Err** by orchestrating `console.error`, `process.exit`.
- **Signature & Contract:** Public `javascript` routine `err` (lines 637–640, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `console.error`, `process.exit`.
```javascript
 637 | generatePdf().catch(err => {
 638 |   console.error('PDF Generation failed:', err);
 639 |   process.exit(1);
 640 | });
```

#### File: `scripts/generate-login-2fa-report-pdf.js` (javascript)
`scripts/generate-login-2fa-report-pdf.js` is a 176-line `javascript` file belonging to module `scripts`. It uses standard language runtime and fulfills the architectural role(s) of CLI_Script. It defines 0 class(es)/type(s), 7 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { chromium } from 'playwright';`, `import { readFileSync, copyFileSync, mkdirSync, existsSync } from 'node:fs';`, `import { resolve } from 'node:path';`

##### Function/Method: `scripts.toDataUri` (Lines 13–17, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **To Data Uri** by orchestrating `existsSync`, `readFileSync`, `resolve`.
- **Signature & Contract:** Public `javascript` routine `toDataUri` (lines 13–17, CC=2) taking `rel`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!existsSync(abs)) return '';`. Invokes: `existsSync`, `readFileSync`, `resolve`.
```javascript
  13 | function toDataUri(rel) {
  14 |   const abs = resolve(rel);
  15 |   if (!existsSync(abs)) return '';
  16 |   return `data:image/png;base64,${readFileSync(abs).toString('base64')}`;
  17 | }
```
##### Function/Method: `scripts.esc` (Lines 19–25, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Esc** by orchestrating `String`.
- **Signature & Contract:** Public `javascript` routine `esc` (lines 19–25, CC=2) taking `s`.
- **Control Flow & Calls:** Invokes: `String`.
```javascript
  19 | function esc(s) {
  20 |   return String(s ?? '')
  21 |     .replace(/&/g, '&amp;')
  22 |     .replace(/</g, '&lt;')
  23 |     .replace(/>/g, '&gt;')
  24 |     .replace(/"/g, '&quot;');
  25 | }
```
##### Function/Method: `scripts.filter_cb_44` (Lines 44–44, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Filter Cb 44** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `filter_cb_44` (lines 44–44, CC=1) taking `r`.

```javascript
  44 |     .filter((r) => r.screenshot)
```
##### Function/Method: `scripts.filter_cb_45` (Lines 45–50, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Filter Cb 45** by orchestrating `toDataUri`.
- **Signature & Contract:** Public `javascript` routine `filter_cb_45` (lines 45–50, CC=1) taking `r`.
- **Control Flow & Calls:** Invokes: `toDataUri`.
```javascript
  45 |     .map((r) => ({
  46 |       id: r.id,
  47 |       title: r.title,
  48 |       detail: `${r.detail} Next: ${r.nextStep}`,
  49 |       uri: toDataUri(r.screenshot),
  50 |     })),
```
##### Function/Method: `scripts.filter_cb_52` (Lines 52–52, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Filter Cb 52** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `filter_cb_52` (lines 52–52, CC=1) taking `s`.

```javascript
  52 | ].filter((s) => s.uri);
```
##### Function/Method: `scripts.map_cb_127` (Lines 127–133, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Map Cb 127** by orchestrating `esc`.
- **Signature & Contract:** Public `javascript` routine `map_cb_127` (lines 127–133, CC=1) taking `r`.
- **Control Flow & Calls:** Invokes: `esc`.
```javascript
 127 |           (r) => `<tr>
 128 |             <td><strong>${esc(r.id)}</strong></td>
 129 |             <td><strong>${esc(r.category)}</strong><br/>${esc(r.title)}</td>
 130 |             <td><span class="${r.status === 'PASS' ? 'badge-pass' : 'badge-fail'}">${esc(r.status)}</span></td>
 131 |             <td>${esc(r.detail)}</td>
 132 |             <td>${esc(r.nextStep)}</td>
 133 |           </tr>`
```
##### Function/Method: `scripts.map_cb_144` (Lines 144–150, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Map Cb 144** by orchestrating `esc`.
- **Signature & Contract:** Public `javascript` routine `map_cb_144` (lines 144–150, CC=1) taking `s`.
- **Control Flow & Calls:** Invokes: `esc`.
```javascript
 144 |         (s) => `<div class="shot-card">
 145 |           <img src="${s.uri}" alt="${esc(s.id)}" />
 146 |           <div class="shot-cap">
 147 |             <strong>${esc(s.id)} — ${esc(s.title)}</strong>
 148 |             <span>${esc(s.detail)}</span>
 149 |           </div>
 150 |         </div>`
```

#### File: `scripts/generate-maintenance-pdf.js` (javascript)
`scripts/generate-maintenance-pdf.js` is a 547-line `javascript` file belonging to module `scripts`. It uses Astro, SQLite (better-sqlite3) and fulfills the architectural role(s) of CLI_Script, ORM_Entity. It defines 0 class(es)/type(s), 2 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { chromium } from 'playwright';`, `import { join, resolve } from 'path';`, `import { mkdirSync, copyFileSync, writeFileSync } from 'fs';`

##### Function/Method: `scripts.generatePdf` (Lines 500–542, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Generate Pdf** by orchestrating `browser.close`, `browser.newPage`, `chromium.launch`, `console.log`.
- **Signature & Contract:** Public asynchronous `javascript` routine `generatePdf` (lines 500–542, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `browser.close`, `browser.newPage`, `chromium.launch`, `console.log`, `copyFileSync`, `join`.
```javascript
 500 | async function generatePdf() {
 501 |   const htmlPath = join(REPORTS_DIR, 'Route26_Holidays_Maintenance_and_Support_Runbook.html');
 502 |   const pdfPath = join(REPORTS_DIR, 'Route26_Holidays_Maintenance_and_Support_Runbook.pdf');
 503 |   const artifactPdfPath = join(ARTIFACT_DIR, 'Route26_Holidays_Maintenance_and_Support_Runbook.pdf');
 504 | 
 505 |   writeFileSync(htmlPath, htmlContent);
 506 | 
 507 |   const browser = await chromium.launch({ headless: true });
 508 |   const page = await browser.newPage();
 509 |   await page.setContent(htmlContent, { waitUntil: 'networkidle' });
 510 | 
 511 |   await page.pdf({
 512 |     path: pdfPath,
 513 |     format: 'A4',
 514 |     printBackground: true,
 515 |     displayHeaderFooter: true,
 516 |     headerTemplate: `
 517 |       <div style="font-size: 7.5px; font-family: -apple-system, sans-serif; color: #64748b; width: 100%; display: flex; justify-content: space-between; padding: 0 14mm; margin-top: 4mm;">
 518 |         <span style="font-weight: 700; color: #f26122;">ROUTE26 HOLIDAYS — SUPPORT &amp; MAINTENANCE RUNBOOK</span>
 519 |         <span>INTERNAL OPERATIONS SOP</span>
 520 |       </div>
 521 |     `,
 522 |     footerTemplate: `
 523 |       <div style="font-size: 7.5px; font-family: -apple-system, sans-serif; color: #64748b; width: 100%; display: flex; justify-content: space-between; padding: 0 14mm; margin-bottom: 4mm;">
 524 |         <span>GCP Host: 34.134.134.29 | Path: /opt/route26</span>
 525 |         <span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>
 526 |       </div>
 527 |     `,
 528 |     margin: {
 529 |       top: '16mm',
 530 |       bottom: '18mm',
 531 |       left: '14mm',
 532 |       right: '14mm'
 533 |     }
 534 |   });
 535 | 
 536 |   await browser.close();
 537 |   copyFileSync(pdfPath, artifactPdfPath);
 538 | 
 539 |   console.log('✓ Maintenance & Support Runbook PDF generated successfully!');
 540 |   console.log('  - Local   :', pdfPath);
 541 |   console.log('  - Artifact:', artifactPdfPath);
 542 | }
```
##### Function/Method: `scripts.err` (Lines 544–547, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Err** by orchestrating `console.error`, `process.exit`.
- **Signature & Contract:** Public `javascript` routine `err` (lines 544–547, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `console.error`, `process.exit`.
```javascript
 544 | generatePdf().catch(err => {
 545 |   console.error('Failed to generate Maintenance Runbook PDF:', err);
 546 |   process.exit(1);
 547 | });
```

#### File: `scripts/generate-master-html-manual.js` (javascript)
`scripts/generate-master-html-manual.js` is a 1079-line `javascript` file belonging to module `scripts`. It uses Astro, Auth/Security (JWT/OTP/SMTP), React/Next.js, SQLite (better-sqlite3) and fulfills the architectural role(s) of CLI_Script, ORM_Entity. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { join, resolve } from 'path';`, `import { writeFileSync, copyFileSync, mkdirSync } from 'fs';`
- Database table `users` mapped to table/object `users` (SQLite/SQL).
- Database table `inquiries` mapped to table/object `inquiries` (SQLite/SQL).
- Database table `site_content` mapped to table/object `site_content` (SQLite/SQL).


```javascript
   1 | #!/usr/bin/env node
   2 | /**
   3 |  * scripts/generate-master-html-manual.js
   4 |  * 
   5 |  * Generates the Comprehensive Master Architecture, Implementation & Operations Manual
   6 |  * for Route26 Holidays in a single, self-contained, publication-grade HTML document.
   7 |  */
   8 | 
   9 | import { writeFileSync, copyFileSync, mkdirSync } from 'fs';
  10 | import { join, resolve } from 'path';
  11 | 
  12 | const REPORTS_DIR = resolve('reports');
  13 | const ARTIFACT_DIR = '/home/prabhu/.gemini/antigravity/brain/ad35d6d6-052a-4a4a-a0ec-873b7a567be0';
  14 | 
  15 | mkdirSync(REPORTS_DIR, { recursive: true });
  16 | mkdirSync(ARTIFACT_DIR, { recursive: true });
  17 | 
  18 | const html = `<!DOCTYPE html>
  19 | <html lang="en">
  20 | <head>
  21 |   <meta charset="utf-8">
  22 |   <meta name="viewport" content="width=device-width, initial-scale=1.0">
  23 |   <title>Route26 Holidays — Master Technical Architecture, Implementation & Operations Manual</title>
  24 |   <link rel="preconnect" href="https://fonts.googleapis.com">
  25 |   <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  26 |   <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  27 |   <style>
  28 |     :root {
  29 |       --primary: #f26122;
  30 |       --primary-hover: #d84f13;
  31 |       --primary-glow: rgba(242, 97, 34, 0.2);
  32 |       --bg-dark: #070c18;
  33 |       --bg-surface: #0f172a;
  34 |       --bg-card: #1e293b;
  35 |       --bg-card-hover: #243247;
  36 |       --border: rgba(255, 255, 255, 0.08);
  37 |       --border-accent: rgba(242, 97, 34, 0.35);
  38 |       --text-main: #f8fafc;
  39 |       --text-muted: #94a3b8;
  40 |       --text-dim: #64748b;
  41 |       --success: #22c55e;
  42 |       --warning: #eab308;
  43 |       --danger: #ef4444;
  44 |       --info: #38bdf8;
  45 |       --sidebar-width: 290px;
```
#### File: `scripts/generate-release-report-pdf.js` (javascript)
`scripts/generate-release-report-pdf.js` is a 265-line `javascript` file belonging to module `scripts`. It uses Astro and fulfills the architectural role(s) of CLI_Script. It defines 0 class(es)/type(s), 5 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { chromium } from 'playwright';`, `import { join, resolve } from 'path';`, `import { readFileSync, existsSync, mkdirSync, copyFileSync } from 'fs';`

##### Function/Method: `scripts.b64` (Lines 22–26, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **B64** by orchestrating `existsSync`, `join`, `readFileSync`.
- **Signature & Contract:** Public `javascript` routine `b64` (lines 22–26, CC=2) taking `file`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!existsSync(p)) return '';`. Invokes: `existsSync`, `join`, `readFileSync`.
```javascript
  22 | function b64(file) {
  23 |   const p = join(EVIDENCE_DIR, file);
  24 |   if (!existsSync(p)) return '';
  25 |   return `data:image/png;base64,${readFileSync(p).toString('base64')}`;
  26 | }
```
##### Function/Method: `scripts.main` (Lines 28–260, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Main** by orchestrating `JSON.parse`, `b64`, `browser.close`, `browser.newPage`.
- **Signature & Contract:** Public asynchronous `javascript` routine `main` (lines 28–260, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `JSON.parse`, `b64`, `browser.close`, `browser.newPage`, `chromium.launch`, `console.log`.
```javascript
  28 | async function main() {
  29 |   const resultsJson = JSON.parse(
  30 |     readFileSync(join(ARTIFACT_DIR, 'release_regression_results.json'), 'utf8')
  31 |   );
  32 | 
  33 |   const shots = [
  34 |     { file: 'rel_01_privacy_policy.png', caption: 'TC-REL-02: Centered Privacy Policy Page (10 Editable CMS Sections, Zero Badges)' },
  35 |     { file: 'rel_02_terms_conditions.png', caption: 'TC-REL-04: Terms & Conditions Page (7 Sections Intact, Zero Badges)' },
  36 |     { file: 'rel_03_contact_block.png', caption: 'TC-REL-05: Contact Us — Direct Concierge Channels Card Block' },
  37 |     { file: 'rel_04_email_logo_proof.png', caption: 'TC-REL-06: Transactional Guest Confirmation Email with Embedded Route26 Logo' },
  38 |     { file: 'rel_05_admin_dashboard.png', caption: 'TC-REL-12: Redesigned Admin Console Left Sidebar & Role-Aware Branding' },
  39 |     { file: 'rel_06_admin_content_toggle_disabled.png', caption: 'TC-REL-13: Admin Content Studio — Distinct Rose Disabled Toggle Pill on Floating Bar' },
  40 |     { file: 'rel_07_admin_content_saved.png', caption: 'TC-REL-14: Admin Content Studio — Inline Save Flow ("✓ Saved 1 element")' },
  41 |   ];
  42 | 
  43 |   const html = `<!DOCTYPE html>
  44 | <html lang="en">
  45 | <head>
  46 |   <meta charset="utf-8" />
  47 |   <title>Route26 Holidays — Release Regression & Security Verification Report</title>
  48 |   <style>
  49 |     @page { size: A4; margin: 16mm 14mm 18mm 14mm; }
  50 |     * { box-sizing: border-box; margin: 0; padding: 0; }
  51 |     body {
  52 |       font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  53 |       color: #1e293b;
  54 |       background: #ffffff;
  55 |       font-size: 9.8pt;
  56 |       line-height: 1.5;
  57 |     }
  58 |     .cover {
  59 |       background: #0b1120;
  60 |       color: #ffffff;
  61 |       border-radius: 10px;
  62 |       padding: 24px 26px;
  63 |       border-bottom: 4px solid #f26122;
  64 |       margin-bottom: 18px;
  65 |       break-inside: avoid;
  66 |     }
  67 |     .kicker {
  68 |       display: inline-block;
  69 |       font-size: 7.5pt;
  70 |       font-weight: 700;
  71 |       letter-spacing: 1.6px;
  72 |       text-transform: uppercase;
  73 | ... (188 more lines truncated)
```
##### Function/Method: `scripts.map_cb_202` (Lines 202–210, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Map Cb 202** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `map_cb_202` (lines 202–210, CC=1) taking `r`.

```javascript
 202 |     ${resultsJson.results.map((r) => `
 203 |       <tr>
 204 |         <td><code>${r.id}</code></td>
 205 |         <td>${r.category}</td>
 206 |         <td><strong>${r.title}</strong></td>
 207 |         <td><span class="badge-pass">${r.status}</span></td>
 208 |         <td>${r.detail}</td>
 209 |       </tr>
 210 |     `).join('')}
```
##### Function/Method: `scripts.map_cb_225` (Lines 225–230, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Map Cb 225** by orchestrating `b64`.
- **Signature & Contract:** Public `javascript` routine `map_cb_225` (lines 225–230, CC=1) taking `s`.
- **Control Flow & Calls:** Invokes: `b64`.
```javascript
 225 |   ${shots.map((s) => `
 226 |     <div class="shot-card">
 227 |       <img src="${b64(s.file)}" alt="${s.caption}" />
 228 |       <div class="shot-caption">${s.caption}</div>
 229 |     </div>
 230 |   `).join('')}
```
##### Function/Method: `scripts.main_cb_262` (Lines 262–265, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Main Cb 262** by orchestrating `console.error`, `process.exit`.
- **Signature & Contract:** Public `javascript` routine `main_cb_262` (lines 262–265, CC=1) taking `err`.
- **Control Flow & Calls:** Invokes: `console.error`, `process.exit`.
```javascript
 262 | main().catch((err) => {
 263 |   console.error('❌ PDF generation failed:', err);
 264 |   process.exit(1);
 265 | });
```

#### File: `scripts/generate-retention-docs.js` (javascript)
`scripts/generate-retention-docs.js` is a 181-line `javascript` file belonging to module `scripts`. It uses standard language runtime and fulfills the architectural role(s) of CLI_Script. It defines 0 class(es)/type(s), 5 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { chromium } from 'playwright';`, `import { readFileSync, copyFileSync, mkdirSync, existsSync } from 'node:fs';`, `import { resolve } from 'node:path';`

##### Function/Method: `scripts.toDataUri` (Lines 13–18, CC=3)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **To Data Uri** by orchestrating `existsSync`, `readFileSync`, `resolve`.
- **Signature & Contract:** Public `javascript` routine `toDataUri` (lines 13–18, CC=3) taking `relPath`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (!relPath) return '';`; `if (!existsSync(abs)) return '';`. Invokes: `existsSync`, `readFileSync`, `resolve`.
```javascript
  13 | function toDataUri(relPath) {
  14 |   if (!relPath) return '';
  15 |   const abs = resolve(relPath);
  16 |   if (!existsSync(abs)) return '';
  17 |   return `data:image/png;base64,${readFileSync(abs).toString('base64')}`;
  18 | }
```
##### Function/Method: `scripts.esc` (Lines 20–26, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Esc** by orchestrating `String`.
- **Signature & Contract:** Public `javascript` routine `esc` (lines 20–26, CC=2) taking `s`.
- **Control Flow & Calls:** Invokes: `String`.
```javascript
  20 | function esc(s) {
  21 |   return String(s ?? '')
  22 |     .replace(/&/g, '&amp;')
  23 |     .replace(/</g, '&lt;')
  24 |     .replace(/>/g, '&gt;')
  25 |     .replace(/"/g, '&quot;');
  26 | }
```
##### Function/Method: `scripts.map_cb_91` (Lines 91–91, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Map Cb 91** by orchestrating `esc`.
- **Signature & Contract:** Public `javascript` routine `map_cb_91` (lines 91–91, CC=1) taking `r`.
- **Control Flow & Calls:** Invokes: `esc`.
```javascript
  91 |       ${summary.results.map((r) => `<tr><td><strong>${esc(r.id)}</strong></td><td>${esc(r.category)}</td><td>${esc(r.title)}</td><td><span class="badge ${r.status === 'PASS' ? 'badge-pass' : 'badge-fail'}">${esc(r.status)}</span></td><td>${esc(r.detail)}</td></tr>`).join('\n')}
```
##### Function/Method: `scripts.filter_cb_97` (Lines 97–97, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Filter Cb 97** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `filter_cb_97` (lines 97–97, CC=1) taking `r`.

```javascript
  97 |     ${summary.results.filter((r) => r.screenshot).map((r) => {
```
##### Function/Method: `scripts.filter_cb_97` (Lines 97–100, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Filter Cb 97** by orchestrating `esc`, `toDataUri`.
- **Signature & Contract:** Public `javascript` routine `filter_cb_97` (lines 97–100, CC=1) taking `r`.
- **Control Flow & Calls:** Invokes: `esc`, `toDataUri`.
```javascript
  97 |     ${summary.results.filter((r) => r.screenshot).map((r) => {
  98 |       const uri = toDataUri(r.screenshot);
  99 |       return uri ? `<div class="shot-card"><img src="${uri}" /><div class="shot-cap"><strong>${esc(r.id)} — ${esc(r.title)}</strong><br/><span>${esc(r.detail)}</span></div></div>` : '';
 100 |     }).join('\n')}
```

#### File: `scripts/migrate-destinations-crud.js` (javascript)
`scripts/migrate-destinations-crud.js` is a 406-line `javascript` file belonging to module `scripts`. It uses SQLite (better-sqlite3) and fulfills the architectural role(s) of CLI_Script, ORM_Entity. It defines 0 class(es)/type(s), 1 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import Database from 'better-sqlite3';`, `import { join } from 'path';`
- Database table `tours_new` mapped to table/object `tours_new` (SQLite/SQL).
- Database table `travel_themes` mapped to table/object `travel_themes` (SQLite/SQL).

##### Function/Method: `scripts.c` (Lines 10–10, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** 1. Upgrade destinations table columns if missing
- **Signature & Contract:** Public `javascript` routine `c` (lines 10–10, CC=1) taking `none`.

```javascript
  10 | const destCols = db.prepare("PRAGMA table_info(destinations)").all().map(c => c.name);
```

#### File: `scripts/migrate.js` (javascript)
`scripts/migrate.js` is a 20-line `javascript` file belonging to module `scripts`. It uses SQLite (better-sqlite3) and fulfills the architectural role(s) of CLI_Script, ORM_Entity. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import Database from 'better-sqlite3';`, `import { join, dirname } from 'path';`, `import { readFileSync, mkdirSync } from 'fs';`


```javascript
   1 | import Database from 'better-sqlite3';
   2 | import { readFileSync, mkdirSync } from 'fs';
   3 | import { join, dirname } from 'path';
   4 | 
   5 | const dbPath = process.env.DATABASE_PATH || join(process.cwd(), 'data', 'route26.db');
   6 | mkdirSync(dirname(dbPath), { recursive: true });
   7 | 
   8 | console.log(`Running database migration on: ${dbPath}`);
   9 | const db = new Database(dbPath);
  10 | 
  11 | db.pragma('journal_mode = WAL');
  12 | db.pragma('synchronous = NORMAL');
  13 | db.pragma('foreign_keys = ON');
  14 | 
  15 | const schemaPath = join(process.cwd(), 'schema', 'schema.sql');
  16 | const schema = readFileSync(schemaPath, 'utf-8');
  17 | 
  18 | db.exec(schema);
  19 | console.log('✓ Migration completed successfully.');
  20 | db.close();
```
#### File: `scripts/reset-admin.js` (javascript)
`scripts/reset-admin.js` is a 67-line `javascript` file belonging to module `scripts`. It uses Auth/Security (JWT/OTP/SMTP), SQLite (better-sqlite3) and fulfills the architectural role(s) of CLI_Script, ORM_Entity. It defines 0 class(es)/type(s), 1 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import Database from 'better-sqlite3';`, `import bcrypt from 'bcrypt';`, `import { join } from 'path';`

##### Function/Method: `scripts.c` (Lines 17–17, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **C** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `c` (lines 17–17, CC=1) taking `none`.

```javascript
  17 | const userCols = db.prepare('PRAGMA table_info(users)').all().map(c => c.name);
```

#### File: `scripts/retention-core.mjs` (javascript)
`scripts/retention-core.mjs` is a 356-line `javascript` file belonging to module `scripts`. It uses SQLite (better-sqlite3) and fulfills the architectural role(s) of CLI_Script, ORM_Entity. It defines 0 class(es)/type(s), 11 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- Database table `inquiries_v2` mapped to table/object `inquiries_v2` (SQLite/SQL).
- Database table `strangers_camp_inquiries_v2` mapped to table/object `strangers_camp_inquiries_v2` (SQLite/SQL).

##### Function/Method: `scripts.addMissingColumns` (Lines 30–37, CC=3)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Add Missing Columns** by orchestrating `db.exec`, `db.prepare`, `existing.has`.
- **Signature & Contract:** Public `javascript` routine `addMissingColumns` (lines 30–37, CC=3) taking `db, table, colsToAdd`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!existing.has(col)) {`. Invokes: `db.exec`, `db.prepare`, `existing.has`.
```javascript
  30 | function addMissingColumns(db, table, colsToAdd) {
  31 |   const existing = new Set(db.prepare(`PRAGMA table_info(${table})`).all().map((c) => c.name));
  32 |   for (const [col, def] of colsToAdd) {
  33 |     if (!existing.has(col)) {
  34 |       db.exec(`ALTER TABLE ${table} ADD COLUMN ${col} ${def}`);
  35 |     }
  36 |   }
  37 | }
```
##### Function/Method: `scripts.prepare_cb_31` (Lines 31–31, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Prepare Cb 31** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `prepare_cb_31` (lines 31–31, CC=1) taking `c`.

```javascript
  31 |   const existing = new Set(db.prepare(`PRAGMA table_info(${table})`).all().map((c) => c.name));
```
##### Function/Method: `scripts.ensureInquiryRetentionSchema` (Lines 43–207, CC=11)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Idempotently upgrades inquiries & strangers_camp_inquiries to support archived / deleted statuses, retention timestamps, and SQLite partial indexes.
- **Signature & Contract:** Public `javascript` routine `ensureInquiryRetentionSchema` (lines 43–207, CC=11) taking `db`.
- **Control Flow & Calls:** Branches on 4 condition(s): `if (inqMaster?.sql) {`; `if (needsRebuild) {`; `if (campMaster?.sql) {`; `if (needsCampRebuild) {`. Invokes: `addMissingColumns`, `campMaster.sql.includes`, `db
    .prepare`, `db.exec`, `db.pragma`, `db.prepare`.
```javascript
  43 | export function ensureInquiryRetentionSchema(db) {
  44 |   const inqMaster = db
  45 |     .prepare("SELECT sql FROM sqlite_master WHERE type='table' AND name='inquiries'")
  46 |     .get();
  47 | 
  48 |   if (inqMaster?.sql) {
  49 |     const needsRebuild = !inqMaster.sql.includes("'archived'") || !inqMaster.sql.includes("'deleted'");
  50 |     if (needsRebuild) {
  51 |       const existingCols = db.prepare('PRAGMA table_info(inquiries)').all().map((c) => c.name);
  52 |       const hasConsent = existingCols.includes('consent_accepted_at');
  53 | 
  54 |       db.pragma('foreign_keys = OFF');
  55 |       const rebuild = db.transaction(() => {
  56 |         db.exec(`
  57 |           CREATE TABLE inquiries_v2 (
  58 |             id INTEGER PRIMARY KEY AUTOINCREMENT,
  59 |             reference_id TEXT UNIQUE NOT NULL,
  60 |             status TEXT NOT NULL DEFAULT 'new' CHECK (status IN ('new', 'in_review', 'quoted', 'booked', 'cancelled', 'completed', 'archived', 'deleted')),
  61 |             first_name TEXT NOT NULL,
  62 |             last_name TEXT NOT NULL,
  63 |             email TEXT NOT NULL,
  64 |             phone TEXT,
  65 |             country TEXT,
  66 |             destinations TEXT DEFAULT '[]',
  67 |             tour_id INTEGER REFERENCES tours(id) ON DELETE SET NULL,
  68 |             duration_days INTEGER,
  69 |             start_date TEXT,
  70 |             flexibility TEXT,
  71 |             num_adults INTEGER NOT NULL DEFAULT 2,
  72 |             num_children INTEGER NOT NULL DEFAULT 0,
  73 |             num_infants INTEGER NOT NULL DEFAULT 0,
  74 |             travel_theme TEXT,
  75 |             accommodation_level TEXT CHECK (accommodation_level IN ('budget', 'standard', 'comfort', 'luxury', 'ultra-luxury')),
  76 |             budget_per_person REAL,
  77 |             budget_currency TEXT DEFAULT 'USD',
  78 |             special_interests TEXT DEFAULT '[]',
  79 |             dietary_requirements TEXT,
  80 |             mobility_requirements TEXT,
  81 |             traveler_notes TEXT,
  82 |             internal_notes TEXT,
  83 |             source TEXT DEFAULT 'website',
  84 |             utm_source TEXT,
  85 |             utm_medium TEXT,
  86 |             utm_campaign TEXT,
  87 |             ip_address TEXT,
  88 | ... (120 more lines truncated)
```
##### Function/Method: `scripts.prepare_cb_51` (Lines 51–51, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Prepare Cb 51** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `prepare_cb_51` (lines 51–51, CC=1) taking `c`.

```javascript
  51 |       const existingCols = db.prepare('PRAGMA table_info(inquiries)').all().map((c) => c.name);
```
##### Function/Method: `scripts.transaction_cb_55` (Lines 55–117, CC=2)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Transaction Cb 55** by orchestrating `db.exec`.
- **Signature & Contract:** Public `javascript` routine `transaction_cb_55` (lines 55–117, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `db.exec`.
```javascript
  55 |       const rebuild = db.transaction(() => {
  56 |         db.exec(`
  57 |           CREATE TABLE inquiries_v2 (
  58 |             id INTEGER PRIMARY KEY AUTOINCREMENT,
  59 |             reference_id TEXT UNIQUE NOT NULL,
  60 |             status TEXT NOT NULL DEFAULT 'new' CHECK (status IN ('new', 'in_review', 'quoted', 'booked', 'cancelled', 'completed', 'archived', 'deleted')),
  61 |             first_name TEXT NOT NULL,
  62 |             last_name TEXT NOT NULL,
  63 |             email TEXT NOT NULL,
  64 |             phone TEXT,
  65 |             country TEXT,
  66 |             destinations TEXT DEFAULT '[]',
  67 |             tour_id INTEGER REFERENCES tours(id) ON DELETE SET NULL,
  68 |             duration_days INTEGER,
  69 |             start_date TEXT,
  70 |             flexibility TEXT,
  71 |             num_adults INTEGER NOT NULL DEFAULT 2,
  72 |             num_children INTEGER NOT NULL DEFAULT 0,
  73 |             num_infants INTEGER NOT NULL DEFAULT 0,
  74 |             travel_theme TEXT,
  75 |             accommodation_level TEXT CHECK (accommodation_level IN ('budget', 'standard', 'comfort', 'luxury', 'ultra-luxury')),
  76 |             budget_per_person REAL,
  77 |             budget_currency TEXT DEFAULT 'USD',
  78 |             special_interests TEXT DEFAULT '[]',
  79 |             dietary_requirements TEXT,
  80 |             mobility_requirements TEXT,
  81 |             traveler_notes TEXT,
  82 |             internal_notes TEXT,
  83 |             source TEXT DEFAULT 'website',
  84 |             utm_source TEXT,
  85 |             utm_medium TEXT,
  86 |             utm_campaign TEXT,
  87 |             ip_address TEXT,
  88 |             user_agent TEXT,
  89 |             consent_accepted_at TEXT,
  90 |             archived_at TEXT,
  91 |             deleted_at TEXT,
  92 |             anonymized_at TEXT,
  93 |             created_at TEXT NOT NULL DEFAULT (datetime('now')),
  94 |             updated_at TEXT NOT NULL DEFAULT (datetime('now'))
  95 |           );
  96 |           INSERT INTO inquiries_v2 (
  97 |             id, reference_id, status, first_name, last_name, email, phone, country,
  98 |             destinations, tour_id, duration_days, start_date, flexibility,
  99 |             num_adults, num_children, num_infants, travel_theme, accommodation_level,
 100 | ... (18 more lines truncated)
```
##### Function/Method: `scripts.prepare_cb_145` (Lines 145–145, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Prepare Cb 145** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `prepare_cb_145` (lines 145–145, CC=1) taking `c`.

```javascript
 145 |         db.prepare('PRAGMA table_info(strangers_camp_inquiries)').all().map((c) => c.name)
```
##### Function/Method: `scripts.transaction_cb_153` (Lines 153–189, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Transaction Cb 153** by orchestrating `db.exec`.
- **Signature & Contract:** Public `javascript` routine `transaction_cb_153` (lines 153–189, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `db.exec`.
```javascript
 153 |       const rebuildCamp = db.transaction(() => {
 154 |         db.exec(`
 155 |           CREATE TABLE strangers_camp_inquiries_v2 (
 156 |             id INTEGER PRIMARY KEY AUTOINCREMENT,
 157 |             reference_id TEXT UNIQUE NOT NULL,
 158 |             destination_id INTEGER REFERENCES destinations(id) ON DELETE SET NULL,
 159 |             destination_name TEXT NOT NULL,
 160 |             name TEXT NOT NULL,
 161 |             age INTEGER NOT NULL,
 162 |             country_code TEXT NOT NULL DEFAULT '+91',
 163 |             phone TEXT NOT NULL,
 164 |             email TEXT NOT NULL,
 165 |             requirements TEXT,
 166 |             status TEXT NOT NULL DEFAULT 'new' CHECK (status IN ('new', 'contacted', 'confirmed', 'completed', 'cancelled', 'archived', 'deleted')),
 167 |             internal_notes TEXT,
 168 |             archived_at TEXT,
 169 |             deleted_at TEXT,
 170 |             anonymized_at TEXT,
 171 |             created_at TEXT NOT NULL DEFAULT (datetime('now')),
 172 |             updated_at TEXT NOT NULL DEFAULT (datetime('now'))
 173 |           );
 174 |           INSERT INTO strangers_camp_inquiries_v2 (
 175 |             id, reference_id, destination_id, destination_name, name, age,
 176 |             country_code, phone, email, requirements, status, internal_notes,
 177 |             archived_at, deleted_at, anonymized_at, created_at, updated_at
 178 |           )
 179 |           SELECT
 180 |             id, reference_id, destination_id, destination_name, name, age,
 181 |             country_code, phone, email, requirements, status, ${campNotesExpr},
 182 |             ${campArchExpr}, ${campDelExpr}, ${campAnonExpr}, created_at, updated_at
 183 |           FROM strangers_camp_inquiries;
 184 |           DROP TABLE strangers_camp_inquiries;
 185 |           ALTER TABLE strangers_camp_inquiries_v2 RENAME TO strangers_camp_inquiries;
 186 |           CREATE INDEX IF NOT EXISTS idx_strangers_camp_inquiries_ref ON strangers_camp_inquiries(reference_id);
 187 |           CREATE INDEX IF NOT EXISTS idx_strangers_camp_inquiries_status ON strangers_camp_inquiries(status);
 188 |         `);
 189 |       });
```
##### Function/Method: `scripts.anonymizeInquiryPII` (Lines 213–250, CC=2)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Privacy Policy Section 5: Scrubs PII in-place while preserving non-PII reference, destination/tour, status, and consent_accepted_at metadata.
- **Signature & Contract:** Public `javascript` routine `anonymizeInquiryPII` (lines 213–250, CC=2) taking `db, table, referenceId`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (table === 'inquiries') {`. Invokes: `db
      .prepare`, `db
    .prepare`, `ensureInquiryRetentionSchema`.
```javascript
 213 | export function anonymizeInquiryPII(db, table, referenceId) {
 214 |   ensureInquiryRetentionSchema(db);
 215 |   if (table === 'inquiries') {
 216 |     const res = db
 217 |       .prepare(
 218 |         `UPDATE inquiries
 219 |          SET first_name = '[REDACTED]',
 220 |              last_name = '[REDACTED]',
 221 |              email = 'redacted@privacy.route26holidays.invalid',
 222 |              phone = NULL,
 223 |              traveler_notes = NULL,
 224 |              dietary_requirements = NULL,
 225 |              mobility_requirements = NULL,
 226 |              ip_address = NULL,
 227 |              user_agent = NULL,
 228 |              anonymized_at = datetime('now'),
 229 |              updated_at = datetime('now')
 230 |          WHERE reference_id = ?`
 231 |       )
 232 |       .run(referenceId);
 233 |     return res.changes > 0;
 234 |   }
 235 | 
 236 |   const res = db
 237 |     .prepare(
 238 |       `UPDATE strangers_camp_inquiries
 239 |        SET name = '[REDACTED]',
 240 |            age = 0,
 241 |            phone = '[REDACTED]',
 242 |            email = 'redacted@privacy.route26holidays.invalid',
 243 |            requirements = NULL,
 244 |            anonymized_at = datetime('now'),
 245 |            updated_at = datetime('now')
 246 |        WHERE reference_id = ?`
 247 |     )
 248 |     .run(referenceId);
 249 |   return res.changes > 0;
 250 | }
```
##### Function/Method: `scripts.runRetentionMaintenance` (Lines 255–356, CC=6)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Executes lifecycle retention sweeps & SQLite maintenance.
- **Signature & Contract:** Public `javascript` routine `runRetentionMaintenance` (lines 255–356, CC=6) taking `db`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (dryRun) {`; `if (options.vacuum) {`. Invokes: `Boolean`, `String`, `count`, `db
      .prepare`, `db.exec`, `db.pragma`.- **Error Handling:** Handles errors/exceptions via: `try {`; `catch {`.
```javascript
 255 | export function runRetentionMaintenance(db, options = {}) {
 256 |   ensureInquiryRetentionSchema(db);
 257 |   const dryRun = Boolean(options.dryRun);
 258 |   const nowExpr = options.referenceNow ? `'${String(options.referenceNow).replace(/'/g, "''")}'` : `'now'`;
 259 | 
 260 |   const report = {
 261 |     dryRun,
 262 |     executedAt: new Date().toISOString(),
 263 |     archivedInquiries: 0,
 264 |     archivedCampInquiries: 0,
 265 |     purgedDeletedInquiries: 0,
 266 |     purgedDeletedCampInquiries: 0,
 267 |     anonymizedArchivedInquiries: 0,
 268 |     anonymizedArchivedCampInquiries: 0,
 269 |     pragmaOptimized: false,
 270 |     walCheckpointed: false,
 271 |     vacuumed: false,
 272 |   };
 273 | 
 274 |   const count = (sql) => db.prepare(sql).get().c;
 275 | 
 276 |   const archiveInqWhere = `(
 277 |     (status IN ('new', 'in_review', 'cancelled') AND updated_at < datetime(${nowExpr}, '-90 days'))
 278 |     OR (status = 'completed' AND updated_at < datetime(${nowExpr}, '-60 days'))
 279 |   )`;
 280 |   const archiveCampWhere = `(
 281 |     status IN ('confirmed', 'completed', 'cancelled')
 282 |     AND updated_at < datetime(${nowExpr}, '-30 days')
 283 |   )`;
 284 |   const purgeInqWhere = `status = 'deleted' AND COALESCE(deleted_at, updated_at) < datetime(${nowExpr}, '-30 days')`;
 285 |   const purgeCampWhere = `status = 'deleted' AND COALESCE(deleted_at, updated_at) < datetime(${nowExpr}, '-30 days')`;
 286 |   const anonInqWhere = `status = 'archived' AND anonymized_at IS NULL AND COALESCE(archived_at, updated_at) < datetime(${nowExpr}, '-365 days')`;
 287 |   const anonCampWhere = `status = 'archived' AND anonymized_at IS NULL AND COALESCE(archived_at, updated_at) < datetime(${nowExpr}, '-90 days')`;
 288 | 
 289 |   if (dryRun) {
 290 |     report.archivedInquiries = count(`SELECT COUNT(*) AS c FROM inquiries WHERE ${archiveInqWhere}`);
 291 |     report.archivedCampInquiries = count(`SELECT COUNT(*) AS c FROM strangers_camp_inquiries WHERE ${archiveCampWhere}`);
 292 |     report.purgedDeletedInquiries = count(`SELECT COUNT(*) AS c FROM inquiries WHERE ${purgeInqWhere}`);
 293 |     report.purgedDeletedCampInquiries = count(`SELECT COUNT(*) AS c FROM strangers_camp_inquiries WHERE ${purgeCampWhere}`);
 294 |     report.anonymizedArchivedInquiries = count(`SELECT COUNT(*) AS c FROM inquiries WHERE ${anonInqWhere}`);
 295 |     report.anonymizedArchivedCampInquiries = count(`SELECT COUNT(*) AS c FROM strangers_camp_inquiries WHERE ${anonCampWhere}`);
 296 |     return report;
 297 |   }
 298 | 
 299 |   const runTx = db.transaction(() => {
 300 | ... (57 more lines truncated)
```
##### Function/Method: `scripts.count` (Lines 274–274, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Count** by orchestrating `db.prepare`.
- **Signature & Contract:** Public `javascript` routine `count` (lines 274–274, CC=1) taking `sql`.
- **Control Flow & Calls:** Invokes: `db.prepare`.
```javascript
 274 |   const count = (sql) => db.prepare(sql).get().c;
```
##### Function/Method: `scripts.transaction_cb_299` (Lines 299–337, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Transaction Cb 299** by orchestrating `db
      .prepare`.
- **Signature & Contract:** Public `javascript` routine `transaction_cb_299` (lines 299–337, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `db
      .prepare`.
```javascript
 299 |   const runTx = db.transaction(() => {
 300 |     report.archivedInquiries = db
 301 |       .prepare(`UPDATE inquiries SET status = 'archived', archived_at = COALESCE(archived_at, datetime(${nowExpr})), updated_at = datetime(${nowExpr}) WHERE ${archiveInqWhere}`)
 302 |       .run().changes;
 303 | 
 304 |     report.archivedCampInquiries = db
 305 |       .prepare(`UPDATE strangers_camp_inquiries SET status = 'archived', archived_at = COALESCE(archived_at, datetime(${nowExpr})), updated_at = datetime(${nowExpr}) WHERE ${archiveCampWhere}`)
 306 |       .run().changes;
 307 | 
 308 |     report.purgedDeletedInquiries = db
 309 |       .prepare(`DELETE FROM inquiries WHERE ${purgeInqWhere}`)
 310 |       .run().changes;
 311 | 
 312 |     report.purgedDeletedCampInquiries = db
 313 |       .prepare(`DELETE FROM strangers_camp_inquiries WHERE ${purgeCampWhere}`)
 314 |       .run().changes;
 315 | 
 316 |     report.anonymizedArchivedInquiries = db
 317 |       .prepare(
 318 |         `UPDATE inquiries
 319 |          SET first_name = '[REDACTED]', last_name = '[REDACTED]',
 320 |              email = 'redacted@privacy.route26holidays.invalid',
 321 |              phone = NULL, traveler_notes = NULL, dietary_requirements = NULL,
 322 |              mobility_requirements = NULL, ip_address = NULL, user_agent = NULL,
 323 |              anonymized_at = datetime(${nowExpr}), updated_at = datetime(${nowExpr})
 324 |          WHERE ${anonInqWhere}`
 325 |       )
 326 |       .run().changes;
 327 | 
 328 |     report.anonymizedArchivedCampInquiries = db
 329 |       .prepare(
 330 |         `UPDATE strangers_camp_inquiries
 331 |          SET name = '[REDACTED]', age = 0, phone = '[REDACTED]',
 332 |              email = 'redacted@privacy.route26holidays.invalid', requirements = NULL,
 333 |              anonymized_at = datetime(${nowExpr}), updated_at = datetime(${nowExpr})
 334 |          WHERE ${anonCampWhere}`
 335 |       )
 336 |       .run().changes;
 337 |   });
```

#### File: `scripts/run-retention-maintenance.js` (javascript)
`scripts/run-retention-maintenance.js` is a 27-line `javascript` file belonging to module `scripts`. It uses SQLite (better-sqlite3) and fulfills the architectural role(s) of CLI_Script, ORM_Entity. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import Database from 'better-sqlite3';`, `import { join } from 'node:path';`, `import { runRetentionMaintenance } from './retention-core.mjs';`


```javascript
   1 | #!/usr/bin/env node
   2 | /**
   3 |  * scripts/run-retention-maintenance.js
   4 |  * Plain Node.js CLI runner for scheduled SQLite data retention & maintenance sweeps.
   5 |  * Works natively inside the production Docker container (no tsx/TypeScript needed).
   6 |  *
   7 |  * Usage:
   8 |  *   node scripts/run-retention-maintenance.js [--dry-run] [--vacuum]
   9 |  */
  10 | import Database from 'better-sqlite3';
  11 | import { join } from 'node:path';
  12 | import { runRetentionMaintenance } from './retention-core.mjs';
  13 | 
  14 | const args = new Set(process.argv.slice(2));
  15 | const dryRun = args.has('--dry-run');
  16 | const vacuum = args.has('--vacuum');
  17 | const dbPath = process.env.DATABASE_PATH || join(process.cwd(), 'data', 'route26.db');
  18 | 
  19 | console.log(`Route26 Retention Maintenance (${dryRun ? 'DRY-RUN' : 'LIVE'}${vacuum ? ' + VACUUM' : ''}) on ${dbPath}`);
  20 | const db = new Database(dbPath);
  21 | db.pragma('journal_mode = WAL');
  22 | try {
  23 |   const report = runRetentionMaintenance(db, { dryRun, vacuum });
  24 |   console.log(JSON.stringify(report, null, 2));
  25 | } finally {
  26 |   db.close();
  27 | }
```
#### File: `scripts/seed.js` (javascript)
`scripts/seed.js` is a 3607-line `javascript` file belonging to module `scripts`. It uses Astro, Auth/Security (JWT/OTP/SMTP), SQLite (better-sqlite3) and fulfills the architectural role(s) of CLI_Script, ORM_Entity. It defines 0 class(es)/type(s), 5 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import Database from 'better-sqlite3';`, `import bcrypt from 'bcrypt';`, `import { fileURLToPath } from 'url';`, `import { join, dirname } from 'path';`, `import { readFileSync, existsSync } from 'fs';`
- Database table `currency_rates` mapped to table/object `currency_rates` (SQLite/SQL).

##### Function/Method: `scripts.c` (Lines 13–13, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** 1. Seed Admin User
- **Signature & Contract:** Public `javascript` routine `c` (lines 13–13, CC=1) taking `none`.

```javascript
  13 | const userCols = db.prepare("PRAGMA table_info(users)").all().map(c => c.name);
```
##### Function/Method: `scripts.c` (Lines 935–935, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **C** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `c` (lines 935–935, CC=1) taking `none`.

```javascript
 935 | const destCols = db.prepare("PRAGMA table_info(destinations)").all().map(c => c.name);
```
##### Function/Method: `scripts.c` (Lines 3147–3147, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **C** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `c` (lines 3147–3147, CC=1) taking `none`.

```javascript
3147 | const advCols = db.prepare("PRAGMA table_info(advisors)").all().map(c => c.name);
```
##### Function/Method: `scripts.c` (Lines 3345–3345, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **C** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `c` (lines 3345–3345, CC=1) taking `none`.

```javascript
3345 | const revCols = db.prepare("PRAGMA table_info(reviews)").all().map(c => c.name);
```
##### Function/Method: `scripts.transaction_cb_3598` (Lines 3598–3600, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Transaction Cb 3598** by orchestrating `insertContent.run`.
- **Signature & Contract:** Public `javascript` routine `transaction_cb_3598` (lines 3598–3600, CC=2) taking `entries`.
- **Control Flow & Calls:** Invokes: `insertContent.run`.- **Side Effects & Post-Conditions:** Persists/mutates state via `insertcontent.run`.
```javascript
3598 | const insertAllContent = db.transaction((entries) => {
3599 |   for (const e of entries) insertContent.run(e);
3600 | });
```

#### File: `scripts/sync-prod-data.js` (javascript)
`scripts/sync-prod-data.js` is a 169-line `javascript` file belonging to module `scripts`. It uses SQLite (better-sqlite3) and fulfills the architectural role(s) of CLI_Script, ORM_Entity. It defines 0 class(es)/type(s), 9 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import Database from 'better-sqlite3';`, `import { existsSync, copyFileSync } from 'fs';`, `import { resolve, join } from 'path';`

##### Function/Method: `scripts.getArg` (Lines 23–27, CC=2)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Get Arg** by orchestrating `a.startsWith`, `args.find`, `match.slice`.
- **Signature & Contract:** Public `javascript` routine `getArg` (lines 23–27, CC=2) taking `name, fallback`.
- **Control Flow & Calls:** Invokes: `a.startsWith`, `args.find`, `match.slice`.
```javascript
  23 | const getArg = (name, fallback) => {
  24 |   const prefix = `--${name}=`;
  25 |   const match = args.find((a) => a.startsWith(prefix));
  26 |   return match ? match.slice(prefix.length) : fallback;
  27 | };
```
##### Function/Method: `scripts.find_cb_25` (Lines 25–25, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Find Cb 25** by orchestrating `a.startsWith`.
- **Signature & Contract:** Public `javascript` routine `find_cb_25` (lines 25–25, CC=1) taking `a`.
- **Control Flow & Calls:** Invokes: `a.startsWith`.
```javascript
  25 |   const match = args.find((a) => a.startsWith(prefix));
```
##### Function/Method: `scripts.flushWal` (Lines 59–65, CC=2)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Step 2: Flush WAL on source & target
- **Signature & Contract:** Public `javascript` routine `flushWal` (lines 59–65, CC=2) taking `p`.
- **Control Flow & Calls:** Invokes: `db.close`, `db.pragma`.- **Error Handling:** Handles errors/exceptions via: `try {`; `catch {}`.
```javascript
  59 | const flushWal = (p) => {
  60 |   try {
  61 |     const db = new Database(p);
  62 |     db.pragma('wal_checkpoint(TRUNCATE)');
  63 |     db.close();
  64 |   } catch {}
  65 | };
```
##### Function/Method: `scripts.checkIntegrity` (Lines 70–84, CC=4)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Step 2b: Integrity verification on source & target
- **Signature & Contract:** Public `javascript` routine `checkIntegrity` (lines 70–84, CC=4) taking `label, p`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!res || res[0]?.integrity_check !== 'ok') {`. Invokes: `console.error`, `db.close`, `db.pragma`.- **Error Handling:** Handles errors/exceptions via: `try {`; `catch (err) {`.
```javascript
  70 | const checkIntegrity = (label, p) => {
  71 |   try {
  72 |     const db = new Database(p);
  73 |     const res = db.pragma('integrity_check');
  74 |     db.close();
  75 |     if (!res || res[0]?.integrity_check !== 'ok') {
  76 |       console.error(`\n❌ Integrity check failed on ${label} (${p}):`, res);
  77 |       return false;
  78 |     }
  79 |     return true;
  80 |   } catch (err) {
  81 |     console.error(`\n❌ Error opening ${label} (${p}): ${err.message}`);
  82 |     return false;
  83 |   }
  84 | };
```
##### Function/Method: `scripts.transaction_cb_135` (Lines 135–163, CC=10)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Transaction Cb 135** by orchestrating `commonCols.map`, `console.log`, `sourceCols.includes`, `targetCols.filter`.
- **Signature & Contract:** Public `javascript` routine `transaction_cb_135` (lines 135–163, CC=10) taking `none`.
- **Control Flow & Calls:** Branches on 4 condition(s): `if (!tableExists) continue;`; `if (commonCols.length === 0) continue;`; `if (table === 'users') {`; `if (table === 'site_content' || table === 'tours' || table === 'destinations' || table === 'strangers_camp_details' || t`. Invokes: `commonCols.map`, `console.log`, `sourceCols.includes`, `targetCols.filter`, `targetDb
      .prepare`, `targetDb.prepare`.
```javascript
 135 | targetDb.transaction(() => {
 136 |   for (const table of tablesToMerge) {
 137 |     const tableExists = targetDb
 138 |       .prepare(`SELECT name FROM source_db.sqlite_master WHERE type='table' AND name=?`)
 139 |       .get(table);
 140 | 
 141 |     if (!tableExists) continue;
 142 | 
 143 |     const targetCols = targetDb.prepare(`PRAGMA main.table_info("${table}")`).all().map(c => c.name);
 144 |     const sourceCols = targetDb.prepare(`PRAGMA source_db.table_info("${table}")`).all().map(c => c.name);
 145 |     const commonCols = targetCols.filter(c => sourceCols.includes(c));
 146 |     if (commonCols.length === 0) continue;
 147 |     const colNames = commonCols.map(c => `"${c}"`).join(', ');
 148 | 
 149 |     if (table === 'users') {
 150 |       // Replace users so latest production password hash & 2FA secret are preserved
 151 |       targetDb.prepare(`INSERT OR REPLACE INTO main.users (${colNames}) SELECT ${colNames} FROM source_db.users`).run();
 152 |       console.log(`  ✓ Synced table [users] (admin credentials & 2FA tokens)`);
 153 |     } else if (table === 'site_content' || table === 'tours' || table === 'destinations' || table === 'strangers_camp_details' || table === 'advisors') {
 154 |       // In content mode, replace updated catalog/content rows by primary key
 155 |       targetDb.prepare(`INSERT OR REPLACE INTO main.${table} (${colNames}) SELECT ${colNames} FROM source_db.${table}`).run();
 156 |       console.log(`  ✓ Synced table [${table}]`);
 157 |     } else {
 158 |       // For inquiries & live tables, insert new rows without overwriting existing IDs
 159 |       targetDb.prepare(`INSERT OR IGNORE INTO main.${table} (${colNames}) SELECT ${colNames} FROM source_db.${table}`).run();
 160 |       console.log(`  ✓ Synced table [${table}]`);
 161 |     }
 162 |   }
 163 | })();
```
##### Function/Method: `scripts.c` (Lines 143–143, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **C** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `c` (lines 143–143, CC=1) taking `none`.

```javascript
 143 |     const targetCols = targetDb.prepare(`PRAGMA main.table_info("${table}")`).all().map(c => c.name);
```
##### Function/Method: `scripts.c` (Lines 144–144, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **C** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `c` (lines 144–144, CC=1) taking `none`.

```javascript
 144 |     const sourceCols = targetDb.prepare(`PRAGMA source_db.table_info("${table}")`).all().map(c => c.name);
```
##### Function/Method: `scripts.c` (Lines 145–145, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **C** by orchestrating `sourceCols.includes`.
- **Signature & Contract:** Public `javascript` routine `c` (lines 145–145, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `sourceCols.includes`.
```javascript
 145 |     const commonCols = targetCols.filter(c => sourceCols.includes(c));
```
##### Function/Method: `scripts.c` (Lines 147–147, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **C** as a self-contained step.
- **Signature & Contract:** Public `javascript` routine `c` (lines 147–147, CC=1) taking `none`.

```javascript
 147 |     const colNames = commonCols.map(c => `"${c}"`).join(', ');
```


---
