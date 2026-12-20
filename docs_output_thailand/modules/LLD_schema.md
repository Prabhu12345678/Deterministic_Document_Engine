# Low-Level Design (LLD): ThailandHolidays_Codex (schema)

- **Git HEAD Commit:** `949cf593517648741adc150670a06f44b700d11b`

---

## Module: `schema`
- **Languages:** sql
- **Frameworks:** Standard
- **Confidence Score:** **94.12%**

### Module Architectural Narrative & Runtime
Module `schema` comprises 1 source/configuration file(s) written in sql using standard libraries. It implements 0 business use case(s), exposes 0 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `04a58082682d0672a84537ea618ce1244a2a5963f2d765c236036aa686920fef`.

- **Dependencies:** No external package manifest dependencies declared.

### Class Diagram
```mermaid
classDiagram
    class Class_10 {
    }
    class Class_33 {
    }
    class Class_65 {
    }
    class Class_79 {
    }
    class Class_115 {
    }
    class Class_134 {
    }
    class Class_158 {
    }
    class Class_185 {
    }
    class Class_227 {
    }
    class Class_237 {
    }
    class Class_250 {
    }
    class Class_287 {
    }
    class Class_299 {
    }
    class Class_319 {
    }
    class Class_338 {
    }
```

### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `schema/schema.sql` | sql | 357 | 1 |


### SQL & Data Layer Table Lineage
| Table | Operation | File | Line |
| :--- | :--- | :--- | :---: |
| `tours` | `REFERENCES` | `schema/schema.sql` | 117 |
| `tours` | `REFERENCES` | `schema/schema.sql` | 160 |
| `advisors` | `REFERENCES` | `schema/schema.sql` | 161 |
| `tours` | `REFERENCES` | `schema/schema.sql` | 197 |
| `advisors` | `REFERENCES` | `schema/schema.sql` | 257 |
| `destinations` | `REFERENCES` | `schema/schema.sql` | 302 |
| `destinations` | `REFERENCES` | `schema/schema.sql` | 321 |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `schema/schema.sql` (sql)
`schema/schema.sql` is a 357-line `sql` file belonging to module `schema`. It uses standard language runtime and fulfills the architectural role(s) of Database_Object. It defines 15 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- **`Class_10`** (lines 10–30): exposes no methods.
- **`Class_33`** (lines 33–62): exposes no methods.
- **`Class_65`** (lines 65–76): exposes no methods.
- **`Class_79`** (lines 79–112): exposes no methods.
- **`Class_115`** (lines 115–131): exposes no methods.
- **`Class_134`** (lines 134–155): exposes no methods.
- **`Class_158`** (lines 158–182): exposes no methods.
- **`Class_185`** (lines 185–224): exposes no methods.
- **`Class_227`** (lines 227–234): exposes no methods.
- **`Class_237`** (lines 237–247): exposes no methods.
- **`Class_250`** (lines 250–268): exposes no methods.
- **`Class_287`** (lines 287–294): exposes no methods.
- **`Class_299`** (lines 299–313): exposes no methods.
- **`Class_319`** (lines 319–333): exposes no methods.
- **`Class_338`** (lines 338–352): exposes no methods.
- Database table `users` mapped to table/object `users` (SQL).
- Database table `destinations` mapped to table/object `destinations` (SQL).
- Database table `travel_themes` mapped to table/object `travel_themes` (SQL).
- Database table `tours` mapped to table/object `tours` (SQL).
- Database table `itinerary_days` mapped to table/object `itinerary_days` (SQL).
- Database table `advisors` mapped to table/object `advisors` (SQL).
- Database table `reviews` mapped to table/object `reviews` (SQL).
- Database table `inquiries` mapped to table/object `inquiries` (SQL).
- Database table `newsletter_subscriptions` mapped to table/object `newsletter_subscriptions` (SQL).
- Database table `seasonal_highlights` mapped to table/object `seasonal_highlights` (SQL).
- Database table `guides` mapped to table/object `guides` (SQL).
- Database table `site_content` mapped to table/object `site_content` (SQL).
- Database table `strangers_camp_inquiries` mapped to table/object `strangers_camp_inquiries` (SQL).
- Database table `strangers_camp_details` mapped to table/object `strangers_camp_details` (SQL).
- Database table `currency_rates` mapped to table/object `currency_rates` (SQL).
- Database index `idx_tours_theme` mapped to table/object `idx_tours_theme` (SQL).
- Database index `idx_tours_featured` mapped to table/object `idx_tours_featured` (SQL).
- Database index `idx_tours_active` mapped to table/object `idx_tours_active` (SQL).
- Database index `idx_tours_duration` mapped to table/object `idx_tours_duration` (SQL).
- Database index `idx_destinations_country` mapped to table/object `idx_destinations_country` (SQL).
- Database index `idx_destinations_region` mapped to table/object `idx_destinations_region` (SQL).
- Database index `idx_destinations_featured` mapped to table/object `idx_destinations_featured` (SQL).
- Database index `idx_inquiries_status` mapped to table/object `idx_inquiries_status` (SQL).
- Database index `idx_inquiries_email` mapped to table/object `idx_inquiries_email` (SQL).
- Database index `idx_inquiries_ref` mapped to table/object `idx_inquiries_ref` (SQL).
- Database index `idx_reviews_tour` mapped to table/object `idx_reviews_tour` (SQL).
- Database index `idx_reviews_featured` mapped to table/object `idx_reviews_featured` (SQL).
- Database index `idx_itinerary_tour` mapped to table/object `idx_itinerary_tour` (SQL).
- Database index `idx_guides_published` mapped to table/object `idx_guides_published` (SQL).
- Database index `idx_site_content_category` mapped to table/object `idx_site_content_category` (SQL).
- Database index `idx_strangers_camp_inquiries_ref` mapped to table/object `idx_strangers_camp_inquiries_ref` (SQL).
- Database index `idx_strangers_camp_inquiries_status` mapped to table/object `idx_strangers_camp_inquiries_status` (SQL).
- Database index `idx_strangers_camp_details_slug` mapped to table/object `idx_strangers_camp_details_slug` (SQL).
- Database index `idx_currency_rates_code` mapped to table/object `idx_currency_rates_code` (SQL).
- Database index `idx_currency_rates_active` mapped to table/object `idx_currency_rates_active` (SQL).


