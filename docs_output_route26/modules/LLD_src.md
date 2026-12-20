# Low-Level Design (LLD): Route26 (src)

- **Git HEAD Commit:** `Non-Git Snapshot`

---

## Module: `src`
- **Languages:** json, tsx, typescript
- **Frameworks:** Astro, Config (JSON), React/Next.js
- **Confidence Score:** **68.51%**

### Module Architectural Narrative & Runtime
Module `src` comprises 39 source/configuration file(s) written in json, tsx, typescript using Astro, Config (JSON), React/Next.js. It implements 15 business use case(s), exposes 0 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `5950acd0b453ac2cd7afdadc28ae1c9f63c73a0d9d6d2452b68f99324580e69a`.

- **Dependencies:** No external package manifest dependencies declared.

### Class Diagram
```mermaid
classDiagram
    class Camp {
    }
    class Props {
    }
    AstroProps <|-- Props
    class Props {
    }
    AstroProps <|-- Props
    class Props {
    }
    AstroProps <|-- Props
    class Props {
    }
    AstroProps <|-- Props
    class Props {
    }
    AstroProps <|-- Props
    class Props {
    }
    AstroProps <|-- Props
    class Props {
    }
    AstroProps <|-- Props
    class DestinationTheme {
    }
    class ThemeState {
    }
    class Destination {
    }
    class Props {
    }
    class Props {
    }
    AstroProps <|-- Props
    class FormEndpoint {
    }
    class FormConfig {
    }
    class UseFormSubmitResult {
    }
```

### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `src/components/CampsSection.astro` | tsx | 203 | 1 |
| `src/components/Step1Destination.astro` | tsx | 123 | 1 |
| `src/components/Step2Dates.astro` | tsx | 65 | 1 |
| `src/components/Step3Travelers.astro` | tsx | 161 | 1 |
| `src/components/Step4Accommodation.astro` | tsx | 102 | 1 |
| `src/components/Step5Details.astro` | tsx | 41 | 1 |
| `src/components/Step6LeadCapture.astro` | tsx | 235 | 1 |
| `src/components/ThemeProvider.astro` | tsx | 113 | 10 |
| `src/components/TravelForm.astro` | tsx | 663 | 1 |
| `src/data/camps/goa-beach-camp.json` | json | 17 | 1 |
| `src/data/camps/himalayan-adventure.json` | json | 17 | 1 |
| `src/data/config/footer.json` | json | 13 | 1 |
| `src/data/config/form.json` | json | 9 | 1 |
| `src/data/config/general.json` | json | 11 | 1 |
| `src/data/config/navigation.json` | json | 9 | 1 |
| `src/data/destinations/bali.json` | json | 13 | 1 |
| `src/data/destinations/bangkok.json` | json | 13 | 1 |
| `src/data/destinations/cambodia.json` | json | 13 | 1 |
| `src/data/destinations/china.json` | json | 13 | 1 |
| `src/data/destinations/dubai.json` | json | 13 | 1 |
| `src/data/destinations/england.json` | json | 13 | 1 |
| `src/data/destinations/jeddah.json` | json | 13 | 1 |
| `src/data/destinations/krabi.json` | json | 13 | 1 |
| `src/data/destinations/malaysia.json` | json | 13 | 1 |
| `src/data/destinations/maldives.json` | json | 13 | 1 |
| `src/data/destinations/phuket.json` | json | 13 | 1 |
| `src/data/destinations/singapore.json` | json | 13 | 1 |
| `src/data/destinations/sri-lanka.json` | json | 13 | 1 |
| `src/data/destinations/vietnam.json` | json | 13 | 1 |
| `src/layouts/Layout.astro` | tsx | 335 | 1 |
| `src/lib/form-providers.ts` | typescript | 399 | 20 |
| `src/pages/about.astro` | tsx | 251 | 1 |
| `src/pages/camp.astro` | tsx | 212 | 1 |
| `src/pages/contact.astro` | tsx | 315 | 2 |
| `src/pages/destinations.astro` | tsx | 153 | 1 |
| `src/pages/index.astro` | tsx | 204 | 2 |
| `src/pages/policy.astro` | tsx | 236 | 1 |
| `src/pages/privacy.astro` | tsx | 177 | 1 |
| `src/pages/terms.astro` | tsx | 108 | 1 |

### Detailed Business Use Cases
#### UC-001: UI Workflow: Camps Section
- **Trigger:** `Frontend Component `CampsSection.astro`` (`src/components/CampsSection.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `CampsSection.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.c` (UI / Presentation Layer, `src/components/CampsSection.astro:34–34`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `CampsSection.astro`
    Note over Entry: Render UI component `CampsSection.astro` and invoke backend 
    Entry-->>Actor: Response
```
#### UC-002: UI Workflow: Step1 Destination
- **Trigger:** `Frontend Component `Step1Destination.astro`` (`src/components/Step1Destination.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `Step1Destination.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.dest` (UI / Presentation Layer, `src/components/Step1Destination.astro:38–63`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `Step1Destination.astro`
    Note over Entry: Render UI component `Step1Destination.astro` and invoke back
    Entry-->>Actor: Response
```
#### UC-003: UI Workflow: Step2 Dates
- **Trigger:** `Frontend Component `Step2Dates.astro`` (`src/components/Step2Dates.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `Step2Dates.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.option` (UI / Presentation Layer, `src/components/Step2Dates.astro:25–63`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `Step2Dates.astro`
    Note over Entry: Render UI component `Step2Dates.astro` and invoke backend AP
    Entry-->>Actor: Response
```
#### UC-004: UI Workflow: Step3 Travelers
- **Trigger:** `Frontend Component `Step3Travelers.astro`` (`src/components/Step3Travelers.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `Step3Travelers.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.Counter` (UI / Presentation Layer, `src/components/Step3Travelers.astro:38–68`) **[LEAF]**    - L39 [`return`] Returns result to caller: return (
- **Terminal / Side-Effect Statements Executed:**
  - `src.Counter` L39 [return]: Returns result to caller: return (

```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `Step3Travelers.astro`
    Note over Entry: Render UI component `Step3Travelers.astro` and invoke backen
    Entry-->>Actor: Response
```
#### UC-005: UI Workflow: Step4 Accommodation
- **Trigger:** `Frontend Component `Step4Accommodation.astro`` (`src/components/Step4Accommodation.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `Step4Accommodation.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.acc` (UI / Presentation Layer, `src/components/Step4Accommodation.astro:50–100`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `Step4Accommodation.astro`
    Note over Entry: Render UI component `Step4Accommodation.astro` and invoke ba
    Entry-->>Actor: Response
```
#### UC-006: UI Workflow: Step5 Details
- **Trigger:** `Frontend Component `Step5Details.astro`` (`src/components/Step5Details.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `Step5Details.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.anon_27` (UI / Presentation Layer, `src/components/Step5Details.astro:27–27`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `Step5Details.astro`
    Note over Entry: Render UI component `Step5Details.astro` and invoke backend 
    Entry-->>Actor: Response
```
#### UC-007: UI Workflow: Step6 Lead Capture
- **Trigger:** `Frontend Component `Step6LeadCapture.astro`` (`src/components/Step6LeadCapture.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `Step6LeadCapture.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.anon_80` (UI / Presentation Layer, `src/components/Step6LeadCapture.astro:80–80`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `Step6LeadCapture.astro`
    Note over Entry: Render UI component `Step6LeadCapture.astro` and invoke back
    Entry-->>Actor: Response
```
#### UC-008: UI Workflow: Theme Provider
- **Trigger:** `Frontend Component `ThemeProvider.astro`` (`src/components/ThemeProvider.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `ThemeProvider.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.getThemeScript` (UI / Presentation Layer, `src/components/ThemeProvider.astro:25–112`) **[LEAF]**    - L26 [`return`] Returns result to caller: return `
- **Terminal / Side-Effect Statements Executed:**
  - `src.getThemeScript` L26 [return]: Returns result to caller: return `

```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `ThemeProvider.astro`
    Note over Entry: Render UI component `ThemeProvider.astro` and invoke backend
    Entry-->>Actor: Response
```
#### UC-009: UI Workflow: Travel Form
- **Trigger:** `Frontend Component `TravelForm.astro`` (`src/components/TravelForm.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `TravelForm.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Invokes outbound API via `fetch`
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.map_cb_68` (UI / Presentation Layer, `src/components/TravelForm.astro:68–93`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `TravelForm.astro`
    Note over Entry: Render UI component `TravelForm.astro` and invoke backend AP
    Entry-->>Actor: Response
```
#### UC-010: UI Workflow: Layout
- **Trigger:** `Frontend Component `Layout.astro`` (`src/layouts/Layout.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `Layout.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.addEventListener_cb_316` (UI / Presentation Layer, `src/layouts/Layout.astro:316–320`) **[LEAF]**    - L317 [`assign`] Computes/assigns `const isExpanded` using `menuBtn.getAttribute`
    - L318 [`call`] Calls `menuBtn.setAttribute`
    - L319 [`call`] Calls `mobileMenu.classList.toggle`
- **Terminal / Side-Effect Statements Executed:**
  - `src.addEventListener_cb_316` L319 [call]: Calls `mobileMenu.classList.toggle`

```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `Layout.astro`
    Note over Entry: Render UI component `Layout.astro` and invoke backend APIs
    Entry-->>Actor: Response
```
#### UC-011: UI Workflow: About
- **Trigger:** `Frontend Component `about.astro`` (`src/pages/about.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `about.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.member` (UI / Presentation Layer, `src/pages/about.astro:155–164`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `about.astro`
    Note over Entry: Render UI component `about.astro` and invoke backend APIs
    Entry-->>Actor: Response
```
#### UC-012: UI Workflow: Camp
- **Trigger:** `Frontend Component `camp.astro`` (`src/pages/camp.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `camp.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.f` (UI / Presentation Layer, `src/pages/camp.astro:9–9`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `camp.astro`
    Note over Entry: Render UI component `camp.astro` and invoke backend APIs
    Entry-->>Actor: Response
```
#### UC-013: UI Workflow: Contact
- **Trigger:** `Frontend Component `contact.astro`` (`src/pages/contact.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `contact.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Invokes outbound API via `fetch`
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.social` (UI / Presentation Layer, `src/pages/contact.astro:106–114`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `contact.astro`
    Note over Entry: Render UI component `contact.astro` and invoke backend APIs
    Entry-->>Actor: Response
```
#### UC-014: UI Workflow: Destinations
- **Trigger:** `Frontend Component `destinations.astro`` (`src/pages/destinations.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `destinations.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.f` (UI / Presentation Layer, `src/pages/destinations.astro:8–8`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `destinations.astro`
    Note over Entry: Render UI component `destinations.astro` and invoke backend 
    Entry-->>Actor: Response
```
#### UC-015: UI Workflow: Index
- **Trigger:** `Frontend Component `index.astro`` (`src/pages/index.astro`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `index.astro` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Updates client UI state
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `src.f` (UI / Presentation Layer, `src/pages/index.astro:12–12`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as src
    Actor->>Entry: Frontend Component `index.astro`
    Note over Entry: Render UI component `index.astro` and invoke backend APIs
    Entry-->>Actor: Response
```

### Class Inheritance & Interface Implementation (`extends` / `implements`)
| File | Class / Type | Kind | Inherits / Implements |
| :--- | :--- | :--- | :--- |
| `src/components/CampsSection.astro` | `Props` | interface | `AstroProps` |
| `src/components/Step1Destination.astro` | `Props` | interface | `AstroProps` |
| `src/components/Step2Dates.astro` | `Props` | interface | `AstroProps` |
| `src/components/Step3Travelers.astro` | `Props` | interface | `AstroProps` |
| `src/components/Step4Accommodation.astro` | `Props` | interface | `AstroProps` |
| `src/components/Step5Details.astro` | `Props` | interface | `AstroProps` |
| `src/components/Step6LeadCapture.astro` | `Props` | interface | `AstroProps` |
| `src/layouts/Layout.astro` | `Props` | interface | `AstroProps` |
### SQL & Data Layer Table Lineage
| Table | Operation | File | Line |
| :--- | :--- | :--- | :---: |
| `data` | `SELECT` | `src/components/ThemeProvider.astro` | 78 |
| `around` | `SELECT` | `src/data/camps/himalayan-adventure.json` | 16 |
| `the` | `SELECT` | `src/data/destinations/china.json` | 12 |
| `the` | `SELECT` | `src/pages/about.astro` | 43 |
| `personal` | `SELECT` | `src/pages/about.astro` | 64 |
| `first` | `SELECT` | `src/pages/about.astro` | 88 |
| `Oberoi` | `SELECT` | `src/pages/about.astro` | 153 |
| `airport` | `SELECT` | `src/pages/about.astro` | 153 |
| `Mumbai` | `SELECT` | `src/pages/about.astro` | 184 |
| `users` | `SELECT` | `src/pages/contact.astro` | 127 |
| `tropical` | `SELECT` | `src/pages/destinations.astro` | 20 |
| `pristine` | `SELECT` | `src/pages/destinations.astro` | 35 |
| `hidden` | `SELECT` | `src/pages/index.astro` | 72 |
| `scratch` | `SELECT` | `src/pages/index.astro` | 158 |
| `children.` | `SELECT` | `src/pages/privacy.astro` | 157 |
| `these` | `SELECT` | `src/pages/terms.astro` | 93 |
### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
| `src/data/camps/goa-beach-camp.json` | `siteName` | `Goa Beach Camp` | json |
| `src/data/camps/goa-beach-camp.json` | `slug` | `goa-beach-camp` | json |
| `src/data/camps/goa-beach-camp.json` | `date` | `2025-07-20` | json |
| `src/data/camps/goa-beach-camp.json` | `location` | `Palolem Beach, South Goa, India` | json |
| `src/data/camps/goa-beach-camp.json` | `capacity` | `25` | json |
| `src/data/camps/goa-beach-camp.json` | `booked` | `8` | json |
| `src/data/camps/goa-beach-camp.json` | `isActive` | `True` | json |
| `src/data/camps/goa-beach-camp.json` | `backgroundImage` | `/assets/camps/goa-camp.svg` | json |
| `src/data/camps/goa-beach-camp.json` | `theme.primary` | `#0891b2` | json |
| `src/data/camps/goa-beach-camp.json` | `theme.secondary` | `#0e7490` | json |
| `src/data/camps/goa-beach-camp.json` | `theme.accent` | `#f59e0b` | json |
| `src/data/camps/goa-beach-camp.json` | `theme.overlay` | `rgba(8, 145, 178, 0.6)` | json |
| `src/data/camps/goa-beach-camp.json` | `description` | `Join us for a tropical beach camping experience in Goa. Wake up to the sound of waves, enjoy beach bonfires, water sport` | json |
| `src/data/camps/himalayan-adventure.json` | `siteName` | `Himalayan Adventure Camp` | json |
| `src/data/camps/himalayan-adventure.json` | `slug` | `himalayan-adventure` | json |
| `src/data/camps/himalayan-adventure.json` | `date` | `2025-06-15` | json |
| `src/data/camps/himalayan-adventure.json` | `location` | `Manali, Himachal Pradesh, India` | json |
| `src/data/camps/himalayan-adventure.json` | `capacity` | `30` | json |
| `src/data/camps/himalayan-adventure.json` | `booked` | `12` | json |
| `src/data/camps/himalayan-adventure.json` | `isActive` | `True` | json |
| `src/data/camps/himalayan-adventure.json` | `backgroundImage` | `/assets/camps/himalayan-camp.svg` | json |
| `src/data/camps/himalayan-adventure.json` | `theme.primary` | `#7c3aed` | json |
| `src/data/camps/himalayan-adventure.json` | `theme.secondary` | `#5b21b6` | json |
| `src/data/camps/himalayan-adventure.json` | `theme.accent` | `#f59e0b` | json |
| `src/data/camps/himalayan-adventure.json` | `theme.overlay` | `rgba(124, 58, 237, 0.6)` | json |
| `src/data/camps/himalayan-adventure.json` | `description` | `Experience the majestic Himalayas in this 7-day adventure camp. Trek through pristine valleys, camp under star-filled sk` | json |
| `src/data/config/footer.json` | `companyName` | `Route26Holidays` | json |
| `src/data/config/footer.json` | `address` | `123 Travel Street, Adventure City, AC 12345` | json |
| `src/data/config/footer.json` | `phone` | `+91 98765 43210` | json |
| `src/data/config/footer.json` | `email` | `hello@route26holidays.com` | json |
| `src/data/config/footer.json` | `socialLinks` | `[5 items]` | json |
| `src/data/config/form.json` | `step1Title` | `Where do you want to go?` | json |
| `src/data/config/form.json` | `step1Subtitle` | `Select your dream destinations` | json |
| `src/data/config/form.json` | `step2Title` | `When do you want to travel?` | json |
| `src/data/config/form.json` | `step3Title` | `Who's traveling?` | json |
| `src/data/config/form.json` | `step4Title` | `Where would you like to stay?` | json |
| `src/data/config/form.json` | `step5Title` | `Special touches?` | json |
| `src/data/config/form.json` | `step6Title` | `Let's get in touch` | json |
| `src/data/config/general.json` | `siteTitle` | `Route26Holidays` | json |
| `src/data/config/general.json` | `tagline` | `Crafting Journeys, Creating Memories` | json |
| `src/data/config/general.json` | `defaultBackground` | `/assets/hero-default.svg` | json |
| `src/data/config/general.json` | `defaultTheme.primary` | `#0c93e7` | json |
| `src/data/config/general.json` | `defaultTheme.secondary` | `#064f84` | json |
| `src/data/config/general.json` | `defaultTheme.accent` | `#f59e0b` | json |
| `src/data/config/general.json` | `defaultTheme.overlay` | `rgba(0,0,0,0.5)` | json |
| `src/data/config/navigation.json` | `navItems` | `[5 items]` | json |
| `src/data/destinations/bali.json` | `name` | `Bali` | json |
| `src/data/destinations/bali.json` | `slug` | `bali` | json |
| `src/data/destinations/bali.json` | `order` | `2` | json |
| `src/data/destinations/bali.json` | `backgroundImage` | `/assets/destinations/bali.svg` | json |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `src/components/CampsSection.astro` (tsx)
`src/components/CampsSection.astro` is a 203-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 2 class(es)/type(s), 3 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { Fragment } from 'astro';`
- **`Camp`** (lines 5–21): exposes no methods.
- **`Props`** (lines 23–31 extending `AstroProps`): exposes no methods.

##### Function/Method: `src.c` (Lines 34–34, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **C** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `c` (lines 34–34, CC=1) taking `none`.

```tsx
  34 | const activeCamps = camps.filter(c => c.isActive);
```
##### Function/Method: `src.camp` (Lines 63–130, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Camp** by orchestrating `new Date`.
- **Signature & Contract:** Public `tsx` routine `camp` (lines 63–130, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `new Date`.
```tsx
  63 |           {activeCamps.map(camp => {
  64 |             const availableSeats = camp.capacity - camp.booked;
  65 |             const isFull = availableSeats <= 0;
  66 |             const fillPercentage = (camp.booked / camp.capacity) * 100;
  67 | 
  68 |             const cardStyle = camp.backgroundImage
  69 |               ? `background-image: linear-gradient(${camp.theme.overlay}, ${camp.theme.overlay}), url('${camp.backgroundImage}'); background-size: cover; background-position: center;`
  70 |               : `background: linear-gradient(135deg, ${camp.theme.primary}, ${camp.theme.secondary});`;
  71 | 
  72 |             return (
  73 |               <article
  74 |                 class={`camp-card relative h-[400px] group rounded-3xl overflow-hidden border border-gray-100 shadow-sm transition-all duration-500 ease-in-out cursor-pointer hover:shadow-xl hover:-translate-y-1 ${
  75 |                   isFull ? 'opacity-60 cursor-not-allowed' : ''
  76 |                 }`}
  77 |                 role="listitem"
  78 |                 data-camp-slug={camp.slug}
  79 |                 style={cardStyle}
  80 |               >
  81 |                 <!-- Overlay Content -->
  82 |                 <div class="absolute inset-0 p-6 flex flex-col justify-between z-10">
  83 |                   <!-- Top Badges -->
  84 |                   <div class="flex items-start justify-between">
  85 |                     <div class="flex flex-wrap gap-2">
  86 |                       <span class="px-3 py-1 rounded-full text-xs font-medium bg-white/90 backdrop-blur-sm text-gray-900 shadow-sm">
  87 |                         {new Date(camp.date).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })}
  88 |                       </span>
  89 |                       <span class="px-3 py-1 rounded-full text-xs font-medium bg-black/30 backdrop-blur-sm text-white border border-white/20">
  90 |                         {camp.location}
  91 |                       </span>
  92 |                     </div>
  93 |                     <div class="w-10 h-10 rounded-full bg-white/90 backdrop-blur-sm flex items-center justify-center text-xl shadow-sm" aria-hidden="true">🏕️</div>
  94 |                   </div>
  95 | 
  96 |                   <!-- Bottom Content -->
  97 |                   <div>
  98 |                     <h3 class="font-heading text-2xl font-bold text-white mb-2 drop-shadow-md">{camp.siteName}</h3>
  99 |                     <p class="text-white/95 text-sm mb-5 line-clamp-2 drop-shadow-sm">{camp.description || 'An unforgettable adventure awaits.'}</p>
 100 | 
 101 |                     <!-- Capacity Indicator -->
 102 |                     <div class="mb-5">
 103 |                       <div class="flex items-center justify-between text-xs mb-1.5">
 104 |                         <span class="font-medium text-white/90">Seats Available</span>
 105 |                         <span class="font-bold text-white bg-black/20 px-2 py-0.5 rounded-md">{availableSeats} / {camp.capacity}</span>
 106 |                       </div>
 107 |                       <div class="w-full h-2 bg-white/20 rounded-full overflow-hidden backdrop-blur-sm">
 108 | ... (23 more lines truncated)
```
##### Function/Method: `src.c` (Lines 152–160, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Map active camps for fast runtime access
- **Signature & Contract:** Public `tsx` routine `c` (lines 152–160, CC=1) taking `none`.

```tsx
 152 |     const campsData = activeCamps.map(c => ({
 153 |       slug: c.slug,
 154 |       siteName: c.siteName,
 155 |       date: c.date,
 156 |       location: c.location,
 157 |       capacity: c.capacity,
 158 |       booked: c.booked,
 159 |       description: c.description
 160 |     }));
```

#### File: `src/components/Step1Destination.astro` (tsx)
`src/components/Step1Destination.astro` is a 123-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 1 class(es)/type(s), 6 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- **`Props`** (lines 4–20 extending `AstroProps`): exposes no methods.

##### Function/Method: `src.dest` (Lines 38–63, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Dest** by orchestrating `onSelect`, `selectedDestinations.includes`.
- **Signature & Contract:** Public `tsx` routine `dest` (lines 38–63, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onSelect`, `selectedDestinations.includes`.
```tsx
  38 |     {destinations.map(dest => (
  39 |       <button
  40 |         type="button"
  41 |         role="option"
  42 |         aria-selected={selectedDestinations.includes(dest.slug)}
  43 |         class={`destination-card relative aspect-[4/3] rounded-2xl overflow-hidden border-2 transition-all duration-300 focus:outline-none focus:ring-2 focus:ring-offset-2 ${
  44 |           selectedDestinations.includes(dest.slug)
  45 |             ? 'border-primary ring-primary bg-primary/10'
  46 |             : 'border-gray-200 hover:border-primary/50'
  47 |         }`}
  48 |         data-destination={dest.slug}
  49 |         style={dest.backgroundImage ? `background-image: linear-gradient(${dest.theme.overlay}, ${dest.theme.overlay}), url('${dest.backgroundImage}'); background-size: cover; background-position: center;` : `background: linear-gradient(135deg, ${dest.theme.primary}, ${dest.theme.secondary});`}
  50 |         onclick={() => onSelect(dest.slug)}
  51 |       >
  52 |         <div class="absolute inset-0 flex items-end p-4 text-white">
  53 |           <span class="font-heading text-lg font-semibold w-full text-center drop-shadow-lg">{dest.name}</span>
  54 |         </div>
  55 |         {selectedDestinations.includes(dest.slug) && (
  56 |           <div class="absolute top-3 right-3 w-6 h-6 bg-primary rounded-full flex items-center justify-center">
  57 |             <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">
  58 |               <path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M5 13l4 4L19 7" />
  59 |             </svg>
  60 |           </div>
  61 |         )}
  62 |       </button>
  63 |     ))}
```
##### Function/Method: `src.anon_50` (Lines 50–50, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 50** by orchestrating `onSelect`.
- **Signature & Contract:** Public `tsx` routine `anon_50` (lines 50–50, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onSelect`.
```tsx
  50 |         onclick={() => onSelect(dest.slug)}
```
##### Function/Method: `src.anon_76` (Lines 76–76, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 76** by orchestrating `onSelect`.
- **Signature & Contract:** Public `tsx` routine `anon_76` (lines 76–76, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onSelect`.
```tsx
  76 |       onclick={() => onSelect('other')}
```
##### Function/Method: `src.anon_95` (Lines 95–95, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 95** by orchestrating `onOtherInput`.
- **Signature & Contract:** Public `tsx` routine `anon_95` (lines 95–95, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onOtherInput`.
```tsx
  95 |         oninput={(e: Event) => onOtherInput((e.target as HTMLInputElement).value)}
```
##### Function/Method: `src.card` (Lines 113–122, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Add click handlers for destination cards
- **Signature & Contract:** Public `tsx` routine `card` (lines 113–122, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (destination) {`. Invokes: `card.addEventListener`, `card.getAttribute`, `document.dispatchEvent`.
```tsx
 113 |   document.querySelectorAll('[data-destination]').forEach(card => {
 114 |     card.addEventListener('click', () => {
 115 |       const destination = card.getAttribute('data-destination');
 116 |       if (destination) {
 117 |         // Trigger custom event for parent form to handle
 118 |         const event = new CustomEvent('destination-select', { detail: { destination } });
 119 |         document.dispatchEvent(event);
 120 |       }
 121 |     });
 122 |   });
```
##### Function/Method: `src.addEventListener_cb_114` (Lines 114–121, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 114** by orchestrating `card.getAttribute`, `document.dispatchEvent`.
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_114` (lines 114–121, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (destination) {`. Invokes: `card.getAttribute`, `document.dispatchEvent`.
```tsx
 114 |     card.addEventListener('click', () => {
 115 |       const destination = card.getAttribute('data-destination');
 116 |       if (destination) {
 117 |         // Trigger custom event for parent form to handle
 118 |         const event = new CustomEvent('destination-select', { detail: { destination } });
 119 |         document.dispatchEvent(event);
 120 |       }
 121 |     });
```

#### File: `src/components/Step2Dates.astro` (tsx)
`src/components/Step2Dates.astro` is a 65-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 1 class(es)/type(s), 2 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- **`Props`** (lines 4–7 extending `AstroProps`): exposes no methods.

##### Function/Method: `src.option` (Lines 25–63, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Option** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `option` (lines 25–63, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
  25 |     {options.map(option => (
  26 |       <label
  27 |         class={`relative flex items-center p-5 rounded-2xl border-2 cursor-pointer transition-all duration-300 ${
  28 |           selectedOption === option.value
  29 |             ? 'border-primary bg-primary/5 ring-2 ring-primary/20'
  30 |             : 'border-gray-200 hover:border-primary/50 hover:bg-gray-50'
  31 |         }`}
  32 |       >
  33 |         <input
  34 |           type="radio"
  35 |           name="travelDates"
  36 |           value={option.value}
  37 |           checked={selectedOption === option.value}
  38 |           onchange={(e: Event) => onChange((e.target as HTMLInputElement).value)}
  39 |           class="sr-only"
  40 |           aria-describedby={`desc-${option.value}`}
  41 |         />
  42 |         <div class="absolute inset-0 bg-primary/5 rounded-2xl opacity-0 transition-opacity pointer-events-none" aria-hidden="true"></div>
  43 |         <div class="relative flex-1">
  44 |           <div class="flex items-center gap-3">
  45 |             <div class={`w-5 h-5 rounded-full border-2 flex items-center justify-center transition-all ${
  46 |               selectedOption === option.value
  47 |                 ? 'border-primary bg-primary'
  48 |                 : 'border-gray-300'
  49 |             }`}>
  50 |               {selectedOption === option.value && (
  51 |                 <svg class="w-3 h-3 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">
  52 |                   <path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M5 13l4 4L19 7" />
  53 |                 </svg>
  54 |               )}
  55 |             </div>
  56 |             <div>
  57 |               <p class="font-semibold text-gray-900">{option.label}</p>
  58 |               <p id={`desc-${option.value}`} class="text-sm text-gray-500">{option.description}</p>
  59 |             </div>
  60 |           </div>
  61 |         </div>
  62 |       </label>
  63 |     ))}
```
##### Function/Method: `src.anon_38` (Lines 38–38, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 38** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_38` (lines 38–38, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
  38 |           onchange={(e: Event) => onChange((e.target as HTMLInputElement).value)}
```

#### File: `src/components/Step3Travelers.astro` (tsx)
`src/components/Step3Travelers.astro` is a 161-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 1 class(es)/type(s), 5 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- **`Props`** (lines 4–15 extending `AstroProps`): exposes no methods.

##### Function/Method: `src.Counter` (Lines 38–68, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Counter** by orchestrating `Math.max`, `Math.min`, `onChange`.
- **Signature & Contract:** Public `tsx` routine `Counter` (lines 38–68, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `Math.max`, `Math.min`, `onChange`.
```tsx
  38 | function Counter({ label, count, min, max, onChange, unit }: { label: string; count: number; min: number; max: number; onChange: (v: number) => void; unit: string }) {
  39 |   return (
  40 |     <div class="flex items-center gap-4 p-4 bg-gray-50 rounded-xl">
  41 |       <div class="flex-1">
  42 |         <label class="block text-sm font-medium text-gray-700 mb-1">{label}</label>
  43 |         <p class="text-xs text-gray-500">{unit}</p>
  44 |       </div>
  45 |       <div class="flex items-center gap-3">
  46 |         <button
  47 |           type="button"
  48 |           onclick={() => onChange(Math.max(min, count - 1))}
  49 |           disabled={count <= min}
  50 |           class="w-10 h-10 rounded-full bg-white border border-gray-300 flex items-center justify-center text-gray-600 hover:bg-gray-100 disabled:opacity-50 disabled:cursor-not-allowed transition-colors focus:outline-none focus:ring-2 focus:ring-primary"
  51 |           aria-label={`Decrease ${label}`}
  52 |         >
  53 |           <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 12H4" /></svg>
  54 |         </button>
  55 |         <span class="text-2xl font-bold text-gray-900 min-w-[2rem] text-center">{count}</span>
  56 |         <button
  57 |           type="button"
  58 |           onclick={() => onChange(Math.min(max, count + 1))}
  59 |           disabled={count >= max}
  60 |           class="w-10 h-10 rounded-full bg-white border border-gray-300 flex items-center justify-center text-gray-600 hover:bg-gray-100 disabled:opacity-50 disabled:cursor-not-allowed transition-colors focus:outline-none focus:ring-2 focus:ring-primary"
  61 |           aria-label={`Increase ${label}`}
  62 |         >
  63 |           <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" /></svg>
  64 |         </button>
  65 |       </div>
  66 |     </div>
  67 |   );
  68 | }
```
##### Function/Method: `src.anon_48` (Lines 48–48, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 48** by orchestrating `Math.max`, `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_48` (lines 48–48, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `Math.max`, `onChange`.
```tsx
  48 |           onclick={() => onChange(Math.max(min, count - 1))}
```
##### Function/Method: `src.anon_58` (Lines 58–58, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 58** by orchestrating `Math.min`, `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_58` (lines 58–58, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `Math.min`, `onChange`.
```tsx
  58 |           onclick={() => onChange(Math.min(max, count + 1))}
```
##### Function/Method: `src.cat` (Lines 118–153, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Cat** by orchestrating `categories.includes`, `onCategoryToggle`.
- **Signature & Contract:** Public `tsx` routine `cat` (lines 118–153, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `categories.includes`, `onCategoryToggle`.
```tsx
 118 |       {categories_list.map(cat => (
 119 |         <label
 120 |           class={`relative flex items-center p-4 rounded-xl border-2 cursor-pointer transition-all duration-300 ${
 121 |             categories.includes(cat.value)
 122 |               ? 'border-primary bg-primary/5 ring-2 ring-primary/20'
 123 |               : 'border-gray-200 hover:border-primary/50 hover:bg-gray-50'
 124 |           }`}
 125 |         >
 126 |           <input
 127 |             type="checkbox"
 128 |             name="travelCategory"
 129 |             value={cat.value}
 130 |             checked={categories.includes(cat.value)}
 131 |             onchange={(e: Event) => onCategoryToggle(cat.value)}
 132 |             class="sr-only"
 133 |           />
 134 |           <div class="absolute inset-0 bg-primary/5 rounded-xl opacity-0 transition-opacity pointer-events-none" aria-hidden="true"></div>
 135 |           <div class="relative flex items-center gap-4">
 136 |             <span class="text-3xl" aria-hidden="true">{cat.icon}</span>
 137 |             <div class="flex-1">
 138 |               <p class="font-medium text-gray-900">{cat.label}</p>
 139 |             </div>
 140 |             <div class={`w-5 h-5 rounded border-2 flex items-center justify-center transition-all ${
 141 |               categories.includes(cat.value)
 142 |                 ? 'border-primary bg-primary'
 143 |                 : 'border-gray-300'
 144 |             }`}>
 145 |               {categories.includes(cat.value) && (
 146 |                 <svg class="w-3 h-3 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">
 147 |                   <path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M5 13l4 4L19 7" />
 148 |                 </svg>
 149 |               )}
 150 |             </div>
 151 |           </div>
 152 |         </label>
 153 |       ))}
```
##### Function/Method: `src.anon_131` (Lines 131–131, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 131** by orchestrating `onCategoryToggle`.
- **Signature & Contract:** Public `tsx` routine `anon_131` (lines 131–131, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onCategoryToggle`.
```tsx
 131 |             onchange={(e: Event) => onCategoryToggle(cat.value)}
```

#### File: `src/components/Step4Accommodation.astro` (tsx)
`src/components/Step4Accommodation.astro` is a 102-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 1 class(es)/type(s), 3 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- **`Props`** (lines 4–7 extending `AstroProps`): exposes no methods.

##### Function/Method: `src.acc` (Lines 50–100, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Acc** by orchestrating `acc.features.map`, `onChange`.
- **Signature & Contract:** Public `tsx` routine `acc` (lines 50–100, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `acc.features.map`, `onChange`.
```tsx
  50 |     {accommodations.map(acc => (
  51 |       <label
  52 |         class={`relative p-5 rounded-2xl border-2 cursor-pointer transition-all duration-300 h-full flex flex-col ${
  53 |           selectedOption === acc.value
  54 |             ? 'border-primary bg-primary/5 ring-2 ring-primary/20'
  55 |             : 'border-gray-200 hover:border-primary/50 hover:bg-gray-50'
  56 |         }`}
  57 |       >
  58 |         <input
  59 |           type="radio"
  60 |           name="accommodation"
  61 |           value={acc.value}
  62 |           checked={selectedOption === acc.value}
  63 |           onchange={(e: Event) => onChange((e.target as HTMLInputElement).value)}
  64 |           class="sr-only"
  65 |         />
  66 |         <div class="absolute inset-0 bg-primary/5 rounded-2xl opacity-0 transition-opacity pointer-events-none" aria-hidden="true"></div>
  67 |         <div class="relative flex-1">
  68 |           <div class="flex items-start gap-4">
  69 |             <span class="text-4xl mt-1 flex-shrink-0" aria-hidden="true">{acc.icon}</span>
  70 |             <div class="flex-1 min-w-0">
  71 |               <p class="font-semibold text-gray-900">{acc.label}</p>
  72 |               <p class="text-sm text-gray-500 mt-1">{acc.description}</p>
  73 |               <ul class="mt-3 space-y-1.5" role="list">
  74 |                 {acc.features.map(feature => (
  75 |                   <li class="flex items-center gap-2 text-sm text-gray-600">
  76 |                     <svg class="w-4 h-4 text-primary flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">
  77 |                       <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
  78 |                     </svg>
  79 |                     <span>{feature}</span>
  80 |                   </li>
  81 |                 ))}
  82 |               </ul>
  83 |             </div>
  84 |           </div>
  85 |         </div>
  86 |         <div class="relative mt-4 pt-4 border-t border-gray-100">
  87 |           <div class={`w-6 h-6 rounded-full border-2 flex items-center justify-center transition-all ${
  88 |             selectedOption === acc.value
  89 |               ? 'border-primary bg-primary'
  90 |               : 'border-gray-300'
  91 |           }`}>
  92 |             {selectedOption === acc.value && (
  93 |               <svg class="w-3.5 h-3.5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">
  94 |                 <path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M5 13l4 4L19 7" />
  95 | ... (6 more lines truncated)
```
##### Function/Method: `src.anon_63` (Lines 63–63, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 63** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_63` (lines 63–63, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
  63 |           onchange={(e: Event) => onChange((e.target as HTMLInputElement).value)}
```
##### Function/Method: `src.feature` (Lines 74–81, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Feature** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `feature` (lines 74–81, CC=1) taking `none`.

```tsx
  74 |                 {acc.features.map(feature => (
  75 |                   <li class="flex items-center gap-2 text-sm text-gray-600">
  76 |                     <svg class="w-4 h-4 text-primary flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">
  77 |                       <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
  78 |                     </svg>
  79 |                     <span>{feature}</span>
  80 |                   </li>
  81 |                 ))}
```

#### File: `src/components/Step5Details.astro` (tsx)
`src/components/Step5Details.astro` is a 41-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 1 class(es)/type(s), 7 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- **`Props`** (lines 4–7 extending `AstroProps`): exposes no methods.

##### Function/Method: `src.anon_27` (Lines 27–27, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 27** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_27` (lines 27–27, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
  27 |       oninput={(e: Event) => onChange((e.target as HTMLTextAreaElement).value)}
```
##### Function/Method: `src.anon_34` (Lines 34–34, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 34** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_34` (lines 34–34, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
  34 |     <button type="button" class="px-4 py-2 bg-gray-100 hover:bg-primary/10 border border-gray-200 hover:border-primary rounded-xl text-sm font-medium text-gray-700 transition-all" onclick={() => onChange(value + (value ? ', ' : '') + 'Anniversary celebration')}>💍 Anniversary</button>
```
##### Function/Method: `src.anon_35` (Lines 35–35, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 35** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_35` (lines 35–35, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
  35 |     <button type="button" class="px-4 py-2 bg-gray-100 hover:bg-primary/10 border border-gray-200 hover:border-primary rounded-xl text-sm font-medium text-gray-700 transition-all" onclick={() => onChange(value + (value ? ', ' : '') + 'Birthday surprise')}>🎂 Birthday</button>
```
##### Function/Method: `src.anon_36` (Lines 36–36, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 36** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_36` (lines 36–36, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
  36 |     <button type="button" class="px-4 py-2 bg-gray-100 hover:bg-primary/10 border border-gray-200 hover:border-primary rounded-xl text-sm font-medium text-gray-700 transition-all" onclick={() => onChange(value + (value ? ', ' : '') + 'Honeymoon')}>💝 Honeymoon</button>
```
##### Function/Method: `src.anon_37` (Lines 37–37, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 37** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_37` (lines 37–37, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
  37 |     <button type="button" class="px-4 py-2 bg-gray-100 hover:bg-primary/10 border border-gray-200 hover:border-primary rounded-xl text-sm font-medium text-gray-700 transition-all" onclick={() => onChange(value + (value ? ', ' : '') + 'Family reunion')}>👨‍👩‍👧‍👦 Family Reunion</button>
```
##### Function/Method: `src.anon_38` (Lines 38–38, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 38** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_38` (lines 38–38, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
  38 |     <button type="button" class="px-4 py-2 bg-gray-100 hover:bg-primary/10 border border-gray-200 hover:border-primary rounded-xl text-sm font-medium text-gray-700 transition-all" onclick={() => onChange(value + (value ? ', ' : '') + 'Adventure activities')}>🏔️ Adventure</button>
```
##### Function/Method: `src.anon_39` (Lines 39–39, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 39** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_39` (lines 39–39, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
  39 |     <button type="button" class="px-4 py-2 bg-gray-100 hover:bg-primary/10 border border-gray-200 hover:border-primary rounded-xl text-sm font-medium text-gray-700 transition-all" onclick={() => onChange(value + (value ? ', ' : '') + 'Photography tour')}>📸 Photography</button>
```

#### File: `src/components/Step6LeadCapture.astro` (tsx)
`src/components/Step6LeadCapture.astro` is a 235-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 1 class(es)/type(s), 10 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import { Fragment } from 'astro';`
- **`Props`** (lines 5–21 extending `AstroProps`): exposes no methods.

##### Function/Method: `src.anon_80` (Lines 80–80, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 80** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_80` (lines 80–80, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
  80 |               oninput={(e: Event) => onChange('fullName', (e.target as HTMLInputElement).value)}
```
##### Function/Method: `src.anon_96` (Lines 96–96, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 96** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_96` (lines 96–96, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
  96 |               oninput={(e: Event) => onChange('email', (e.target as HTMLInputElement).value)}
```
##### Function/Method: `src.anon_111` (Lines 111–111, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 111** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_111` (lines 111–111, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
 111 |               onchange={(e: Event) => onChange('nationality', (e.target as HTMLSelectElement).value)}
```
##### Function/Method: `src.nat` (Lines 115–117, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Nat** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `nat` (lines 115–117, CC=1) taking `none`.

```tsx
 115 |               {nationalities.map(nat => (
 116 |                 <option value={nat} selected={formData.nationality === nat}>{nat}</option>
 117 |               ))}
```
##### Function/Method: `src.anon_131` (Lines 131–131, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 131** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_131` (lines 131–131, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
 131 |                 onchange={(e: Event) => onChange('phoneCountryCode', (e.target as HTMLSelectElement).value)}
```
##### Function/Method: `src.cc` (Lines 134–136, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Cc** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `cc` (lines 134–136, CC=1) taking `none`.

```tsx
 134 |                 {countryCodes.map(cc => (
 135 |                   <option value={cc.code} selected={formData.phoneCountryCode === cc.code}>{cc.code} {cc.country}</option>
 136 |                 ))}
```
##### Function/Method: `src.anon_145` (Lines 145–145, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 145** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_145` (lines 145–145, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
 145 |                 oninput={(e: Event) => onChange('phoneNumber', (e.target as HTMLInputElement).value)}
```
##### Function/Method: `src.anon_165` (Lines 165–165, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 165** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_165` (lines 165–165, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
 165 |                 onchange={(e: Event) => onChange('whatsapp', (e.target as HTMLInputElement).checked)}
```
##### Function/Method: `src.anon_175` (Lines 175–175, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 175** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_175` (lines 175–175, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
 175 |                 onchange={(e: Event) => onChange('imessage', (e.target as HTMLInputElement).checked)}
```
##### Function/Method: `src.anon_186` (Lines 186–186, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 186** by orchestrating `onChange`.
- **Signature & Contract:** Public `tsx` routine `anon_186` (lines 186–186, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `onChange`.
```tsx
 186 |               onchange={(e: Event) => onChange('newsletter', (e.target as HTMLInputElement).checked)}
```

#### File: `src/components/ThemeProvider.astro` (tsx)
`src/components/ThemeProvider.astro` is a 113-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 2 class(es)/type(s), 1 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- **`DestinationTheme`** (lines 5–11): exposes no methods.
- **`ThemeState`** (lines 13–16): exposes no methods.

##### Function/Method: `src.getThemeScript` (Lines 25–112, CC=10)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Get Theme Script** by orchestrating `JSON.stringify`.
- **Signature & Contract:** Public `tsx` routine `getThemeScript` (lines 25–112, CC=10) taking `none`.
- **Control Flow & Calls:** Invokes: `JSON.stringify`.
```tsx
  25 | export function getThemeScript() {
  26 |   return `
  27 |     <script>
  28 |       // Theme management system
  29 |       const ThemeManager = (function() {
  30 |         let currentTheme = ${JSON.stringify(defaultTheme).replace(/\$/g, '\\$')};
  31 |         let isCampMode = false;
  32 |         const listeners = new Set();
  33 | 
  34 |         const root = document.documentElement;
  35 | 
  36 |         function applyTheme(theme, campMode = false) {
  37 |           currentTheme = theme;
  38 |           isCampMode = campMode;
  39 | 
  40 |           root.style.setProperty('--color-primary', theme.primary);
  41 |           root.style.setProperty('--color-secondary', theme.secondary);
  42 |           root.style.setProperty('--color-accent', theme.accent);
  43 |           root.style.setProperty('--color-overlay', theme.overlay);
  44 | 
  45 |           if (theme.backgroundImage) {
  46 |             root.style.setProperty('--bg-image', \`url("\${theme.backgroundImage}")\`);
  47 |             document.body.classList.add('has-bg-image');
  48 |           } else {
  49 |             document.body.classList.remove('has-bg-image');
  50 |           }
  51 | 
  52 |           if (campMode) {
  53 |             document.body.classList.add('camp-mode');
  54 |           } else {
  55 |             document.body.classList.remove('camp-mode');
  56 |           }
  57 | 
  58 |           notifyListeners();
  59 |         }
  60 | 
  61 |         function subscribe(fn) {
  62 |           listeners.add(fn);
  63 |           return () => listeners.delete(fn);
  64 |         }
  65 | 
  66 |         function notifyListeners() {
  67 |           listeners.forEach(fn => fn(currentTheme, isCampMode));
  68 |         }
  69 | 
  70 | ... (43 more lines truncated)
```

#### File: `src/components/TravelForm.astro` (tsx)
`src/components/TravelForm.astro` is a 663-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 2 class(es)/type(s), 54 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import Step2Dates from './Step2Dates.astro';`, `import Step3Travelers from './Step3Travelers.astro';`, `import Step4Accommodation from './Step4Accommodation.astro';`, `import Step5Details from './Step5Details.astro';`, `import Step6LeadCapture from './Step6LeadCapture.astro';`
- **`Destination`** (lines 9–19): exposes no methods.
- **`Props`** (lines 21–29): exposes no methods.

##### Function/Method: `src.map_cb_68` (Lines 68–93, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Map Cb 68** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `map_cb_68` (lines 68–93, CC=1) taking `none`.

```tsx
  68 |       ].map((step, i) => (
  69 |         <div class="flex flex-col items-center relative" style={{ flex: 1 }}>
  70 |           {i < 5 && (
  71 |             <div class="absolute top-4 left-1/2 w-full h-1.5 bg-gray-200 z-0" style={{ transform: 'translateX(-50%)' }}>
  72 |               <div
  73 |                 class="h-full bg-primary transition-all duration-500"
  74 |                 style={{ width: `${((i + 1) / 5) * 100}%` }}
  75 |               ></div>
  76 |             </div>
  77 |           )}
  78 |           <div
  79 |             class={`relative z-10 w-8 h-8 rounded-full flex items-center justify-center font-semibold transition-all duration-300 ${
  80 |               step.num < initialFormState.step ? 'bg-primary text-white' : step.num === initialFormState.step ? 'bg-primary text-white ring-4 ring-primary/20' : 'bg-gray-200 text-gray-400'
  81 |             }`}
  82 |           >
  83 |             {step.num < initialFormState.step ? (
  84 |               <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" aria-hidden="true">
  85 |                 <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M5 13l4 4L19 7" />
  86 |               </svg>
  87 |             ) : (
  88 |               step.num
  89 |             )}
  90 |           </div>
  91 |           <span class="text-xs text-gray-500 mt-2 text-center hidden sm:block">{step.short}</span>
  92 |         </div>
  93 |       ))}
```
##### Function/Method: `src.anon_106` (Lines 106–106, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 106** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `anon_106` (lines 106–106, CC=1) taking `none`.

```tsx
 106 |           onSelect={(slug: string) => {}}
```
##### Function/Method: `src.anon_107` (Lines 107–107, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 107** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `anon_107` (lines 107–107, CC=1) taking `none`.

```tsx
 107 |           onOtherInput={(value: string) => {}}
```
##### Function/Method: `src.anon_114` (Lines 114–114, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 114** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `anon_114` (lines 114–114, CC=1) taking `none`.

```tsx
 114 |           onChange={(value: string) => {}}
```
##### Function/Method: `src.anon_125` (Lines 125–125, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 125** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `anon_125` (lines 125–125, CC=1) taking `none`.

```tsx
 125 |           onAdultsChange={(value: number) => {}}
```
##### Function/Method: `src.anon_126` (Lines 126–126, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 126** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `anon_126` (lines 126–126, CC=1) taking `none`.

```tsx
 126 |           onChildren10to17Change={(value: number) => {}}
```
##### Function/Method: `src.anon_127` (Lines 127–127, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 127** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `anon_127` (lines 127–127, CC=1) taking `none`.

```tsx
 127 |           onChildren3to9Change={(value: number) => {}}
```
##### Function/Method: `src.anon_128` (Lines 128–128, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 128** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `anon_128` (lines 128–128, CC=1) taking `none`.

```tsx
 128 |           onChildren0to2Change={(value: number) => {}}
```
##### Function/Method: `src.anon_129` (Lines 129–129, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 129** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `anon_129` (lines 129–129, CC=1) taking `none`.

```tsx
 129 |           onCategoryToggle={(category: string) => {}}
```
##### Function/Method: `src.anon_136` (Lines 136–136, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 136** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `anon_136` (lines 136–136, CC=1) taking `none`.

```tsx
 136 |           onChange={(value: string) => {}}
```
##### Function/Method: `src.anon_143` (Lines 143–143, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 143** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `anon_143` (lines 143–143, CC=1) taking `none`.

```tsx
 143 |           onChange={(value: string) => {}}
```
##### Function/Method: `src.anon_150` (Lines 150–150, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 150** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `anon_150` (lines 150–150, CC=1) taking `none`.

```tsx
 150 |           onChange={(field: string, value: string | boolean) => {}}
```
##### Function/Method: `src.anon_151` (Lines 151–151, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 151** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `anon_151` (lines 151–151, CC=1) taking `none`.

```tsx
 151 |           onSubmit={(e: Event) => {}}
```
##### Function/Method: `src.showStep` (Lines 222–238, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Show Step** by orchestrating `document.getElementById`, `el.classList.add`, `el.classList.remove`, `steps.forEach`.
- **Signature & Contract:** Public `tsx` routine `showStep` (lines 222–238, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (el) {`; `if (index + 1 === stepNum) {`. Invokes: `document.getElementById`, `el.classList.add`, `el.classList.remove`, `steps.forEach`, `updateNavButtons`, `updateProgress`.- **Side Effects & Post-Conditions:** Persists/mutates state via `updatenavbuttons`, `updateprogress`.
```tsx
 222 |   function showStep(stepNum) {
 223 |     steps.forEach((stepId, index) => {
 224 |       const el = document.getElementById(stepId);
 225 |       if (el) {
 226 |         if (index + 1 === stepNum) {
 227 |           el.classList.remove('hidden');
 228 |           el.classList.add('form-step');
 229 |         } else {
 230 |           el.classList.add('hidden');
 231 |         }
 232 |       }
 233 |     });
 234 | 
 235 |     currentStep = stepNum;
 236 |     updateProgress();
 237 |     updateNavButtons();
 238 |   }
```
##### Function/Method: `src.forEach_cb_223` (Lines 223–233, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **For Each Cb 223** by orchestrating `document.getElementById`, `el.classList.add`, `el.classList.remove`.
- **Signature & Contract:** Public `tsx` routine `forEach_cb_223` (lines 223–233, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (el) {`; `if (index + 1 === stepNum) {`. Invokes: `document.getElementById`, `el.classList.add`, `el.classList.remove`.
```tsx
 223 |     steps.forEach((stepId, index) => {
 224 |       const el = document.getElementById(stepId);
 225 |       if (el) {
 226 |         if (index + 1 === stepNum) {
 227 |           el.classList.remove('hidden');
 228 |           el.classList.add('form-step');
 229 |         } else {
 230 |           el.classList.add('hidden');
 231 |         }
 232 |       }
 233 |     });
```
##### Function/Method: `src.updateProgress` (Lines 240–264, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Update Progress** by orchestrating `document.getElementById`, `document.querySelectorAll`.
- **Signature & Contract:** Public `tsx` routine `updateProgress` (lines 240–264, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 3 condition(s): `if (stepNum < currentStep) {`; `if (stepNum === currentStep) {`; `if (display) display.textContent = currentStep;`. Invokes: `document.getElementById`, `document.querySelectorAll`.
```tsx
 240 |   function updateProgress() {
 241 |     // Update progress circles
 242 |     document.querySelectorAll('[data-step-circle]').forEach((circle, index) => {
 243 |       const stepNum = index + 1;
 244 |       if (stepNum < currentStep) {
 245 |         circle.className = 'relative z-10 w-8 h-8 rounded-full flex items-center justify-center font-semibold transition-all duration-300 bg-primary text-white';
 246 |         circle.innerHTML = '<svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M5 13l4 4L19 7" /></svg>';
 247 |       } else if (stepNum === currentStep) {
 248 |         circle.className = 'relative z-10 w-8 h-8 rounded-full flex items-center justify-center font-semibold transition-all duration-300 bg-primary text-white ring-4 ring-primary/20';
 249 |         circle.textContent = stepNum;
 250 |       } else {
 251 |         circle.className = 'relative z-10 w-8 h-8 rounded-full flex items-center justify-center font-semibold transition-all duration-300 bg-gray-200 text-gray-400';
 252 |         circle.textContent = stepNum;
 253 |       }
 254 |     });
 255 | 
 256 |     // Update progress bar
 257 |     document.querySelectorAll('.h-1.5.bg-primary').forEach((bar, index) => {
 258 |       bar.style.width = `${((index + 1) / 5) * 100}%`;
 259 |     });
 260 | 
 261 |     // Update step display
 262 |     const display = document.getElementById('current-step-display');
 263 |     if (display) display.textContent = currentStep;
 264 |   }
```
##### Function/Method: `src.querySelectorAll_cb_242` (Lines 242–254, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Update progress circles
- **Signature & Contract:** Public `tsx` routine `querySelectorAll_cb_242` (lines 242–254, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (stepNum < currentStep) {`; `if (stepNum === currentStep) {`.
```tsx
 242 |     document.querySelectorAll('[data-step-circle]').forEach((circle, index) => {
 243 |       const stepNum = index + 1;
 244 |       if (stepNum < currentStep) {
 245 |         circle.className = 'relative z-10 w-8 h-8 rounded-full flex items-center justify-center font-semibold transition-all duration-300 bg-primary text-white';
 246 |         circle.innerHTML = '<svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M5 13l4 4L19 7" /></svg>';
 247 |       } else if (stepNum === currentStep) {
 248 |         circle.className = 'relative z-10 w-8 h-8 rounded-full flex items-center justify-center font-semibold transition-all duration-300 bg-primary text-white ring-4 ring-primary/20';
 249 |         circle.textContent = stepNum;
 250 |       } else {
 251 |         circle.className = 'relative z-10 w-8 h-8 rounded-full flex items-center justify-center font-semibold transition-all duration-300 bg-gray-200 text-gray-400';
 252 |         circle.textContent = stepNum;
 253 |       }
 254 |     });
```
##### Function/Method: `src.querySelectorAll_cb_257` (Lines 257–259, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Update progress bar
- **Signature & Contract:** Public `tsx` routine `querySelectorAll_cb_257` (lines 257–259, CC=1) taking `none`.

```tsx
 257 |     document.querySelectorAll('.h-1.5.bg-primary').forEach((bar, index) => {
 258 |       bar.style.width = `${((index + 1) / 5) * 100}%`;
 259 |     });
```
##### Function/Method: `src.updateNavButtons` (Lines 266–287, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Update Nav Buttons** by orchestrating `document.getElementById`, `goToStep`, `prevBtn.classList.toggle`, `submitForm`.
- **Signature & Contract:** Public `tsx` routine `updateNavButtons` (lines 266–287, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 4 condition(s): `if (prevBtn) {`; `if (nextBtn) {`; `if (currentStep === 6) {`; `if (validateStep(currentStep)) {`. Invokes: `document.getElementById`, `goToStep`, `prevBtn.classList.toggle`, `submitForm`, `validateStep`.
```tsx
 266 |   function updateNavButtons() {
 267 |     const prevBtn = document.getElementById('prev-btn');
 268 |     const nextBtn = document.getElementById('next-btn');
 269 | 
 270 |     if (prevBtn) {
 271 |       prevBtn.classList.toggle('hidden', currentStep === 1);
 272 |     }
 273 | 
 274 |     if (nextBtn) {
 275 |       if (currentStep === 6) {
 276 |         nextBtn.textContent = 'Submit';
 277 |         nextBtn.onclick = () => submitForm();
 278 |       } else {
 279 |         nextBtn.innerHTML = 'Next <svg class="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7" /></svg>';
 280 |         nextBtn.onclick = () => {
 281 |           if (validateStep(currentStep)) {
 282 |             goToStep(currentStep + 1);
 283 |           }
 284 |         };
 285 |       }
 286 |     }
 287 |   }
```
##### Function/Method: `src.onclick` (Lines 277–277, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Onclick** by orchestrating `submitForm`.
- **Signature & Contract:** Public `tsx` routine `onclick` (lines 277–277, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `submitForm`.
```tsx
 277 |         nextBtn.onclick = () => submitForm();
```
##### Function/Method: `src.onclick` (Lines 280–284, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Onclick** by orchestrating `goToStep`, `validateStep`.
- **Signature & Contract:** Public `tsx` routine `onclick` (lines 280–284, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (validateStep(currentStep)) {`. Invokes: `goToStep`, `validateStep`.
```tsx
 280 |         nextBtn.onclick = () => {
 281 |           if (validateStep(currentStep)) {
 282 |             goToStep(currentStep + 1);
 283 |           }
 284 |         };
```
##### Function/Method: `src.validateStep` (Lines 289–318, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Validate Step** by orchestrating `alert`, `formState.destinations.includes`, `formState.otherDestination.trim`, `validateContactForm`.
- **Signature & Contract:** Public `tsx` routine `validateStep` (lines 289–318, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 4 condition(s): `switch (step) {`; `if (formState.destinations.length === 0) {`; `if (formState.destinations.includes('other') && !formState.otherDestination.trim()) {`; `if (formState.adults < 1) {`. Invokes: `alert`, `formState.destinations.includes`, `formState.otherDestination.trim`, `validateContactForm`.
```tsx
 289 |   function validateStep(step) {
 290 |     switch (step) {
 291 |       case 1:
 292 |         if (formState.destinations.length === 0) {
 293 |           alert('Please select at least one destination');
 294 |           return false;
 295 |         }
 296 |         if (formState.destinations.includes('other') && !formState.otherDestination.trim()) {
 297 |           alert('Please specify the other destination');
 298 |           return false;
 299 |         }
 300 |         return true;
 301 |       case 2:
 302 |         return true; // Always valid, has default
 303 |       case 3:
 304 |         if (formState.adults < 1) {
 305 |           alert('At least 1 adult is required');
 306 |           return false;
 307 |         }
 308 |         return true;
 309 |       case 4:
 310 |         return true; // Always valid, has default
 311 |       case 5:
 312 |         return true; // Optional
 313 |       case 6:
 314 |         return validateContactForm();
 315 |       default:
 316 |         return true;
 317 |     }
 318 |   }
```
##### Function/Method: `src.validateContactForm` (Lines 320–332, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Validate Contact Form** by orchestrating `/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test`, `alert`, `errors.join`, `errors.push`.
- **Signature & Contract:** Public `tsx` routine `validateContactForm` (lines 320–332, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 5 condition(s): `if (!formState.fullName.trim()) errors.push('Full name is required');`; `if (!formState.email.trim() || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formState.email)) errors.push('Valid email is required`; `if (!formState.nationality) errors.push('Nationality is required');`; `if (!formState.phoneNumber.trim()) errors.push('Phone number is required');`. Invokes: `/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test`, `alert`, `errors.join`, `errors.push`, `formState.email.trim`, `formState.fullName.trim`.
```tsx
 320 |   function validateContactForm() {
 321 |     const errors = [];
 322 |     if (!formState.fullName.trim()) errors.push('Full name is required');
 323 |     if (!formState.email.trim() || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formState.email)) errors.push('Valid email is required');
 324 |     if (!formState.nationality) errors.push('Nationality is required');
 325 |     if (!formState.phoneNumber.trim()) errors.push('Phone number is required');
 326 | 
 327 |     if (errors.length > 0) {
 328 |       alert(errors.join('\n'));
 329 |       return false;
 330 |     }
 331 |     return true;
 332 |   }
```
##### Function/Method: `src.goToStep` (Lines 334–352, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Go To Step** by orchestrating `showStep`, `validateStep`, `window.ThemeManager.applyTheme`.
- **Signature & Contract:** Public `tsx` routine `goToStep` (lines 334–352, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 4 condition(s): `if (step < 1 || step > 6) return;`; `if (step > currentStep && !validateStep(currentStep)) return;`; `if (step === 1) {`; `if (window.ThemeManager) {`. Invokes: `showStep`, `validateStep`, `window.ThemeManager.applyTheme`.
```tsx
 334 |   function goToStep(step) {
 335 |     if (step < 1 || step > 6) return;
 336 |     if (step > currentStep && !validateStep(currentStep)) return;
 337 |     showStep(step);
 338 | 
 339 |     // Trigger theme change for destination selection
 340 |     if (step === 1) {
 341 |       // Reset to default theme
 342 |       if (window.ThemeManager) {
 343 |         window.ThemeManager.applyTheme({
 344 |           primary: '`{defaultTheme.primary}`',
 345 |           secondary: '`{defaultTheme.secondary}`',
 346 |           accent: '`{defaultTheme.accent}`',
 347 |           overlay: '`{defaultTheme.overlay}`',
 348 |           backgroundImage: undefined
 349 |         });
 350 |       }
 351 |     }
 352 |   }
```
##### Function/Method: `src.submitForm` (Lines 354–407, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Submit Form** by orchestrating `JSON.stringify`, `document.getElementById`, `fetch`, `formData.append`.
- **Signature & Contract:** Public `tsx` routine `submitForm` (lines 354–407, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 4 condition(s): `if (!validateStep(6)) return;`; `if (submitBtn) {`; `if (result.success) {`; `if (submitBtn) {`. Invokes: `JSON.stringify`, `document.getElementById`, `fetch`, `formData.append`, `formState.adults.toString`, `formState.children0to2.toString`.- **Error Handling:** Handles errors/exceptions via: `throw new Error(result.message || 'Submission failed');`.- **Side Effects & Post-Conditions:** Calls external apis via `fetch`.
```tsx
 354 |   function submitForm() {
 355 |     if (!validateStep(6)) return;
 356 | 
 357 |     const submitBtn = document.getElementById('next-btn');
 358 |     if (submitBtn) {
 359 |       submitBtn.disabled = true;
 360 |       submitBtn.innerHTML = '<svg class="animate-spin -ml-1 mr-3 h-5 w-5 text-white inline" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4" /><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" /></svg> Submitting...';
 361 |     }
 362 | 
 363 |     // Prepare form data for submission (provider-agnostic)
 364 |     const formData = new FormData();
 365 |     // Honeypot for bot protection
 366 |     formData.append('_gotcha', '');
 367 |     formData.append('destinations', JSON.stringify(formState.destinations));
 368 |     formData.append('otherDestination', formState.otherDestination);
 369 |     formData.append('travelDates', formState.travelDates);
 370 |     formData.append('adults', formState.adults.toString());
 371 |     formData.append('children10to17', formState.children10to17.toString());
 372 |     formData.append('children3to9', formState.children3to9.toString());
 373 |     formData.append('children0to2', formState.children0to2.toString());
 374 |     formData.append('travelCategories', JSON.stringify(formState.travelCategories));
 375 |     formData.append('accommodation', formState.accommodation);
 376 |     formData.append('specialDetails', formState.specialDetails);
 377 |     formData.append('fullName', formState.fullName);
 378 |     formData.append('email', formState.email);
 379 |     formData.append('nationality', formState.nationality);
 380 |     formData.append('phoneCountryCode', formState.phoneCountryCode);
 381 |     formData.append('phoneNumber', formState.phoneNumber);
 382 |     formData.append('whatsapp', formState.whatsapp.toString());
 383 |     formData.append('imessage', formState.imessage.toString());
 384 |     formData.append('newsletter', formState.newsletter.toString());
 385 | 
 386 |     // Submit to our server-side endpoint which uses provider-agnostic layer
 387 |     fetch(window.location.pathname, {
 388 |       method: 'POST',
 389 |       body: formData,
 390 |       headers: { 'Accept': 'application/json' },
 391 |     })
 392 |     .then(response => response.json())
 393 |     .then(result => {
 394 |       if (result.success) {
 395 |         showSuccess();
 396 |       } else {
 397 |         throw new Error(result.message || 'Submission failed');
 398 |       }
 399 | ... (9 more lines truncated)
```
##### Function/Method: `src.response` (Lines 392–392, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Response** by orchestrating `response.json`.
- **Signature & Contract:** Public `tsx` routine `response` (lines 392–392, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `response.json`.
```tsx
 392 |     .then(response => response.json())
```
##### Function/Method: `src.result` (Lines 393–399, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Result** by orchestrating `showSuccess`.
- **Signature & Contract:** Public `tsx` routine `result` (lines 393–399, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (result.success) {`. Invokes: `showSuccess`.- **Error Handling:** Handles errors/exceptions via: `throw new Error(result.message || 'Submission failed');`.
```tsx
 393 |     .then(result => {
 394 |       if (result.success) {
 395 |         showSuccess();
 396 |       } else {
 397 |         throw new Error(result.message || 'Submission failed');
 398 |       }
 399 |     })
```
##### Function/Method: `src.fetch_cb_400` (Lines 400–406, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Fetch Cb 400** by orchestrating `showError`.
- **Signature & Contract:** Public `tsx` routine `fetch_cb_400` (lines 400–406, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (submitBtn) {`. Invokes: `showError`.
```tsx
 400 |     .catch((err) => {
 401 |       showError(err.message || 'Failed to submit. Please try again.');
 402 |       if (submitBtn) {
 403 |         submitBtn.disabled = false;
 404 |         submitBtn.innerHTML = 'Submit & Get Your Custom Quote';
 405 |       }
 406 |     });
```
##### Function/Method: `src.showSuccess` (Lines 409–424, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Show Success** by orchestrating `document.getElementById`.
- **Signature & Contract:** Public `tsx` routine `showSuccess` (lines 409–424, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (step6) {`. Invokes: `document.getElementById`.
```tsx
 409 |   function showSuccess() {
 410 |     const step6 = document.getElementById('step6');
 411 |     if (step6) {
 412 |       step6.innerHTML = `
 413 |         <div class="bg-green-50 border border-green-200 rounded-2xl p-8 text-center" role="alert">
 414 |           <svg class="w-16 h-16 text-green-600 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
 415 |             <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
 416 |           </svg>
 417 |           <h3 class="font-heading text-3xl font-bold text-green-800 mb-3">Thank You!</h3>
 418 |           <p class="text-green-700 text-lg mb-6">Your travel inquiry has been submitted successfully.</p>
 419 |           <p class="text-green-600">Our travel experts will contact you within 24 hours to craft your perfect journey.</p>
 420 |           <button onclick="resetForm()" class="btn-primary mt-6 px-8 py-3 rounded-xl font-medium">Plan Another Trip</button>
 421 |         </div>
 422 |       `;
 423 |     }
 424 |   }
```
##### Function/Method: `src.showError` (Lines 426–439, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Show Error** by orchestrating `document.createElement`, `document.getElementById`, `errorDiv.setAttribute`, `form.insertBefore`.
- **Signature & Contract:** Public `tsx` routine `showError` (lines 426–439, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (step6) {`; `if (form) {`. Invokes: `document.createElement`, `document.getElementById`, `errorDiv.setAttribute`, `form.insertBefore`, `step6.querySelector`.- **Side Effects & Post-Conditions:** Persists/mutates state via `document.createelement`, `form.insertbefore`.
```tsx
 426 |   function showError(message) {
 427 |     const step6 = document.getElementById('step6');
 428 |     if (step6) {
 429 |       const errorDiv = document.createElement('div');
 430 |       errorDiv.className = 'bg-red-50 border border-red-200 rounded-2xl p-4 text-red-700 text-center mb-6';
 431 |       errorDiv.setAttribute('role', 'alert');
 432 |       errorDiv.textContent = message;
 433 | 
 434 |       const form = step6.querySelector('form');
 435 |       if (form) {
 436 |         form.insertBefore(errorDiv, form.firstChild);
 437 |       }
 438 |     }
 439 |   }
```
##### Function/Method: `src.resetForm` (Lines 441–483, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Reset Form** by orchestrating `Object.assign`, `card.classList.add`, `card.classList.remove`, `card.querySelector`.
- **Signature & Contract:** Public `tsx` routine `resetForm` (lines 441–483, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if (input.type === 'checkbox' || input.type === 'radio') {`; `if (checkmark) checkmark.remove();`. Invokes: `Object.assign`, `card.classList.add`, `card.classList.remove`, `card.querySelector`, `checkmark.remove`, `document.querySelectorAll`.
```tsx
 441 |   function resetForm() {
 442 |     Object.assign(formState, {
 443 |       step: 1,
 444 |       destinations: [],
 445 |       otherDestination: '',
 446 |       travelDates: 'open',
 447 |       adults: 2,
 448 |       children10to17: 0,
 449 |       children3to9: 0,
 450 |       children0to2: 0,
 451 |       travelCategories: [],
 452 |       accommodation: 'comfort',
 453 |       specialDetails: '',
 454 |       fullName: '',
 455 |       email: '',
 456 |       nationality: '',
 457 |       phoneCountryCode: '+91',
 458 |       phoneNumber: '',
 459 |       whatsapp: true,
 460 |       imessage: false,
 461 |       newsletter: true,
 462 |     });
 463 | 
 464 |     // Reset UI
 465 |     showStep(1);
 466 | 
 467 |     // Reset all form inputs
 468 |     document.querySelectorAll('input, select, textarea').forEach(input => {
 469 |       if (input.type === 'checkbox' || input.type === 'radio') {
 470 |         input.checked = input.defaultChecked;
 471 |       } else {
 472 |         input.value = input.defaultValue;
 473 |       }
 474 |     });
 475 | 
 476 |     // Reset destination cards
 477 |     document.querySelectorAll('[data-destination]').forEach(card => {
 478 |       card.classList.remove('border-primary', 'ring-2', 'ring-primary', 'bg-primary/10');
 479 |       card.classList.add('border-gray-200');
 480 |       const checkmark = card.querySelector('.absolute.top-3.right-3');
 481 |       if (checkmark) checkmark.remove();
 482 |     });
 483 |   }
```
##### Function/Method: `src.input` (Lines 468–474, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Reset all form inputs
- **Signature & Contract:** Public `tsx` routine `input` (lines 468–474, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (input.type === 'checkbox' || input.type === 'radio') {`.
```tsx
 468 |     document.querySelectorAll('input, select, textarea').forEach(input => {
 469 |       if (input.type === 'checkbox' || input.type === 'radio') {
 470 |         input.checked = input.defaultChecked;
 471 |       } else {
 472 |         input.value = input.defaultValue;
 473 |       }
 474 |     });
```
##### Function/Method: `src.card` (Lines 477–482, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Reset destination cards
- **Signature & Contract:** Public `tsx` routine `card` (lines 477–482, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (checkmark) checkmark.remove();`. Invokes: `card.classList.add`, `card.classList.remove`, `card.querySelector`, `checkmark.remove`.
```tsx
 477 |     document.querySelectorAll('[data-destination]').forEach(card => {
 478 |       card.classList.remove('border-primary', 'ring-2', 'ring-primary', 'bg-primary/10');
 479 |       card.classList.add('border-gray-200');
 480 |       const checkmark = card.querySelector('.absolute.top-3.right-3');
 481 |       if (checkmark) checkmark.remove();
 482 |     });
```
##### Function/Method: `src.addEventListener_cb_486` (Lines 486–618, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Event listeners for form inputs
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_486` (lines 486–618, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 14 condition(s): `if (formState.destinations.includes(destination)) {`; `if (card) {`; `if (checkmark) checkmark.remove();`; `if (card) {`. Invokes: `['whatsapp', 'imessage', 'newsletter'].forEach`, `btn.addEventListener`, `btn.textContent.trim`, `card.appendChild`, `card.classList.add`, `card.classList.remove`.- **Side Effects & Post-Conditions:** Persists/mutates state via `document.createelement`, `updatenavbuttons`.
```tsx
 486 |   document.addEventListener('DOMContentLoaded', () => {
 487 |     // Destination selection
 488 |     document.addEventListener('destination-select', (e: CustomEvent) => {
 489 |       const destination = e.detail.destination;
 490 |       const card = document.querySelector(`[data-destination="${destination}"]`);
 491 | 
 492 |       if (formState.destinations.includes(destination)) {
 493 |         formState.destinations = formState.destinations.filter(d => d !== destination);
 494 |         if (card) {
 495 |           card.classList.remove('border-primary', 'ring-2', 'ring-primary', 'bg-primary/10');
 496 |           card.classList.add('border-gray-200');
 497 |           const checkmark = card.querySelector('.absolute.top-3.right-3');
 498 |           if (checkmark) checkmark.remove();
 499 |         }
 500 |       } else {
 501 |         formState.destinations.push(destination);
 502 |         if (card) {
 503 |           card.classList.remove('border-gray-200');
 504 |           card.classList.add('border-primary', 'ring-2', 'ring-primary', 'bg-primary/10');
 505 |           if (!card.querySelector('.absolute.top-3.right-3')) {
 506 |             const checkDiv = document.createElement('div');
 507 |             checkDiv.className = 'absolute top-3 right-3 w-6 h-6 bg-primary rounded-full flex items-center justify-center';
 508 |             checkDiv.innerHTML = '<svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M5 13l4 4L19 7" /></svg>';
 509 |             card.appendChild(checkDiv);
 510 |           }
 511 |         }
 512 | 
 513 |         // Trigger theme change for selected destination
 514 |         if (destination !== 'other' && window.ThemeManager) {
 515 |           const dest = `{JSON.stringify(destinations.find(d => d.slug === destination) || {})}`;
 516 |           if (dest && dest.backgroundImage) {
 517 |             window.ThemeManager.applyTheme(dest.theme, false);
 518 |           }
 519 |         }
 520 |       }
 521 | 
 522 |       // Update other input visibility
 523 |       const otherInput = document.querySelector('[role="group"][aria-label="Other destination input"]');
 524 |       if (otherInput) {
 525 |         otherInput.classList.toggle('hidden', !formState.destinations.includes('other'));
 526 |       }
 527 | 
 528 |       updateNavButtons();
 529 |     });
 530 | 
 531 | ... (88 more lines truncated)
```
##### Function/Method: `src.addEventListener_cb_488` (Lines 488–529, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Destination selection
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_488` (lines 488–529, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 8 condition(s): `if (formState.destinations.includes(destination)) {`; `if (card) {`; `if (checkmark) checkmark.remove();`; `if (card) {`. Invokes: `card.appendChild`, `card.classList.add`, `card.classList.remove`, `card.querySelector`, `checkmark.remove`, `document.createElement`.- **Side Effects & Post-Conditions:** Persists/mutates state via `document.createelement`, `updatenavbuttons`.
```tsx
 488 |     document.addEventListener('destination-select', (e: CustomEvent) => {
 489 |       const destination = e.detail.destination;
 490 |       const card = document.querySelector(`[data-destination="${destination}"]`);
 491 | 
 492 |       if (formState.destinations.includes(destination)) {
 493 |         formState.destinations = formState.destinations.filter(d => d !== destination);
 494 |         if (card) {
 495 |           card.classList.remove('border-primary', 'ring-2', 'ring-primary', 'bg-primary/10');
 496 |           card.classList.add('border-gray-200');
 497 |           const checkmark = card.querySelector('.absolute.top-3.right-3');
 498 |           if (checkmark) checkmark.remove();
 499 |         }
 500 |       } else {
 501 |         formState.destinations.push(destination);
 502 |         if (card) {
 503 |           card.classList.remove('border-gray-200');
 504 |           card.classList.add('border-primary', 'ring-2', 'ring-primary', 'bg-primary/10');
 505 |           if (!card.querySelector('.absolute.top-3.right-3')) {
 506 |             const checkDiv = document.createElement('div');
 507 |             checkDiv.className = 'absolute top-3 right-3 w-6 h-6 bg-primary rounded-full flex items-center justify-center';
 508 |             checkDiv.innerHTML = '<svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M5 13l4 4L19 7" /></svg>';
 509 |             card.appendChild(checkDiv);
 510 |           }
 511 |         }
 512 | 
 513 |         // Trigger theme change for selected destination
 514 |         if (destination !== 'other' && window.ThemeManager) {
 515 |           const dest = `{JSON.stringify(destinations.find(d => d.slug === destination) || {})}`;
 516 |           if (dest && dest.backgroundImage) {
 517 |             window.ThemeManager.applyTheme(dest.theme, false);
 518 |           }
 519 |         }
 520 |       }
 521 | 
 522 |       // Update other input visibility
 523 |       const otherInput = document.querySelector('[role="group"][aria-label="Other destination input"]');
 524 |       if (otherInput) {
 525 |         otherInput.classList.toggle('hidden', !formState.destinations.includes('other'));
 526 |       }
 527 | 
 528 |       updateNavButtons();
 529 |     });
```
##### Function/Method: `src.d` (Lines 493–493, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **D** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `d` (lines 493–493, CC=1) taking `none`.

```tsx
 493 |         formState.destinations = formState.destinations.filter(d => d !== destination);
```
##### Function/Method: `src.addEventListener_cb_534` (Lines 534–536, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 534** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_534` (lines 534–536, CC=1) taking `none`.

```tsx
 534 |       otherInput.addEventListener('input', (e) => {
 535 |         formState.otherDestination = e.target.value;
 536 |       });
```
##### Function/Method: `src.input` (Lines 540–544, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Travel dates
- **Signature & Contract:** Public `tsx` routine `input` (lines 540–544, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `input.addEventListener`.
```tsx
 540 |     document.querySelectorAll('input[name="travelDates"]').forEach(input => {
 541 |       input.addEventListener('change', (e) => {
 542 |         formState.travelDates = e.target.value;
 543 |       });
 544 |     });
```
##### Function/Method: `src.addEventListener_cb_541` (Lines 541–543, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 541** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_541` (lines 541–543, CC=1) taking `none`.

```tsx
 541 |       input.addEventListener('change', (e) => {
 542 |         formState.travelDates = e.target.value;
 543 |       });
```
##### Function/Method: `src.btn` (Lines 548–552, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Btn** by orchestrating `btn.addEventListener`.
- **Signature & Contract:** Public `tsx` routine `btn` (lines 548–552, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `btn.addEventListener`.
```tsx
 548 |     counterButtons.forEach(btn => {
 549 |       btn.addEventListener('click', () => {
 550 |         // Handled by inline onclick
 551 |       });
 552 |     });
```
##### Function/Method: `src.addEventListener_cb_549` (Lines 549–551, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 549** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_549` (lines 549–551, CC=1) taking `none`.

```tsx
 549 |       btn.addEventListener('click', () => {
 550 |         // Handled by inline onclick
 551 |       });
```
##### Function/Method: `src.input` (Lines 555–564, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Travel categories
- **Signature & Contract:** Public `tsx` routine `input` (lines 555–564, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (target.checked) {`. Invokes: `formState.travelCategories.filter`, `formState.travelCategories.push`, `input.addEventListener`.
```tsx
 555 |     document.querySelectorAll('input[name="travelCategory"]').forEach(input => {
 556 |       input.addEventListener('change', (e) => {
 557 |         const target = e.target as HTMLInputElement;
 558 |         if (target.checked) {
 559 |           formState.travelCategories.push(target.value);
 560 |         } else {
 561 |           formState.travelCategories = formState.travelCategories.filter(c => c !== target.value);
 562 |         }
 563 |       });
 564 |     });
```
##### Function/Method: `src.addEventListener_cb_556` (Lines 556–563, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 556** by orchestrating `formState.travelCategories.filter`, `formState.travelCategories.push`.
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_556` (lines 556–563, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (target.checked) {`. Invokes: `formState.travelCategories.filter`, `formState.travelCategories.push`.
```tsx
 556 |       input.addEventListener('change', (e) => {
 557 |         const target = e.target as HTMLInputElement;
 558 |         if (target.checked) {
 559 |           formState.travelCategories.push(target.value);
 560 |         } else {
 561 |           formState.travelCategories = formState.travelCategories.filter(c => c !== target.value);
 562 |         }
 563 |       });
```
##### Function/Method: `src.c` (Lines 561–561, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **C** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `c` (lines 561–561, CC=1) taking `none`.

```tsx
 561 |           formState.travelCategories = formState.travelCategories.filter(c => c !== target.value);
```
##### Function/Method: `src.input` (Lines 567–571, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Accommodation
- **Signature & Contract:** Public `tsx` routine `input` (lines 567–571, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `input.addEventListener`.
```tsx
 567 |     document.querySelectorAll('input[name="accommodation"]').forEach(input => {
 568 |       input.addEventListener('change', (e) => {
 569 |         formState.accommodation = e.target.value;
 570 |       });
 571 |     });
```
##### Function/Method: `src.addEventListener_cb_568` (Lines 568–570, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 568** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_568` (lines 568–570, CC=1) taking `none`.

```tsx
 568 |       input.addEventListener('change', (e) => {
 569 |         formState.accommodation = e.target.value;
 570 |       });
```
##### Function/Method: `src.addEventListener_cb_576` (Lines 576–578, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 576** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_576` (lines 576–578, CC=1) taking `none`.

```tsx
 576 |       specialDetails.addEventListener('input', (e) => {
 577 |         formState.specialDetails = e.target.value;
 578 |       });
```
##### Function/Method: `src.field` (Lines 583–593, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Field** by orchestrating `document.getElementById`, `document.querySelector`, `input.addEventListener`.
- **Signature & Contract:** Public `tsx` routine `field` (lines 583–593, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (input) {`. Invokes: `document.getElementById`, `document.querySelector`, `input.addEventListener`.
```tsx
 583 |     contactFields.forEach(field => {
 584 |       const input = document.getElementById(field) || document.querySelector(`[name="${field}"]`);
 585 |       if (input) {
 586 |         input.addEventListener('input', (e) => {
 587 |           formState[field] = e.target.value;
 588 |         });
 589 |         input.addEventListener('change', (e) => {
 590 |           formState[field] = e.target.value;
 591 |         });
 592 |       }
 593 |     });
```
##### Function/Method: `src.addEventListener_cb_586` (Lines 586–588, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 586** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_586` (lines 586–588, CC=1) taking `none`.

```tsx
 586 |         input.addEventListener('input', (e) => {
 587 |           formState[field] = e.target.value;
 588 |         });
```
##### Function/Method: `src.addEventListener_cb_589` (Lines 589–591, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 589** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_589` (lines 589–591, CC=1) taking `none`.

```tsx
 589 |         input.addEventListener('change', (e) => {
 590 |           formState[field] = e.target.value;
 591 |         });
```
##### Function/Method: `src.field` (Lines 596–603, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Checkboxes
- **Signature & Contract:** Public `tsx` routine `field` (lines 596–603, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (input) {`. Invokes: `document.querySelector`, `input.addEventListener`.
```tsx
 596 |     ['whatsapp', 'imessage', 'newsletter'].forEach(field => {
 597 |       const input = document.querySelector(`[name="${field}"]`);
 598 |       if (input) {
 599 |         input.addEventListener('change', (e) => {
 600 |           formState[field] = e.target.checked;
 601 |         });
 602 |       }
 603 |     });
```
##### Function/Method: `src.addEventListener_cb_599` (Lines 599–601, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 599** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_599` (lines 599–601, CC=1) taking `none`.

```tsx
 599 |         input.addEventListener('change', (e) => {
 600 |           formState[field] = e.target.checked;
 601 |         });
```
##### Function/Method: `src.btn` (Lines 606–614, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Quick suggestion buttons
- **Signature & Contract:** Public `tsx` routine `btn` (lines 606–614, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (specialDetails) {`. Invokes: `btn.addEventListener`, `btn.textContent.trim`.
```tsx
 606 |     document.querySelectorAll('#step5 button[onclick]').forEach(btn => {
 607 |       btn.addEventListener('click', () => {
 608 |         const text = btn.textContent.trim();
 609 |         if (specialDetails) {
 610 |           specialDetails.value += (specialDetails.value ? ', ' : '') + text;
 611 |           formState.specialDetails = specialDetails.value;
 612 |         }
 613 |       });
 614 |     });
```
##### Function/Method: `src.addEventListener_cb_607` (Lines 607–613, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 607** by orchestrating `btn.textContent.trim`.
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_607` (lines 607–613, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (specialDetails) {`. Invokes: `btn.textContent.trim`.
```tsx
 607 |       btn.addEventListener('click', () => {
 608 |         const text = btn.textContent.trim();
 609 |         if (specialDetails) {
 610 |           specialDetails.value += (specialDetails.value ? ', ' : '') + text;
 611 |           formState.specialDetails = specialDetails.value;
 612 |         }
 613 |       });
```

#### File: `src/data/camps/goa-beach-camp.json` (json)
`src/data/camps/goa-beach-camp.json` is a 17-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
siteName = Goa Beach Camp
slug = goa-beach-camp
date = 2025-07-20
location = Palolem Beach, South Goa, India
capacity = 25
booked = 8
isActive = True
backgroundImage = /assets/camps/goa-camp.svg
theme.primary = #0891b2
theme.secondary = #0e7490
theme.accent = #f59e0b
theme.overlay = rgba(8, 145, 178, 0.6)
description = Join us for a tropical beach camping experience in Goa. Wake up to the sound of waves, enjoy beach bonfires, water sport
```
#### File: `src/data/camps/himalayan-adventure.json` (json)
`src/data/camps/himalayan-adventure.json` is a 17-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
siteName = Himalayan Adventure Camp
slug = himalayan-adventure
date = 2025-06-15
location = Manali, Himachal Pradesh, India
capacity = 30
booked = 12
isActive = True
backgroundImage = /assets/camps/himalayan-camp.svg
theme.primary = #7c3aed
theme.secondary = #5b21b6
theme.accent = #f59e0b
theme.overlay = rgba(124, 58, 237, 0.6)
description = Experience the majestic Himalayas in this 7-day adventure camp. Trek through pristine valleys, camp under star-filled sk
```
#### File: `src/data/config/footer.json` (json)
`src/data/config/footer.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
companyName = Route26Holidays
address = 123 Travel Street, Adventure City, AC 12345
phone = +91 98765 43210
email = hello@route26holidays.com
socialLinks = [5 items]
```
#### File: `src/data/config/form.json` (json)
`src/data/config/form.json` is a 9-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
step1Title = Where do you want to go?
step1Subtitle = Select your dream destinations
step2Title = When do you want to travel?
step3Title = Who's traveling?
step4Title = Where would you like to stay?
step5Title = Special touches?
step6Title = Let's get in touch
```
#### File: `src/data/config/general.json` (json)
`src/data/config/general.json` is a 11-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
siteTitle = Route26Holidays
tagline = Crafting Journeys, Creating Memories
defaultBackground = /assets/hero-default.svg
defaultTheme.primary = #0c93e7
defaultTheme.secondary = #064f84
defaultTheme.accent = #f59e0b
defaultTheme.overlay = rgba(0,0,0,0.5)
```
#### File: `src/data/config/navigation.json` (json)
`src/data/config/navigation.json` is a 9-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
navItems = [5 items]
```
#### File: `src/data/destinations/bali.json` (json)
`src/data/destinations/bali.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = Bali
slug = bali
order = 2
backgroundImage = /assets/destinations/bali.svg
theme.primary = #059669
theme.secondary = #047857
theme.accent = #f59e0b
theme.overlay = rgba(5, 150, 105, 0.6)
description = Bali, Indonesia's famed 'Island of the Gods', is known for its forested volcanic mountains, iconic rice paddies, beaches
```
#### File: `src/data/destinations/bangkok.json` (json)
`src/data/destinations/bangkok.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = Bangkok
slug = bangkok
order = 1
backgroundImage = /assets/destinations/bangkok.svg
theme.primary = #e85d04
theme.secondary = #9a3412
theme.accent = #fbbf24
theme.overlay = rgba(140, 52, 18, 0.6)
description = Bangkok, Thailand's capital, is a large city known for ornate shrines and vibrant street life. The boat-filled Chao Phra
```
#### File: `src/data/destinations/cambodia.json` (json)
`src/data/destinations/cambodia.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = Cambodia
slug = cambodia
order = 13
backgroundImage = /assets/destinations/cambodia.svg
theme.primary = #7c2d12
theme.secondary = #431407
theme.accent = #fbbf24
theme.overlay = rgba(124, 45, 18, 0.6)
description = Cambodia, officially the Kingdom of Cambodia, is a country located in the southern portion of the Indochinese Peninsula 
```
#### File: `src/data/destinations/china.json` (json)
`src/data/destinations/china.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = China
slug = china
order = 3
backgroundImage = /assets/destinations/china.svg
theme.primary = #dc2626
theme.secondary = #991b1b
theme.accent = #fbbf24
theme.overlay = rgba(220, 38, 38, 0.6)
description = China, officially the People's Republic of China, is a country in East Asia. It is the world's most populous country wit
```
#### File: `src/data/destinations/dubai.json` (json)
`src/data/destinations/dubai.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = Dubai
slug = dubai
order = 6
backgroundImage = /assets/destinations/dubai.svg
theme.primary = #f59e0b
theme.secondary = #b45309
theme.accent = #ffffff
theme.overlay = rgba(245, 158, 11, 0.5)
description = Dubai is a city and emirate in the United Arab Emirates known for luxury shopping, ultramodern architecture, and a livel
```
#### File: `src/data/destinations/england.json` (json)
`src/data/destinations/england.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = England
slug = england
order = 14
backgroundImage = /assets/destinations/england.svg
theme.primary = #1e3a8a
theme.secondary = #1e40af
theme.accent = #fbbf24
theme.overlay = rgba(30, 58, 138, 0.6)
description = England, birthplace of Shakespeare and The Beatles, is a country in the British Isles bordering Scotland and Wales. The 
```
#### File: `src/data/destinations/jeddah.json` (json)
`src/data/destinations/jeddah.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = Jeddah
slug = jeddah
order = 9
backgroundImage = /assets/destinations/jeddah.svg
theme.primary = #0891b2
theme.secondary = #0e7490
theme.accent = #f59e0b
theme.overlay = rgba(8, 145, 178, 0.6)
description = Jeddah, a Saudi Arabian port city on the Red Sea, is a modern commercial hub and gateway for pilgrimages to the Islamic 
```
#### File: `src/data/destinations/krabi.json` (json)
`src/data/destinations/krabi.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = Krabi
slug = krabi
order = 5
backgroundImage = /assets/destinations/krabi.svg
theme.primary = #0d9488
theme.secondary = #0f766e
theme.accent = #f59e0b
theme.overlay = rgba(13, 148, 136, 0.6)
description = Krabi, on southern Thailand's west coast, is a province characterized by craggy, sheer limestone cliffs, dense mangrove 
```
#### File: `src/data/destinations/malaysia.json` (json)
`src/data/destinations/malaysia.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = Malaysia
slug = malaysia
order = 8
backgroundImage = /assets/destinations/malaysia.svg
theme.primary = #7c2d12
theme.secondary = #431407
theme.accent = #fbbf24
theme.overlay = rgba(124, 45, 18, 0.6)
description = Malaysia is a Southeast Asian country occupying parts of the Malay Peninsula and the island of Borneo. It's known for it
```
#### File: `src/data/destinations/maldives.json` (json)
`src/data/destinations/maldives.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = Maldives
slug = maldives
order = 11
backgroundImage = /assets/destinations/maldives.svg
theme.primary = #0e7490
theme.secondary = #155e75
theme.accent = #fbbf24
theme.overlay = rgba(14, 116, 144, 0.6)
description = The Maldives, officially the Republic of Maldives, is a small island nation in South Asia, situated in the Arabian Sea o
```
#### File: `src/data/destinations/phuket.json` (json)
`src/data/destinations/phuket.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = Phuket
slug = phuket
order = 4
backgroundImage = /assets/destinations/phuket.svg
theme.primary = #0891b2
theme.secondary = #0e7490
theme.accent = #fbbf24
theme.overlay = rgba(8, 145, 178, 0.6)
description = Phuket, a rainforested, mountainous island in the Andaman Sea, has some of Thailand's most popular beaches, mostly situa
```
#### File: `src/data/destinations/singapore.json` (json)
`src/data/destinations/singapore.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = Singapore
slug = singapore
order = 7
backgroundImage = /assets/destinations/singapore.svg
theme.primary = #be123c
theme.secondary = #9f1239
theme.accent = #fbbf24
theme.overlay = rgba(190, 18, 60, 0.6)
description = Singapore, an island city-state off southern Malaysia, is a global financial center with a tropical climate and multicul
```
#### File: `src/data/destinations/sri-lanka.json` (json)
`src/data/destinations/sri-lanka.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = Sri Lanka
slug = sri-lanka
order = 12
backgroundImage = /assets/destinations/sri-lanka.svg
theme.primary = #92400e
theme.secondary = #78350f
theme.accent = #fbbf24
theme.overlay = rgba(146, 64, 14, 0.6)
description = Sri Lanka, officially the Democratic Socialist Republic of Sri Lanka, is an island country in South Asia. It's known for
```
#### File: `src/data/destinations/vietnam.json` (json)
`src/data/destinations/vietnam.json` is a 13-line `json` file belonging to module `src`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = Vietnam
slug = vietnam
order = 10
backgroundImage = /assets/destinations/vietnam.svg
theme.primary = #dc2626
theme.secondary = #991b1b
theme.accent = #fbbf24
theme.overlay = rgba(220, 38, 38, 0.6)
description = Vietnam is a Southeast Asian country known for its beaches, rivers, Buddhist pagodas, and bustling cities. Hanoi, the ca
```
#### File: `src/layouts/Layout.astro` (tsx)
`src/layouts/Layout.astro` is a 335-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 1 class(es)/type(s), 1 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import type { AstroProps } from 'astro';`
- **`Props`** (lines 5–16 extending `AstroProps`): exposes no methods.

##### Function/Method: `src.addEventListener_cb_316` (Lines 316–320, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 316** by orchestrating `menuBtn.getAttribute`, `menuBtn.setAttribute`, `mobileMenu.classList.toggle`.
- **Signature & Contract:** Public `tsx` routine `addEventListener_cb_316` (lines 316–320, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `menuBtn.getAttribute`, `menuBtn.setAttribute`, `mobileMenu.classList.toggle`.
```tsx
 316 |         menuBtn.addEventListener('click', () => {
 317 |           const isExpanded = menuBtn.getAttribute('aria-expanded') === 'true';
 318 |           menuBtn.setAttribute('aria-expanded', !isExpanded);
 319 |           mobileMenu.classList.toggle('hidden');
 320 |         });
```

#### File: `src/lib/form-providers.ts` (typescript)
`src/lib/form-providers.ts` is a 399-line `typescript` file belonging to module `src`. It uses Astro, React/Next.js and fulfills the architectural role(s) of Service_Layer. It defines 3 class(es)/type(s), 32 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- **`FormEndpoint`** (lines 9–18): exposes no methods.
- **`FormConfig`** (lines 20–34): exposes no methods.
- **`UseFormSubmitResult`** (lines 336–341): exposes no methods.

##### Function/Method: `src.createFormspreeConfig` (Lines 42–66, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Formspree Free Tier: 50 submissions/mo per form endpoint. Strategy: create multiple Formspree forms (free) and round-robin.
- **Signature & Contract:** Public `typescript` routine `createFormspreeConfig` (lines 42–66, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `endpoints.slice`, `formIds.map`.
```typescript
  42 | export function createFormspreeConfig(formIds: string[]): FormConfig {
  43 |   const endpoints: FormEndpoint[] = formIds.map(id => ({
  44 |     provider: 'formspree',
  45 |     endpoint: `https://formspree.io/f/${id}`,
  46 |     method: 'POST',
  47 |     headers: { 'Accept': 'application/json' },
  48 |     // Formspree expects standard field names; map if your UI uses different ones
  49 |     fieldMap: {
  50 |       fullName: 'name',
  51 |       email: 'email',
  52 |       phoneNumber: 'phone',
  53 |       message: 'message',
  54 |     },
  55 |   }));
  56 | 
  57 |   return {
  58 |     primary: endpoints[0],
  59 |     fallbacks: endpoints.slice(1),
  60 |     roundRobin: true,
  61 |     maxRetries: 2,
  62 |     retryDelayMs: 1000,
  63 |     honeypotField: '_gotcha', // Formspree's built-in honeypot
  64 |     requiredFields: ['fullName', 'email', 'message'],
  65 |   };
  66 | }
```
##### Function/Method: `src.id` (Lines 43–55, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Id** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `id` (lines 43–55, CC=1) taking `none`.

```typescript
  43 |   const endpoints: FormEndpoint[] = formIds.map(id => ({
  44 |     provider: 'formspree',
  45 |     endpoint: `https://formspree.io/f/${id}`,
  46 |     method: 'POST',
  47 |     headers: { 'Accept': 'application/json' },
  48 |     // Formspree expects standard field names; map if your UI uses different ones
  49 |     fieldMap: {
  50 |       fullName: 'name',
  51 |       email: 'email',
  52 |       phoneNumber: 'phone',
  53 |       message: 'message',
  54 |     },
  55 |   }));
```
##### Function/Method: `src.createNetlifyConfig` (Lines 72–90, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Netlify Forms: unlimited on free tier (but only on Netlify hosting). Uses the `form-name` hidden field.
- **Signature & Contract:** Public `typescript` routine `createNetlifyConfig` (lines 72–90, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `data.forEach`, `fd.append`.
```typescript
  72 | export function createNetlifyConfig(formName: string): FormConfig {
  73 |   return {
  74 |     primary: {
  75 |       provider: 'netlify',
  76 |       endpoint: '/', // Netlify intercepts POST to site root
  77 |       method: 'POST',
  78 |       headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
  79 |       transform: (data) => {
  80 |         const fd = new FormData();
  81 |         fd.append('form-name', formName);
  82 |         data.forEach((value, key) => fd.append(key, value as string));
  83 |         return fd;
  84 |       },
  85 |     },
  86 |     fallbacks: [],
  87 |     honeypotField: 'bot-field', // Netlify's honeypot
  88 |     requiredFields: ['fullName', 'email', 'message'],
  89 |   };
  90 | }
```
##### Function/Method: `src.transform` (Lines 79–84, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Transform** by orchestrating `data.forEach`, `fd.append`.
- **Signature & Contract:** Public `typescript` routine `transform` (lines 79–84, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `data.forEach`, `fd.append`.
```typescript
  79 |       transform: (data) => {
  80 |         const fd = new FormData();
  81 |         fd.append('form-name', formName);
  82 |         data.forEach((value, key) => fd.append(key, value as string));
  83 |         return fd;
  84 |       },
```
##### Function/Method: `src.forEach_cb_82` (Lines 82–82, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **For Each Cb 82** by orchestrating `fd.append`.
- **Signature & Contract:** Public `typescript` routine `forEach_cb_82` (lines 82–82, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `fd.append`.
```typescript
  82 |         data.forEach((value, key) => fd.append(key, value as string));
```
##### Function/Method: `src.createGetformConfig` (Lines 96–112, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Getform.io: 50 submissions/mo free, generous paid tiers. Good Formspree alternative with same model.
- **Signature & Contract:** Public `typescript` routine `createGetformConfig` (lines 96–112, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `endpoints.slice`, `formIds.map`.
```typescript
  96 | export function createGetformConfig(formIds: string[]): FormConfig {
  97 |   const endpoints: FormEndpoint[] = formIds.map(id => ({
  98 |     provider: 'getform',
  99 |     endpoint: `https://getform.io/f/${id}`,
 100 |     method: 'POST',
 101 |     headers: { 'Accept': 'application/json' },
 102 |   }));
 103 | 
 104 |   return {
 105 |     primary: endpoints[0],
 106 |     fallbacks: endpoints.slice(1),
 107 |     roundRobin: true,
 108 |     maxRetries: 2,
 109 |     retryDelayMs: 1000,
 110 |     requiredFields: ['fullName', 'email', 'message'],
 111 |   };
 112 | }
```
##### Function/Method: `src.id` (Lines 97–102, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Id** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `id` (lines 97–102, CC=1) taking `none`.

```typescript
  97 |   const endpoints: FormEndpoint[] = formIds.map(id => ({
  98 |     provider: 'getform',
  99 |     endpoint: `https://getform.io/f/${id}`,
 100 |     method: 'POST',
 101 |     headers: { 'Accept': 'application/json' },
 102 |   }));
```
##### Function/Method: `src.createBasinConfig` (Lines 117–133, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Basin (usebasin.com): 50 submissions/mo free, no form ID in URL (cleaner).
- **Signature & Contract:** Public `typescript` routine `createBasinConfig` (lines 117–133, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `endpoints.slice`, `formIds.map`.
```typescript
 117 | export function createBasinConfig(formIds: string[]): FormConfig {
 118 |   const endpoints: FormEndpoint[] = formIds.map(id => ({
 119 |     provider: 'basin',
 120 |     endpoint: `https://usebasin.com/f/${id}`,
 121 |     method: 'POST',
 122 |     headers: { 'Accept': 'application/json' },
 123 |   }));
 124 | 
 125 |   return {
 126 |     primary: endpoints[0],
 127 |     fallbacks: endpoints.slice(1),
 128 |     roundRobin: true,
 129 |     maxRetries: 2,
 130 |     retryDelayMs: 1000,
 131 |     requiredFields: ['fullName', 'email', 'message'],
 132 |   };
 133 | }
```
##### Function/Method: `src.id` (Lines 118–123, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Id** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `id` (lines 118–123, CC=1) taking `none`.

```typescript
 118 |   const endpoints: FormEndpoint[] = formIds.map(id => ({
 119 |     provider: 'basin',
 120 |     endpoint: `https://usebasin.com/f/${id}`,
 121 |     method: 'POST',
 122 |     headers: { 'Accept': 'application/json' },
 123 |   }));
```
##### Function/Method: `src.createWeb3FormsConfig` (Lines 139–160, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Web3Forms: completely free, no registration, 250 submissions/mo. Uses access key instead of form ID.
- **Signature & Contract:** Public `typescript` routine `createWeb3FormsConfig` (lines 139–160, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `accessKeys.map`, `data.forEach`, `endpoints.slice`.
```typescript
 139 | export function createWeb3FormsConfig(accessKeys: string[]): FormConfig {
 140 |   const endpoints: FormEndpoint[] = accessKeys.map(key => ({
 141 |     provider: 'web3forms',
 142 |     endpoint: 'https://api.web3forms.com/submit',
 143 |     method: 'POST',
 144 |     headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
 145 |     transform: (data) => {
 146 |       const obj: Record<string, unknown> = { access_key: key };
 147 |       data.forEach((value, key) => { obj[key] = value; });
 148 |       return obj;
 149 |     },
 150 |   }));
 151 | 
 152 |   return {
 153 |     primary: endpoints[0],
 154 |     fallbacks: endpoints.slice(1),
 155 |     roundRobin: true,
 156 |     maxRetries: 2,
 157 |     retryDelayMs: 1000,
 158 |     requiredFields: ['fullName', 'email', 'message'],
 159 |   };
 160 | }
```
##### Function/Method: `src.key` (Lines 140–150, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Key** by orchestrating `data.forEach`.
- **Signature & Contract:** Public `typescript` routine `key` (lines 140–150, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `data.forEach`.
```typescript
 140 |   const endpoints: FormEndpoint[] = accessKeys.map(key => ({
 141 |     provider: 'web3forms',
 142 |     endpoint: 'https://api.web3forms.com/submit',
 143 |     method: 'POST',
 144 |     headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
 145 |     transform: (data) => {
 146 |       const obj: Record<string, unknown> = { access_key: key };
 147 |       data.forEach((value, key) => { obj[key] = value; });
 148 |       return obj;
 149 |     },
 150 |   }));
```
##### Function/Method: `src.transform` (Lines 145–149, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Transform** by orchestrating `data.forEach`.
- **Signature & Contract:** Public `typescript` routine `transform` (lines 145–149, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `data.forEach`.
```typescript
 145 |     transform: (data) => {
 146 |       const obj: Record<string, unknown> = { access_key: key };
 147 |       data.forEach((value, key) => { obj[key] = value; });
 148 |       return obj;
 149 |     },
```
##### Function/Method: `src.forEach_cb_147` (Lines 147–147, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **For Each Cb 147** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `forEach_cb_147` (lines 147–147, CC=1) taking `none`.

```typescript
 147 |       data.forEach((value, key) => { obj[key] = value; });
```
##### Function/Method: `src.createCustomConfig` (Lines 166–194, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Custom API endpoint (your own backend / Cloudflare Worker / Supabase Edge Function / etc.) Unlimited, fully controlled.
- **Signature & Contract:** Public `typescript` routine `createCustomConfig` (lines 166–194, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `data.forEach`.
```typescript
 166 | export function createCustomConfig(endpoint: string, options?: {
 167 |   apiKey?: string;
 168 |   fieldMap?: Record<string, string>;
 169 | }): FormConfig {
 170 |   return {
 171 |     primary: {
 172 |       provider: 'custom',
 173 |       endpoint,
 174 |       method: 'POST',
 175 |       headers: {
 176 |         'Content-Type': 'application/json',
 177 |         ...(options?.apiKey ? { 'Authorization': `Bearer ${options.apiKey}` } : {}),
 178 |       },
 179 |       fieldMap: options?.fieldMap,
 180 |       transform: (data) => {
 181 |         const obj: Record<string, unknown> = {};
 182 |         data.forEach((value, key) => {
 183 |           const mappedKey = options?.fieldMap?.[key] ?? key;
 184 |           obj[mappedKey] = value;
 185 |         });
 186 |         return obj;
 187 |       },
 188 |     },
 189 |     fallbacks: [],
 190 |     maxRetries: 3,
 191 |     retryDelayMs: 1500,
 192 |     requiredFields: ['fullName', 'email', 'message'],
 193 |   };
 194 | }
```
##### Function/Method: `src.transform` (Lines 180–187, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Transform** by orchestrating `data.forEach`.
- **Signature & Contract:** Public `typescript` routine `transform` (lines 180–187, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `data.forEach`.
```typescript
 180 |       transform: (data) => {
 181 |         const obj: Record<string, unknown> = {};
 182 |         data.forEach((value, key) => {
 183 |           const mappedKey = options?.fieldMap?.[key] ?? key;
 184 |           obj[mappedKey] = value;
 185 |         });
 186 |         return obj;
 187 |       },
```
##### Function/Method: `src.forEach_cb_182` (Lines 182–185, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **For Each Cb 182** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `forEach_cb_182` (lines 182–185, CC=2) taking `none`.

```typescript
 182 |         data.forEach((value, key) => {
 183 |           const mappedKey = options?.fieldMap?.[key] ?? key;
 184 |           obj[mappedKey] = value;
 185 |         });
```
##### Function/Method: `src.createMockConfig` (Lines 199–214, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Mock provider for local development / testing.
- **Signature & Contract:** Public `typescript` routine `createMockConfig` (lines 199–214, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `Object.fromEntries`, `console.log`.
```typescript
 199 | export function createMockConfig(delayMs = 500): FormConfig {
 200 |   return {
 201 |     primary: {
 202 |       provider: 'mock',
 203 |       endpoint: '/mock',
 204 |       method: 'POST',
 205 |       transform: (data) => {
 206 |         console.log('[Mock Form Submit]', Object.fromEntries(data));
 207 |         return data;
 208 |       },
 209 |     },
 210 |     fallbacks: [],
 211 |     maxRetries: 0,
 212 |     requiredFields: [],
 213 |   };
 214 | }
```
##### Function/Method: `src.transform` (Lines 205–208, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Transform** by orchestrating `Object.fromEntries`, `console.log`.
- **Signature & Contract:** Public `typescript` routine `transform` (lines 205–208, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `Object.fromEntries`, `console.log`.
```typescript
 205 |       transform: (data) => {
 206 |         console.log('[Mock Form Submit]', Object.fromEntries(data));
 207 |         return data;
 208 |       },
```
##### Function/Method: `src.submitForm` (Lines 257–322, CC=20)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Submit Form** by orchestrating `JSON.stringify`, `Math.random`, `[...endpoints].sort`, `applyFieldMap`.
- **Signature & Contract:** Public asynchronous `typescript` routine `submitForm` (lines 257–322, CC=20) taking `none`.
- **Control Flow & Calls:** Branches on 5 condition(s): `if (config.honeypotField && formData.get(config.honeypotField)) {`; `if (!formData.get(field)) {`; `if (response.ok) {`; `if (response.status === 429) {`. Invokes: `JSON.stringify`, `Math.random`, `[...endpoints].sort`, `applyFieldMap`, `endpoint.transform`, `fetch`.- **Error Handling:** Handles errors/exceptions via: `try {`; `throw new Error(`Rate limited (429) on ${endpoint.provider}`);`; `throw new Error(`${endpoint.provider} returned ${response.status}`);`; `catch (err) {`.- **Side Effects & Post-Conditions:** Calls external apis via `fetch`.
```typescript
 257 | export async function submitForm(
 258 |   formData: FormData,
 259 |   config: FormConfig = activeFormConfig
 260 | ): Promise<{ success: boolean; provider: FormProvider; message?: string; data?: unknown }> {
 261 |   // 1. Honeypot check (client-side first line of defense)
 262 |   if (config.honeypotField && formData.get(config.honeypotField)) {
 263 |     return { success: false, provider: config.primary.provider, message: 'Spam detected' };
 264 |   }
 265 | 
 266 |   // 2. Required field validation
 267 |   for (const field of config.requiredFields ?? []) {
 268 |     if (!formData.get(field)) {
 269 |       return { success: false, provider: config.primary.provider, message: `Missing required field: ${field}` };
 270 |     }
 271 |   }
 272 | 
 273 |   // 3. Build endpoint chain
 274 |   const endpoints = [config.primary, ...config.fallbacks];
 275 |   const tryEndpoints = config.roundRobin
 276 |     ? [...endpoints].sort(() => Math.random() - 0.5) // shuffle for round-robin
 277 |     : endpoints;
 278 | 
 279 |   let lastError: Error | null = null;
 280 | 
 281 |   for (const endpoint of tryEndpoints) {
 282 |     for (let attempt = 0; attempt <= (config.maxRetries ?? 2); attempt++) {
 283 |       try {
 284 |         // Apply field mapping
 285 |         const payload = applyFieldMap(formData, endpoint.fieldMap);
 286 | 
 287 |         // Apply custom transform
 288 |         const finalPayload = endpoint.transform ? endpoint.transform(payload) : payload;
 289 | 
 290 |         // Submit
 291 |         const response = await fetch(endpoint.endpoint, {
 292 |           method: endpoint.method ?? 'POST',
 293 |           headers: endpoint.headers,
 294 |           body: finalPayload instanceof FormData ? finalPayload : JSON.stringify(finalPayload),
 295 |         });
 296 | 
 297 |         if (response.ok) {
 298 |           const result = await response.json().catch(() => ({}));
 299 |           return { success: true, provider: endpoint.provider, data: result };
 300 |         }
 301 | 
 302 | ... (21 more lines truncated)
```
##### Function/Method: `src.sort_cb_276` (Lines 276–276, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Sort Cb 276** by orchestrating `Math.random`.
- **Signature & Contract:** Public `typescript` routine `sort_cb_276` (lines 276–276, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `Math.random`.
```typescript
 276 |     ? [...endpoints].sort(() => Math.random() - 0.5) // shuffle for round-robin
```
##### Function/Method: `src.json_cb_298` (Lines 298–298, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Json Cb 298** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `json_cb_298` (lines 298–298, CC=1) taking `none`.

```typescript
 298 |           const result = await response.json().catch(() => ({}));
```
##### Function/Method: `src.r` (Lines 311–311, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **R** by orchestrating `setTimeout`.
- **Signature & Contract:** Public `typescript` routine `r` (lines 311–311, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `setTimeout`.
```typescript
 311 |           await new Promise(r => setTimeout(r, config.retryDelayMs ?? 1000 * (attempt + 1)));
```
##### Function/Method: `src.applyFieldMap` (Lines 324–332, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Apply Field Map** by orchestrating `formData.forEach`, `mapped.append`.
- **Signature & Contract:** Public `typescript` routine `applyFieldMap` (lines 324–332, CC=2) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (!fieldMap) return formData;`. Invokes: `formData.forEach`, `mapped.append`.
```typescript
 324 | function applyFieldMap(formData: FormData, fieldMap?: Record<string, string>): FormData {
 325 |   if (!fieldMap) return formData;
 326 |   const mapped = new FormData();
 327 |   formData.forEach((value, key) => {
 328 |     const newKey = fieldMap[key] ?? key;
 329 |     mapped.append(newKey, value as string);
 330 |   });
 331 |   return mapped;
 332 | }
```
##### Function/Method: `src.forEach_cb_327` (Lines 327–330, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **For Each Cb 327** by orchestrating `mapped.append`.
- **Signature & Contract:** Public `typescript` routine `forEach_cb_327` (lines 327–330, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `mapped.append`.
```typescript
 327 |   formData.forEach((value, key) => {
 328 |     const newKey = fieldMap[key] ?? key;
 329 |     mapped.append(newKey, value as string);
 330 |   });
```
##### Function/Method: `src.createFormSubmitHook` (Lines 348–379, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Usage in a React/Preact/Svelte component: const { submit, isSubmitting, lastError } = useFormSubmit(activeFormConfig); const handleSubmit = async (e) => { e.preventDefault(); await submit(Object.fromEntries(new FormData(e.target))); };
- **Signature & Contract:** Public `typescript` routine `createFormSubmitHook` (lines 348–379, CC=2) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (value !== undefined && value !== null && value !== '') {`. Invokes: `Array.isArray`, `Object.entries`, `String`, `formData.append`, `submitForm`, `value.join`.
```typescript
 348 | export function createFormSubmitHook(config: FormConfig = activeFormConfig) {
 349 |   let isSubmitting = false;
 350 |   let lastError: string | undefined;
 351 |   let lastSuccess: boolean | undefined;
 352 | 
 353 |   const submit = async (data: Record<string, unknown>) => {
 354 |     isSubmitting = true;
 355 |     lastError = undefined;
 356 |     lastSuccess = undefined;
 357 | 
 358 |     const formData = new FormData();
 359 |     Object.entries(data).forEach(([key, value]) => {
 360 |       if (value !== undefined && value !== null && value !== '') {
 361 |         formData.append(key, Array.isArray(value) ? value.join(', ') : String(value));
 362 |       }
 363 |     });
 364 | 
 365 |     const result = await submitForm(formData, config);
 366 |     isSubmitting = false;
 367 |     lastSuccess = result.success;
 368 |     lastError = result.message;
 369 | 
 370 |     return { success: result.success, message: result.message };
 371 |   };
 372 | 
 373 |   return {
 374 |     get submit() { return submit; },
 375 |     get isSubmitting() { return isSubmitting; },
 376 |     get lastError() { return lastError; },
 377 |     get lastSuccess() { return lastSuccess; },
 378 |   };
 379 | }
```
##### Function/Method: `src.submit` (Lines 353–371, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Submit** by orchestrating `Array.isArray`, `Object.entries`, `String`, `formData.append`.
- **Signature & Contract:** Public asynchronous `typescript` routine `submit` (lines 353–371, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (value !== undefined && value !== null && value !== '') {`. Invokes: `Array.isArray`, `Object.entries`, `String`, `formData.append`, `submitForm`, `value.join`.
```typescript
 353 |   const submit = async (data: Record<string, unknown>) => {
 354 |     isSubmitting = true;
 355 |     lastError = undefined;
 356 |     lastSuccess = undefined;
 357 | 
 358 |     const formData = new FormData();
 359 |     Object.entries(data).forEach(([key, value]) => {
 360 |       if (value !== undefined && value !== null && value !== '') {
 361 |         formData.append(key, Array.isArray(value) ? value.join(', ') : String(value));
 362 |       }
 363 |     });
 364 | 
 365 |     const result = await submitForm(formData, config);
 366 |     isSubmitting = false;
 367 |     lastSuccess = result.success;
 368 |     lastError = result.message;
 369 | 
 370 |     return { success: result.success, message: result.message };
 371 |   };
```
##### Function/Method: `src.entries_cb_359` (Lines 359–363, CC=5)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Entries Cb 359** by orchestrating `Array.isArray`, `String`, `formData.append`, `value.join`.
- **Signature & Contract:** Public `typescript` routine `entries_cb_359` (lines 359–363, CC=5) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (value !== undefined && value !== null && value !== '') {`. Invokes: `Array.isArray`, `String`, `formData.append`, `value.join`.
```typescript
 359 |     Object.entries(data).forEach(([key, value]) => {
 360 |       if (value !== undefined && value !== null && value !== '') {
 361 |         formData.append(key, Array.isArray(value) ? value.join(', ') : String(value));
 362 |       }
 363 |     });
```
##### Function/Method: `src.submit` (Lines 374–374, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Submit** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `submit` (lines 374–374, CC=1) taking `none`.

```typescript
 374 |     get submit() { return submit; },
```
##### Function/Method: `src.isSubmitting` (Lines 375–375, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Is Submitting** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `isSubmitting` (lines 375–375, CC=1) taking `none`.

```typescript
 375 |     get isSubmitting() { return isSubmitting; },
```
##### Function/Method: `src.lastError` (Lines 376–376, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Last Error** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `lastError` (lines 376–376, CC=1) taking `none`.

```typescript
 376 |     get lastError() { return lastError; },
```
##### Function/Method: `src.lastSuccess` (Lines 377–377, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Last Success** as a self-contained step.
- **Signature & Contract:** Public `typescript` routine `lastSuccess` (lines 377–377, CC=1) taking `none`.

```typescript
 377 |     get lastSuccess() { return lastSuccess; },
```
##### Function/Method: `src.submitFormServer` (Lines 394–399, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** import { submitFormServer } from '@/lib/form-providers'; --- if (Astro.request.method === 'POST') { const formData = await Astro.request.formData(); const result = await submitFormServer(formData); return new Response(JSON.stringify(result), { status: result.success ? 200 : 500 }); } ---
- **Signature & Contract:** Public asynchronous `typescript` routine `submitFormServer` (lines 394–399, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `submitForm`.
```typescript
 394 | export async function submitFormServer(
 395 |   formData: FormData,
 396 |   config: FormConfig = activeFormConfig
 397 | ): Promise<{ success: boolean; provider: FormProvider; message?: string }> {
 398 |   return submitForm(formData, config);
 399 | }
```

#### File: `src/pages/about.astro` (tsx)
`src/pages/about.astro` is a 251-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 0 class(es)/type(s), 3 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import fs from 'fs';`, `import path from 'path';`

##### Function/Method: `src.member` (Lines 155–164, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Member** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `member` (lines 155–164, CC=1) taking `none`.

```tsx
 155 |         ].map(member => (
 156 |           <article class="bg-white rounded-2xl overflow-hidden shadow-sm border border-gray-100 text-center p-6">
 157 |             <div class={`w-24 h-24 rounded-full ${member.color} flex items-center justify-center text-white font-bold text-2xl mx-auto mb-4`}>
 158 |               {member.avatar}
 159 |             </div>
 160 |             <h3 class="font-heading text-lg font-semibold text-gray-900 mb-1">{member.name}</h3>
 161 |             <p class="text-primary text-sm font-medium mb-3">{member.role}</p>
 162 |             <p class="text-gray-600 text-sm">{member.bio}</p>
 163 |           </article>
 164 |         ))}
```
##### Function/Method: `src.map_cb_185` (Lines 185–198, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Map Cb 185** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `map_cb_185` (lines 185–198, CC=1) taking `none`.

```tsx
 185 |         ].map((milestone, index) => (
 186 |           <div class="relative pl-20 pb-12" style={{ '--delay': `${index * 100}ms` }}>
 187 |             <div class="absolute left-4 top-1 w-10 h-10 rounded-full bg-primary flex items-center justify-center text-white font-bold z-10">
 188 |               {4 - index}
 189 |             </div>
 190 |             <div class="bg-gray-50 rounded-2xl p-6 ml-4">
 191 |               <div class="flex items-baseline gap-3 mb-2">
 192 |                 <span class="font-heading text-xl font-bold text-primary">{milestone.year}</span>
 193 |                 <h3 class="font-heading text-lg font-semibold text-gray-900">{milestone.title}</h3>
 194 |               </div>
 195 |               <p class="text-gray-600">{milestone.desc}</p>
 196 |             </div>
 197 |           </div>
 198 |         ))}
```
##### Function/Method: `src.item` (Lines 221–227, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Item** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `item` (lines 221–227, CC=1) taking `none`.

```tsx
 221 |         ].map(item => (
 222 |           <div class="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 text-center hover:shadow-md transition-shadow">
 223 |             <div class="text-4xl mb-3">{item.icon}</div>
 224 |             <h3 class="font-heading font-semibold text-gray-900 mb-1">{item.name}</h3>
 225 |             <p class="text-gray-600 text-sm">{item.desc}</p>
 226 |           </div>
 227 |         ))}
```

#### File: `src/pages/camp.astro` (tsx)
`src/pages/camp.astro` is a 212-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 0 class(es)/type(s), 4 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import CampsSection from '../components/CampsSection.astro';`, `import fs from 'fs';`, `import path from 'path';`, `import { ThemeManager } from '../components/ThemeProvider.astro';`

##### Function/Method: `src.f` (Lines 9–9, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **F** by orchestrating `f.endsWith`.
- **Signature & Contract:** Public `tsx` routine `f` (lines 9–9, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `f.endsWith`.
```tsx
   9 | const campFiles = fs.existsSync(campsDir) ? fs.readdirSync(campsDir).filter(f => f.endsWith('.json')) : [];
```
##### Function/Method: `src.file` (Lines 10–13, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **File** by orchestrating `JSON.parse`, `fs.readFileSync`, `path.join`.
- **Signature & Contract:** Public `tsx` routine `file` (lines 10–13, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `JSON.parse`, `fs.readFileSync`, `path.join`.
```tsx
  10 | const camps = campFiles.map(file => {
  11 |   const content = fs.readFileSync(path.join(campsDir, file), 'utf-8');
  12 |   return JSON.parse(content);
  13 | }).sort((a, b) => new Date(a.date).getTime() - new Date(b.date).getTime());
```
##### Function/Method: `src.map_cb_13` (Lines 13–13, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Map Cb 13** by orchestrating `new Date`.
- **Signature & Contract:** Public `tsx` routine `map_cb_13` (lines 13–13, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `new Date`.
```tsx
  13 | }).sort((a, b) => new Date(a.date).getTime() - new Date(b.date).getTime());
```
##### Function/Method: `src.c` (Lines 19–19, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Use first active camp's theme for the page if available
- **Signature & Contract:** Public `tsx` routine `c` (lines 19–19, CC=1) taking `none`.

```tsx
  19 | const activeCamp = camps.find(c => c.isActive);
```

#### File: `src/pages/contact.astro` (tsx)
`src/pages/contact.astro` is a 315-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 0 class(es)/type(s), 2 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import fs from 'fs';`, `import path from 'path';`, `import { submitFormServer } from '../lib/form-providers';`

##### Function/Method: `src.social` (Lines 106–114, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Social** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `social` (lines 106–114, CC=1) taking `none`.

```tsx
 106 |                 {footerConfig.socialLinks.map(social => (
 107 |                   <a href={social.url} target="_blank" rel="noopener noreferrer" class="w-10 h-10 rounded-xl bg-gray-100 hover:bg-primary hover:text-white flex items-center justify-center transition-all" aria-label={social.platform}>
 108 |                     {social.platform === 'Facebook' && <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24"><path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>}
 109 |                     {social.platform === 'Instagram' && <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073z"/></svg>}
 110 |                     {social.platform === 'Twitter' && <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24"><path d="M23 3a10.9 10.9 0 01-3.14 1.53 4.48 4.48 0 00-7.86 3v1A10.66 10.66 0 013 4s-4 9 5 13a11.64 11.64 0 01-7 2c9 5 20 0 20-11.5a4.5 4.5 0 00-.08-.83A7.72 7.72 0 0023 3z"/></svg>}
 111 |                     {social.platform === 'LinkedIn' && <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>}
 112 |                     {social.platform === 'YouTube' && <svg class="w-5 h-5" fill="currentColor" viewBox="0 0 24 24"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12 9.545 15.568z"/></svg>}
 113 |                   </a>
 114 |                 ))}
```
##### Function/Method: `src.addEventListener_cb_277` (Lines 277–313, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Add Event Listener Cb 277** by orchestrating `e.preventDefault`, `fetch`, `form.reset`, `response.json`.
- **Signature & Contract:** Public asynchronous `tsx` routine `addEventListener_cb_277` (lines 277–313, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (result.success) {`. Invokes: `e.preventDefault`, `fetch`, `form.reset`, `response.json`, `spinner.classList.add`, `spinner.classList.remove`.- **Error Handling:** Handles errors/exceptions via: `try {`; `catch (err) {`.- **Side Effects & Post-Conditions:** Calls external apis via `fetch`.
```tsx
 277 |     form.addEventListener('submit', async (e) => {
 278 |       e.preventDefault();
 279 | 
 280 |       const formData = new FormData(form);
 281 |       submitBtn.disabled = true;
 282 |       spinner.classList.remove('hidden');
 283 |       submitBtn.querySelector('span')?.classList.add('hidden'); // hide "Send Message" text if wrapped
 284 |       statusEl.classList.add('hidden');
 285 |       statusEl.classList.remove('text-green-600', 'text-red-600');
 286 |       statusEl.textContent = '';
 287 | 
 288 |       try {
 289 |         const response = await fetch(window.location.pathname, {
 290 |           method: 'POST',
 291 |           body: formData,
 292 |           headers: { 'Accept': 'application/json' },
 293 |         });
 294 | 
 295 |         const result = await response.json();
 296 | 
 297 |         if (result.success) {
 298 |           statusEl.textContent = 'Message sent successfully! We\'ll get back to you within 24 hours.';
 299 |           statusEl.classList.add('text-green-600');
 300 |           form.reset();
 301 |         } else {
 302 |           statusEl.textContent = result.message || 'Something went wrong. Please try again.';
 303 |           statusEl.classList.add('text-red-600');
 304 |         }
 305 |       } catch (err) {
 306 |         statusEl.textContent = 'Network error. Please check your connection and try again.';
 307 |         statusEl.classList.add('text-red-600');
 308 |       } finally {
 309 |         submitBtn.disabled = false;
 310 |         spinner.classList.add('hidden');
 311 |         statusEl.classList.remove('hidden');
 312 |       }
 313 |     });
```

#### File: `src/pages/destinations.astro` (tsx)
`src/pages/destinations.astro` is a 153-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 0 class(es)/type(s), 5 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import fs from 'fs';`, `import path from 'path';`, `import { ThemeManager } from '../components/ThemeProvider.astro';`

##### Function/Method: `src.f` (Lines 8–8, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **F** by orchestrating `f.endsWith`.
- **Signature & Contract:** Public `tsx` routine `f` (lines 8–8, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `f.endsWith`.
```tsx
   8 | const destinationFiles = fs.readdirSync(destinationsDir).filter(f => f.endsWith('.json'));
```
##### Function/Method: `src.file` (Lines 9–12, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **File** by orchestrating `JSON.parse`, `fs.readFileSync`, `path.join`.
- **Signature & Contract:** Public `tsx` routine `file` (lines 9–12, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `JSON.parse`, `fs.readFileSync`, `path.join`.
```tsx
   9 | const destinations = destinationFiles.map(file => {
  10 |   const content = fs.readFileSync(path.join(destinationsDir, file), 'utf-8');
  11 |   return JSON.parse(content);
  12 | }).sort((a, b) => a.order - b.order);
```
##### Function/Method: `src.map_cb_12` (Lines 12–12, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Map Cb 12** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `map_cb_12` (lines 12–12, CC=1) taking `none`.

```tsx
  12 | }).sort((a, b) => a.order - b.order);
```
##### Function/Method: `src.dest` (Lines 49–77, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Dest** by orchestrating `window.ThemeManager.applyTheme`.
- **Signature & Contract:** Public `tsx` routine `dest` (lines 49–77, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (window.ThemeManager) {`. Invokes: `window.ThemeManager.applyTheme`.
```tsx
  49 |         {destinations.map(dest => (
  50 |           <article
  51 |             class={`destination-card relative group rounded-2xl overflow-hidden border transition-all duration-700 ease-in-out cursor-pointer`}
  52 |             role="listitem"
  53 |             data-destination={dest.slug}
  54 |             style={dest.backgroundImage ? `background-image: linear-gradient(${dest.theme.overlay}, ${dest.theme.overlay}), url('${dest.backgroundImage}'); background-size: cover; background-position: center;` : `background: linear-gradient(135deg, ${dest.theme.primary}, ${dest.theme.secondary});`}
  55 |             onclick={() => {
  56 |               if (window.ThemeManager) {
  57 |                 window.ThemeManager.applyTheme(dest.theme, false);
  58 |               }
  59 |             }}
  60 |           >
  61 |             <div class="absolute inset-0 p-6 flex flex-col justify-between">
  62 |               <div class="flex items-start justify-between">
  63 |                 <span class="px-3 py-1 rounded-full text-xs font-medium bg-white/90 backdrop-blur-sm text-gray-900">
  64 |                   #{dest.order}
  65 |                 </span>
  66 |               </div>
  67 |               <div>
  68 |                 <h3 class="font-heading text-2xl font-bold text-white mb-2 drop-shadow-lg">{dest.name}</h3>
  69 |                 <p class="text-white/80 text-sm line-clamp-2 drop-shadow-sm">{dest.description || 'Discover this amazing destination.'}</p>
  70 |                 <button class="mt-4 px-4 py-2 bg-white/20 backdrop-blur-sm text-white rounded-xl font-medium hover:bg-white/30 transition-all text-sm">
  71 |                   Explore {dest.name} →
  72 |                 </button>
  73 |               </div>
  74 |             </div>
  75 |             <div class="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500 pointer-events-none"></div>
  76 |           </article>
  77 |         ))}
```
##### Function/Method: `src.anon_55` (Lines 55–59, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Anon 55** by orchestrating `window.ThemeManager.applyTheme`.
- **Signature & Contract:** Public `tsx` routine `anon_55` (lines 55–59, CC=1) taking `none`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (window.ThemeManager) {`. Invokes: `window.ThemeManager.applyTheme`.
```tsx
  55 |             onclick={() => {
  56 |               if (window.ThemeManager) {
  57 |                 window.ThemeManager.applyTheme(dest.theme, false);
  58 |               }
  59 |             }}
```

#### File: `src/pages/index.astro` (tsx)
`src/pages/index.astro` is a 204-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 0 class(es)/type(s), 7 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import CampsSection from '../components/CampsSection.astro';`, `import TravelForm from '../components/TravelForm.astro';`, `import fs from 'fs';`, `import path from 'path';`, `import { ThemeManager } from '../components/ThemeProvider.astro';`, `import { submitFormServer } from '../lib/form-providers';`

##### Function/Method: `src.f` (Lines 12–12, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **F** by orchestrating `f.endsWith`.
- **Signature & Contract:** Public `tsx` routine `f` (lines 12–12, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `f.endsWith`.
```tsx
  12 | const destinationFiles = fs.readdirSync(destinationsDir).filter(f => f.endsWith('.json'));
```
##### Function/Method: `src.file` (Lines 13–16, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **File** by orchestrating `JSON.parse`, `fs.readFileSync`, `path.join`.
- **Signature & Contract:** Public `tsx` routine `file` (lines 13–16, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `JSON.parse`, `fs.readFileSync`, `path.join`.
```tsx
  13 | const destinations = destinationFiles.map(file => {
  14 |   const content = fs.readFileSync(path.join(destinationsDir, file), 'utf-8');
  15 |   return JSON.parse(content);
  16 | }).sort((a, b) => a.order - b.order);
```
##### Function/Method: `src.map_cb_16` (Lines 16–16, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Map Cb 16** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `map_cb_16` (lines 16–16, CC=1) taking `none`.

```tsx
  16 | }).sort((a, b) => a.order - b.order);
```
##### Function/Method: `src.f` (Lines 20–20, CC=2)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **F** by orchestrating `f.endsWith`.
- **Signature & Contract:** Public `tsx` routine `f` (lines 20–20, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `f.endsWith`.
```tsx
  20 | const campFiles = fs.existsSync(campsDir) ? fs.readdirSync(campsDir).filter(f => f.endsWith('.json')) : [];
```
##### Function/Method: `src.file` (Lines 21–24, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **File** by orchestrating `JSON.parse`, `fs.readFileSync`, `path.join`.
- **Signature & Contract:** Public `tsx` routine `file` (lines 21–24, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `JSON.parse`, `fs.readFileSync`, `path.join`.
```tsx
  21 | const camps = campFiles.map(file => {
  22 |   const content = fs.readFileSync(path.join(campsDir, file), 'utf-8');
  23 |   return JSON.parse(content);
  24 | }).filter(c => c.isActive).sort((a, b) => new Date(a.date).getTime() - new Date(b.date).getTime());
```
##### Function/Method: `src.c` (Lines 24–24, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **C** as a self-contained step.
- **Signature & Contract:** Public `tsx` routine `c` (lines 24–24, CC=1) taking `none`.

```tsx
  24 | }).filter(c => c.isActive).sort((a, b) => new Date(a.date).getTime() - new Date(b.date).getTime());
```
##### Function/Method: `src.map_cb_24` (Lines 24–24, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Map Cb 24** by orchestrating `new Date`.
- **Signature & Contract:** Public `tsx` routine `map_cb_24` (lines 24–24, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `new Date`.
```tsx
  24 | }).filter(c => c.isActive).sort((a, b) => new Date(a.date).getTime() - new Date(b.date).getTime());
```

#### File: `src/pages/policy.astro` (tsx)
`src/pages/policy.astro` is a 236-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import fs from 'fs';`, `import path from 'path';`


```tsx
   1 | ---
   2 | import Layout from '../layouts/Layout.astro';
   3 | import fs from 'fs';
   4 | import path from 'path';
   5 | 
   6 | const generalConfig = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'src/data/config/general.json'), 'utf-8'));
   7 | const defaultTheme = generalConfig.defaultTheme;
   8 | ---
   9 | 
  10 | <Layout
  11 |   title="Policy & Guidelines - Route26Holidays"
  12 |   description="Privacy policy, data usage compliance, and user interaction guidelines"
  13 |   theme={defaultTheme}
  14 | >
  15 |   <section class="py-20 bg-gray-50" aria-labelledby="policy-title">
  16 |     <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
  17 |       <header class="text-center mb-16">
  18 |         <h1 id="policy-title" class="font-heading text-4xl md:text-5xl font-bold text-gray-900 mb-4">Policy & Guidelines</h1>
  19 |         <p class="text-lg text-gray-600">Last updated: November 1, 2025</p>
  20 |       </header>
  21 | 
  22 |       <nav class="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 mb-8 sticky top-24" aria-label="Table of contents">
  23 |         <h2 class="font-heading font-semibold text-gray-900 mb-4">Quick Navigation</h2>
  24 |         <ul class="space-y-2">
  25 |           <li><a href="#privacy" class="text-primary hover:underline text-sm">Privacy Policy</a></li>
  26 |           <li><a href="#data-usage" class="text-primary hover:underline text-sm">Data Usage Compliance</a></li>
  27 |           <li><a href="#cookies" class="text-primary hover:underline text-sm">Cookie Policy</a></li>
  28 |           <li><a href="#user-guidelines" class="text-primary hover:underline text-sm">User Interaction Guidelines</a></li>
  29 |           <li><a href="#security" class="text-primary hover:underline text-sm">Security Measures</a></li>
  30 |           <li><a href="#rights" class="text-primary hover:underline text-sm">Your Rights</a></li>
  31 |           <li><a href="#contact-policy" class="text-primary hover:underline text-sm">Contact Us</a></li>
  32 |         </ul>
  33 |       </nav>
  34 | 
  35 |       <article class="prose prose-lg max-w-none bg-white p-8 md:p-12 rounded-2xl shadow-sm border border-gray-100 text-gray-800 space-y-12">
  36 | 
  37 |         <!-- Privacy Policy -->
  38 |         <section id="privacy">
  39 |           <h2 class="font-heading text-3xl font-bold text-gray-900 mb-6 pb-3 border-b border-gray-200">Privacy Policy</h2>
  40 | 
  41 |           <h3 class="font-heading text-xl font-semibold text-gray-900 mb-3">Information We Collect</h3>
  42 |           <p class="mb-4">We collect information you provide directly to us when you:</p>
  43 |           <ul class="list-disc list-inside space-y-2 mb-6">
  44 |             <li>Submit a travel inquiry or contact form</li>
  45 |             <li>Register for a Stranger's CAMP</li>
```
#### File: `src/pages/privacy.astro` (tsx)
`src/pages/privacy.astro` is a 177-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import fs from 'fs';`, `import path from 'path';`


```tsx
   1 | ---
   2 | import Layout from '../layouts/Layout.astro';
   3 | import fs from 'fs';
   4 | import path from 'path';
   5 | 
   6 | const generalConfig = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'src/data/config/general.json'), 'utf-8'));
   7 | const defaultTheme = generalConfig.defaultTheme;
   8 | ---
   9 | 
  10 | <Layout
  11 |   title="Privacy Policy - Route26Holidays"
  12 |   description="How we collect, use, and protect your personal information"
  13 |   theme={defaultTheme}
  14 | >
  15 |   <section class="py-20 bg-gray-50" aria-labelledby="privacy-title">
  16 |     <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
  17 |       <header class="text-center mb-16">
  18 |         <h1 id="privacy-title" class="font-heading text-4xl md:text-5xl font-bold text-gray-900 mb-4">Privacy Policy</h1>
  19 |         <p class="text-lg text-gray-600">Last updated: November 1, 2025</p>
  20 |       </header>
  21 | 
  22 |       <article class="prose prose-lg max-w-none bg-white p-8 md:p-12 rounded-2xl shadow-sm border border-gray-100 text-gray-800 space-y-10">
  23 | 
  24 |         <section>
  25 |           <h2 class="font-heading text-2xl font-bold text-gray-900 mb-4">1. Introduction</h2>
  26 |           <p>Route26Holidays ("we", "our", "us") is committed to protecting your privacy. This Privacy Policy explains how we collect, use, disclose, and safeguard your information when you visit our website or use our travel services.</p>
  27 |           <p>By using our Services, you agree to the collection and use of information in accordance with this policy.</p>
  28 |         </section>
  29 | 
  30 |         <section>
  31 |           <h2 class="font-heading text-2xl font-bold text-gray-900 mb-4">2. Information We Collect</h2>
  32 | 
  33 |           <h3 class="font-heading text-xl font-semibold text-gray-900 mb-3">Personal Information You Provide</h3>
  34 |           <ul class="list-disc list-inside space-y-2 mb-6">
  35 |             <li><strong>Contact Details:</strong> Name, email, phone, address</li>
  36 |             <li><strong>Travel Preferences:</strong> Destinations, dates, budget, accommodation style, special requirements</li>
  37 |             <li><strong>Demographics:</strong> Nationality, age group, travel companions</li>
  38 |             <li><strong>Communication Preferences:</strong> WhatsApp, iMessage, newsletter opt-ins</li>
  39 |             <li><strong>Camp Registration:</strong> Emergency contacts, medical disclosures (voluntary)</li>
  40 |           </ul>
  41 | 
  42 |           <h3 class="font-heading text-xl font-semibold text-gray-900 mb-3">Automatically Collected Information</h3>
  43 |           <ul class="list-disc list-inside space-y-2 mb-6">
  44 |             <li><strong>Usage Data:</strong> Pages visited, time spent, clicks, form interactions</li>
  45 |             <li><strong>Device Data:</strong> IP address, browser type, OS, device ID, referrer</li>
```
#### File: `src/pages/terms.astro` (tsx)
`src/pages/terms.astro` is a 108-line `tsx` file belonging to module `src`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import fs from 'fs';`, `import path from 'path';`


```tsx
   1 | ---
   2 | import Layout from '../layouts/Layout.astro';
   3 | import fs from 'fs';
   4 | import path from 'path';
   5 | 
   6 | const generalConfig = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'src/data/config/general.json'), 'utf-8'));
   7 | const defaultTheme = generalConfig.defaultTheme;
   8 | ---
   9 | 
  10 | <Layout
  11 |   title="Terms & Conditions - Route26Holidays"
  12 |   description="Terms and conditions for using Route26Holidays services"
  13 |   theme={defaultTheme}
  14 | >
  15 |   <section class="py-20 bg-gray-50" aria-labelledby="terms-title">
  16 |     <div class="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
  17 |       <header class="text-center mb-16">
  18 |         <h1 id="terms-title" class="font-heading text-4xl md:text-5xl font-bold text-gray-900 mb-4">Terms & Conditions</h1>
  19 |         <p class="text-lg text-gray-600">Last updated: November 1, 2025</p>
  20 |       </header>
  21 | 
  22 |       <article class="prose prose-lg max-w-none bg-white p-8 md:p-12 rounded-2xl shadow-sm border border-gray-100 text-gray-800">
  23 |         <section class="mb-10">
  24 |           <h2 class="font-heading text-2xl font-bold text-gray-900 mb-4">1. Acceptance of Terms</h2>
  25 |           <p>By accessing and using Route26Holidays services (the "Services"), you agree to be bound by these Terms & Conditions ("Terms"). If you do not agree with any part of these Terms, you may not use our Services.</p>
  26 |         </section>
  27 | 
  28 |         <section class="mb-10">
  29 |           <h2 class="font-heading text-2xl font-bold text-gray-900 mb-4">2. Services Description</h2>
  30 |           <p>Route26Holidays provides custom travel planning, itinerary design, and booking facilitation services. We act as an intermediary between you and travel suppliers (airlines, hotels, tour operators, etc.). We do not own, control, or operate any travel services directly.</p>
  31 |         </section>
  32 | 
  33 |         <section class="mb-10">
  34 |           <h2 class="font-heading text-2xl font-bold text-gray-900 mb-4">3. Booking & Payment</h2>
  35 |           <ul class="list-disc list-inside space-y-2">
  36 |             <li>All bookings are subject to availability and confirmation by suppliers.</li>
  37 |             <li>Prices are quoted in Indian Rupees (INR) unless otherwise specified.</li>
  38 |             <li>A deposit is required to secure bookings; the amount varies by itinerary.</li>
  39 |             <li>Final payment is due 30 days before departure unless otherwise agreed.</li>
  40 |             <li>We accept payments via bank transfer, credit/debit cards, and approved payment gateways.</li>
  41 |           </ul>
  42 |         </section>
  43 | 
  44 |         <section class="mb-10">
  45 |           <h2 class="font-heading text-2xl font-bold text-gray-900 mb-4">4. Cancellations & Refunds</h2>
```

---