```sql
   1 | -- Route26 Holidays Database Schema
   2 | -- SQLite with WAL mode for high-concurrency
   3 | 
   4 | PRAGMA journal_mode = WAL;
   5 | PRAGMA synchronous = NORMAL;
   6 | PRAGMA foreign_keys = ON;
   7 | PRAGMA busy_timeout = 5000;
   8 | 
   9 | -- Users table (admin and portal users)
  10 | CREATE TABLE IF NOT EXISTS users (
  11 |     id INTEGER PRIMARY KEY AUTOINCREMENT,
  12 |     email TEXT UNIQUE NOT NULL,
  13 |     password_hash TEXT NOT NULL,
  14 |     role TEXT NOT NULL DEFAULT 'site_manager' CHECK (role IN ('super_admin', 'site_admin', 'site_manager', 'admin', 'editor', 'user')),
  15 |     full_name TEXT,
  16 |     status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'suspended')),
  17 |     created_by TEXT DEFAULT 'system',
  18 |     last_password_reset_at TEXT,
  19 |     force_password_reset INTEGER NOT NULL DEFAULT 1,
  20 |     totp_secret TEXT,
  21 |     totp_enabled INTEGER NOT NULL DEFAULT 0,
  22 |     totp_verified INTEGER NOT NULL DEFAULT 0,
  23 |     email_verified INTEGER NOT NULL DEFAULT 0,
  24 |     is_active INTEGER NOT NULL DEFAULT 1,
  25 |     last_login_at TEXT,
  26 |     failed_login_attempts INTEGER NOT NULL DEFAULT 0,
  27 |     locked_until TEXT,
  28 |     created_at TEXT NOT NULL DEFAULT (datetime('now')),
  29 |     updated_at TEXT NOT NULL DEFAULT (datetime('now'))
  30 | );
  31 | 
  32 | -- Destinations table
  33 | CREATE TABLE IF NOT EXISTS destinations (
  34 |     id INTEGER PRIMARY KEY AUTOINCREMENT,
  35 |     slug TEXT UNIQUE NOT NULL,
  36 |     name TEXT NOT NULL,
  37 |     country TEXT NOT NULL DEFAULT 'Thailand',
  38 |     region TEXT NOT NULL,
  39 |     category TEXT NOT NULL DEFAULT 'india' CHECK (category IN ('india', 'foreign', 'international')),
  40 |     thumbnail_image TEXT,
  41 |     quote TEXT,
  42 |     theme_text TEXT,
  43 |     theme_words TEXT DEFAULT '[]',
  44 |     short_description TEXT,
  45 |     description TEXT,
```

---
