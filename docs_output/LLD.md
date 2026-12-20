# Low-Level Design (LLD): sample_repo

- **Git HEAD Commit:** `Non-Git Snapshot`

---

## Module: `billing-service-dotnet`
- **Languages:** csharp, dockerfile, xml
- **Frameworks:** ASP.NET Core, Config (XML), Docker, Entity Framework Core
- **Confidence Score:** **89.22%**

### Module Architectural Narrative & Runtime
Module `billing-service-dotnet` comprises 3 source/configuration file(s) written in csharp, dockerfile, xml using ASP.NET Core, Config (XML), Docker, Entity Framework Core. It implements 2 business use case(s), exposes 1 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `15e96c8eaa3ef2c3e733f665f5bbe54fbc9e2e9f406338048d56bc266699f73f`.

- **Dependencies:** Declared third-party dependencies (2): `MassTransit`, `Microsoft.EntityFrameworkCore`
- **Container Runtime & Build Stages:**
  - Dockerfile `billing-service-dotnet/Dockerfile` stage `stage_0` builds from `mcr.microsoft.com/dotnet/aspnet:8.0@sha256:3333333333333333333333333333333333333333333333333333333333333333` (cryptographically pinned to `sha256:3333333333333333333333333333333333333333333333333333333333333333`), executes 4 build instruction(s), exposes port(s) `5000`, defines healthcheck `none defined`, and starts via `["dotnet", "BillingService.dll"]`.
- **Exposed APIs & Messaging Contracts:**
  - `POST /api/billing/invoice -> GenerateInvoice()`

### Class Diagram
```mermaid
classDiagram
    class BillingDbContext {
    }
    DbContext <|-- BillingDbContext
    class BillingController {
        +BillingController()
        +GenerateInvoice()
    }
    ControllerBase <|-- BillingController
```

### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `billing-service-dotnet/BillingController.cs` | csharp | 37 | 2 |
| `billing-service-dotnet/BillingService.csproj` | xml | 9 | 1 |
| `billing-service-dotnet/Dockerfile` | dockerfile | 5 | 1 |

### Detailed Business Use Cases
#### UC-001: Generate Invoice
- **Trigger:** `POST /api/billing/invoice` (`billing-service-dotnet/BillingController.cs`)
- **Actors:** Authenticated Actor (BillingAdmin)
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `billing-service-dotnet.BillingController.GenerateInvoice` (CC=1)
- **Alternate / Exception Flows:** Branch in `GenerateInvoice`: if (amount <= 0)
- **Post-Conditions:** State mutation via `_db.SaveChanges` in `GenerateInvoice`
- **Data Entities:** BillingController, BillingDbContext
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `billing-service-dotnet.BillingController.GenerateInvoice` (Controller / API Layer, `billing-service-dotnet/BillingController.cs:25–35`) **[LEAF]**    - L29 [`validation`] Validates input/precondition: if (amount <= 0)
    - L31 [`return`] Returns result to caller: return BadRequest("Invoice amount must be positive");
    - L33 [`state_mutation`] Persists/mutates state via `_db.SaveChanges`
    - L34 [`return`] Returns result to caller: return Ok();
- **Terminal / Side-Effect Statements Executed:**
  - `billing-service-dotnet.BillingController.GenerateInvoice` L29 [validation]: Validates input/precondition: if (amount <= 0)
  - `billing-service-dotnet.BillingController.GenerateInvoice` L31 [return]: Returns result to caller: return BadRequest("Invoice amount must be positive");
  - `billing-service-dotnet.BillingController.GenerateInvoice` L33 [state_mutation]: Persists/mutates state via `_db.SaveChanges`
  - `billing-service-dotnet.BillingController.GenerateInvoice` L34 [return]: Returns result to caller: return Ok();

```mermaid
sequenceDiagram
    participant Actor as Authenticated Actor (BillingAdmin)
    participant Entry as billing-service-dotnet
    Actor->>Entry: POST /api/billing/invoice
    Note over Entry: Execute `billing-service-dotnet.BillingController.GenerateIn
    Entry->>BillingController: Persist / Query
    Entry->>BillingDbContext: Persist / Query
    Entry-->>Actor: Response
```
#### UC-009: Container Runtime: Billing Service Dotnet
- **Trigger:** `Docker ENTRYPOINT/CMD `["dotnet", "BillingService.dll"]`` (`billing-service-dotnet/Dockerfile`)
- **Actors:** Container Orchestrator / Runtime
- **Pre-Conditions:** Base image `mcr.microsoft.com/dotnet/aspnet:8.0@sha256:3333333333333333333333333333333333333333333333333333333333333333` built and healthy
- **Main Flow:**
1. Start container `billing-service-dotnet` with `["dotnet", "BillingService.dll"]`
- **Alternate / Exception Flows:** Container exits non-zero and triggers orchestrator restart policy
- **Post-Conditions:** Exposes ports 5000
- **Data Entities:** None

```mermaid
sequenceDiagram
    participant Actor as Container Orchestrator / Runtime
    participant Entry as billing-service-dotnet
    Actor->>Entry: Docker ENTRYPOINT/CMD `["dotnet", "BillingService.dll"]`
    Note over Entry: Start container `billing-service-dotnet` with `["dotnet", "B
    Entry-->>Actor: Response
```

### Class Inheritance & Interface Implementation (`extends` / `implements`)
| File | Class / Type | Kind | Inherits / Implements |
| :--- | :--- | :--- | :--- |
| `billing-service-dotnet/BillingController.cs` | `BillingDbContext` | class | `DbContext` |
| `billing-service-dotnet/BillingController.cs` | `BillingController` | class | `ControllerBase` |
### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
| `billing-service-dotnet/BillingService.csproj` | `Project@Sdk` | `Microsoft.NET.Sdk.Web` | xml |
| `billing-service-dotnet/BillingService.csproj` | `TargetFramework` | `net8.0` | xml |
| `billing-service-dotnet/BillingService.csproj` | `PackageReference@Include` | `Microsoft.EntityFrameworkCore` | xml |
| `billing-service-dotnet/BillingService.csproj` | `PackageReference@Version` | `8.0.0` | xml |
| `billing-service-dotnet/BillingService.csproj` | `PackageReference@Include` | `MassTransit` | xml |
| `billing-service-dotnet/BillingService.csproj` | `PackageReference@Version` | `8.2.0` | xml |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `billing-service-dotnet/BillingController.cs` (csharp)
`billing-service-dotnet/BillingController.cs` is a 37-line `csharp` file belonging to module `billing-service-dotnet`. It uses ASP.NET Core, Entity Framework Core and fulfills the architectural role(s) of API_Controller, ORM_Entity. It defines 2 class(es)/type(s), 2 function(s)/method(s), 1 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `using Microsoft.AspNetCore.Authorization;`, `using Microsoft.AspNetCore.Mvc;`, `using Microsoft.EntityFrameworkCore;`
- **`BillingDbContext`** (lines 7–9 extending `DbContext`): exposes no methods.
- **`BillingController`** (lines 14–36 extending `ControllerBase`): exposes `BillingController()`, `GenerateInvoice()` — <summary> Handles merchant invoicing and settlement ledger persistence. </summary>.
- Database entity `BillingDbContext` mapped to table/object `billingdbcontext` (ASP.NET Core, Entity Framework Core).
- Database entity `BillingController` mapped to table/object `billingcontroller` (ASP.NET Core, Entity Framework Core).

##### Function/Method: `billing-service-dotnet.BillingController.BillingController` (Lines 20–23, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Billing Controller** as a self-contained step.
- **Signature & Contract:** Public `csharp` routine `BillingController` (lines 20–23, CC=1) taking `BillingDbContext db`.

```csharp
  20 |         public BillingController(BillingDbContext db)
  21 |         {
  22 |             _db = db;
  23 |         }
```
##### Function/Method: `billing-service-dotnet.BillingController.GenerateInvoice` (Lines 25–35, CC=1)
- **Business & Architectural Role:** Middle-Tier API Handler for `POST /api/billing/invoice` (ASP.NET Core)
- **Purpose:** Implements **Generate Invoice** by orchestrating `BadRequest`, `Ok`, `_db.SaveChanges`.
- **Signature & Contract:** Public `csharp` routine `GenerateInvoice` (lines 25–35, CC=1) taking `string merchantId, decimal amount`.
- **Decorators / Annotations:** Annotated with `HttpPost("invoice")`, `Authorize(Roles = "BillingAdmin")`.- **Control Flow & Calls:** Branches on 1 condition(s): `if (amount <= 0)`. Invokes: `BadRequest`, `Ok`, `_db.SaveChanges`.- **Side Effects & Post-Conditions:** Persists/mutates state via `_db.savechanges`.
```csharp
  25 |         [HttpPost("invoice")]
  26 |         [Authorize(Roles = "BillingAdmin")]
  27 |         public IActionResult GenerateInvoice(string merchantId, decimal amount)
  28 |         {
  29 |             if (amount <= 0)
  30 |             {
  31 |                 return BadRequest("Invoice amount must be positive");
  32 |             }
  33 |             _db.SaveChanges();
  34 |             return Ok();
  35 |         }
```

#### File: `billing-service-dotnet/BillingService.csproj` (xml)
`billing-service-dotnet/BillingService.csproj` is a 9-line `xml` file belonging to module `billing-service-dotnet`. It uses Config (XML) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```xml
Project@Sdk = Microsoft.NET.Sdk.Web
TargetFramework = net8.0
PackageReference@Include = Microsoft.EntityFrameworkCore
PackageReference@Version = 8.0.0
PackageReference@Include = MassTransit
PackageReference@Version = 8.2.0
```

---
## Module: `fraud-service-fastapi`
- **Languages:** dockerfile, python
- **Frameworks:** Celery, Docker, FastAPI, SQLAlchemy
- **Confidence Score:** **83.03%**

### Module Architectural Narrative & Runtime
Module `fraud-service-fastapi` comprises 2 source/configuration file(s) written in dockerfile, python using Celery, Docker, FastAPI, SQLAlchemy. It implements 3 business use case(s), exposes 1 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `a87e64082848ac2570f7a14dbfc38a9e5e23f3f5d7e77dce0079490926ead17d`.

- **Dependencies:** Declared third-party dependencies (4): `celery==5.4.0`, `fastapi==0.115.0`, `pydantic==2.9.2`, `sqlalchemy==2.0.35`
- **Container Runtime & Build Stages:**
  - Dockerfile `fraud-service-fastapi/Dockerfile` stage `stage_0` builds from `python:3.11-slim` (UNPINNED (missing `@sha256:` digest — supply-chain determinism risk)), executes 6 build instruction(s), exposes port(s) `8001`, defines healthcheck `none defined`, and starts via `["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]`.
- **Exposed APIs & Messaging Contracts:**
  - `POST /v1/fraud/evaluate -> evaluate_transaction()`
  - `CONSUME rabbitmq `celery.publish_verdict_task` -> publish_verdict_task()`

### Class Diagram
```mermaid
classDiagram
    class FraudCheckRequest {
    }
    BaseModel <|-- FraudCheckRequest
    class FraudAssessment {
    }
```

### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `fraud-service-fastapi/Dockerfile` | dockerfile | 7 | 1 |
| `fraud-service-fastapi/main.py` | python | 49 | 3 |

### Detailed Business Use Cases
#### UC-002: Evaluate Transaction
- **Trigger:** `POST /v1/fraud/evaluate` (`fraud-service-fastapi/main.py`)
- **Actors:** Authenticated Actor (get_current_user)
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `fraud-service-fastapi.evaluate_transaction` (CC=2)
1. Execute `fraud-service-fastapi.compute_risk_score` (CC=3)
- **Alternate / Exception Flows:** Branch in `evaluate_transaction`: if payload.amount > 100000:; Exception handling in `evaluate_transaction`: raise HTTPException(status_code=400, detail="Exceeds single-transaction threshold"); Branch in `compute_risk_score`: if country_code in ("XX", "YY"):
- **Post-Conditions:** Domain event published via `publish_verdict_task.delay` in `evaluate_transaction`; Outbound API call `HTTPException` from `evaluate_transaction`; State mutation via `db_session.save` in `evaluate_transaction`
- **Data Entities:** FraudCheckRequest
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `fraud-service-fastapi.evaluate_transaction` (Controller / API Layer, `fraud-service-fastapi/main.py:28–35`)    - L30 [`validation`] Validates input/precondition: if payload.amount > 100000:
    - L31 [`throw`] Raises error/exception to abort flow: raise HTTPException(status_code=400, detail="Exceeds single-transaction threshold")
    - L32 [`assign`] Computes/assigns `score` using `compute_risk_score`
    - L35 [`return`] Returns result to caller: return {"order_id": payload.order_id, "risk_score": score}
  -   `fraud-service-fastapi.compute_risk_score` (Controller / API Layer, `fraud-service-fastapi/main.py:38–42`) **[LEAF]**    -   L40 [`conditional`] Evaluates business branch condition: if country_code in ("XX", "YY"):
    -   L41 [`return`] Returns result to caller: return 0.95
    -   L42 [`return`] Returns result to caller: return 0.15 if amount < 5000 else 0.55
- **Terminal / Side-Effect Statements Executed:**
  - `fraud-service-fastapi.evaluate_transaction` L30 [validation]: Validates input/precondition: if payload.amount > 100000:
  - `fraud-service-fastapi.compute_risk_score` L41 [return]: Returns result to caller: return 0.95
  - `fraud-service-fastapi.compute_risk_score` L42 [return]: Returns result to caller: return 0.15 if amount < 5000 else 0.55

```mermaid
sequenceDiagram
    participant Actor as Authenticated Actor (get_current_user)
    participant Entry as fraud-service-fastapi
    Actor->>Entry: POST /v1/fraud/evaluate
    Note over Entry: Execute `fraud-service-fastapi.evaluate_transaction` (CC=2)
    Note over Entry: Execute `fraud-service-fastapi.compute_risk_score` (CC=3)
    Entry->>FraudCheckRequest: Persist / Query
    Entry-->>publish_verdict_task_delay: Publish Event
    Entry-->>Actor: Response
```
#### UC-003: Process Celery.publish Verdict Task
- **Trigger:** `RABBITMQ topic `celery.publish_verdict_task`` (`fraud-service-fastapi/main.py`)
- **Actors:** Message Broker / Async Producer
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `fraud-service-fastapi.publish_verdict_task` (CC=1)
- **Alternate / Exception Flows:** Standard error propagation on invalid input or downstream failure
- **Post-Conditions:** Domain event published via `kafka_producer.publish` in `publish_verdict_task`
- **Data Entities:** FraudCheckRequest
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `fraud-service-fastapi.publish_verdict_task` (Controller / API Layer, `fraud-service-fastapi/main.py:46–49`) **[LEAF]**    - L49 [`return`] Returns result to caller: return True
- **Terminal / Side-Effect Statements Executed:**
  - `fraud-service-fastapi.publish_verdict_task` L49 [return]: Returns result to caller: return True

```mermaid
sequenceDiagram
    participant Actor as Message Broker / Async Producer
    participant Entry as fraud-service-fastapi
    Actor->>Entry: RABBITMQ topic `celery.publish_verdict_task`
    Note over Entry: Execute `fraud-service-fastapi.publish_verdict_task` (CC=1)
    Entry->>FraudCheckRequest: Persist / Query
    Entry-->>kafka_producer_publish: Publish Event
    Entry-->>Actor: Response
```
#### UC-010: Container Runtime: Fraud Service Fastapi
- **Trigger:** `Docker ENTRYPOINT/CMD `["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]`` (`fraud-service-fastapi/Dockerfile`)
- **Actors:** Container Orchestrator / Runtime
- **Pre-Conditions:** Base image `python:3.11-slim` built and healthy
- **Main Flow:**
1. Start container `fraud-service-fastapi` with `["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]`
- **Alternate / Exception Flows:** Container exits non-zero and triggers orchestrator restart policy
- **Post-Conditions:** Exposes ports 8001
- **Data Entities:** None

```mermaid
sequenceDiagram
    participant Actor as Container Orchestrator / Runtime
    participant Entry as fraud-service-fastapi
    Actor->>Entry: Docker ENTRYPOINT/CMD `["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]`
    Note over Entry: Start container `fraud-service-fastapi` with `["uvicorn", "m
    Entry-->>Actor: Response
```

### Class Inheritance & Interface Implementation (`extends` / `implements`)
| File | Class / Type | Kind | Inherits / Implements |
| :--- | :--- | :--- | :--- |
| `fraud-service-fastapi/main.py` | `FraudCheckRequest` | class | `BaseModel` |
### SQL & Data Layer Table Lineage
| Table | Operation | File | Line |
| :--- | :--- | :--- | :---: |
| `fastapi` | `SELECT` | `fraud-service-fastapi/main.py` | 3 |
| `pydantic` | `SELECT` | `fraud-service-fastapi/main.py` | 4 |
| `celery` | `SELECT` | `fraud-service-fastapi/main.py` | 5 |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `fraud-service-fastapi/main.py` (python)
`fraud-service-fastapi/main.py` is a 49-line `python` file belonging to module `fraud-service-fastapi`. It uses Celery, FastAPI, SQLAlchemy and fulfills the architectural role(s) of API_Controller, Background_Worker, ORM_Entity. It defines 2 class(es)/type(s), 4 function(s)/method(s), 1 HTTP endpoint(s), and 1 messaging binding(s).

- Imports/dependencies: `from celery import shared_task`, `from fastapi import FastAPI, Depends, HTTPException`, `from pydantic import BaseModel, Field`
- **`FraudCheckRequest`** (lines 10–13 extending `BaseModel`): exposes no methods.
- **`FraudAssessment`** (lines 16–20): exposes no methods.
- Database entity `FraudCheckRequest` mapped to table/object `fraudcheckrequest` (Celery, FastAPI, SQLAlchemy).

##### Function/Method: `fraud-service-fastapi.get_current_user` (Lines 23–24, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Get Current User** as a self-contained step.
- **Signature & Contract:** Public `python` routine `get_current_user` (lines 23–24, CC=1) taking `none`.

```python
  23 | def get_current_user():
  24 |     return {"role": "RISK_ANALYST"}
```
##### Function/Method: `fraud-service-fastapi.evaluate_transaction` (Lines 28–35, CC=2)
- **Business & Architectural Role:** Middle-Tier API Handler for `POST /v1/fraud/evaluate` (FastAPI)
- **Purpose:** Implements **Evaluate Transaction** by orchestrating `Depends`, `HTTPException`, `compute_risk_score`, `db_session.save`.
- **Signature & Contract:** Public `python` routine `evaluate_transaction` (lines 28–35, CC=2) taking `payload: FraudCheckRequest`.
- **Decorators / Annotations:** Annotated with `@app.post("/v1/fraud/evaluate")`.- **Control Flow & Calls:** Branches on 1 condition(s): `if payload.amount > 100000:`. Invokes: `Depends`, `HTTPException`, `compute_risk_score`, `db_session.save`, `publish_verdict_task.delay`.- **Error Handling:** Handles errors/exceptions via: `raise HTTPException(status_code=400, detail="Exceeds single-transaction threshold")`.- **Side Effects & Post-Conditions:** Persists/mutates state via `db_session.save`; calls external apis via `httpexception`; publishes events via `publish_verdict_task.delay`.
```python
  28 | def evaluate_transaction(payload: FraudCheckRequest, user=Depends(get_current_user)):
  29 |     """Evaluate incoming transaction for fraud risk and persist assessment."""
  30 |     if payload.amount > 100000:
  31 |         raise HTTPException(status_code=400, detail="Exceeds single-transaction threshold")
  32 |     score = compute_risk_score(payload.amount, payload.country_code)
  33 |     db_session.save(score)
  34 |     publish_verdict_task.delay(payload.order_id, score)
  35 |     return {"order_id": payload.order_id, "risk_score": score}
```
##### Function/Method: `fraud-service-fastapi.compute_risk_score` (Lines 38–42, CC=3)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Compute Risk Score** as a self-contained step.
- **Signature & Contract:** Public `python` routine `compute_risk_score` (lines 38–42, CC=3) taking `amount: float, country_code: str`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if country_code in ("XX", "YY"):`.
```python
  38 | def compute_risk_score(amount: float, country_code: str) -> float:
  39 |     """Compute deterministic heuristic risk score."""
  40 |     if country_code in ("XX", "YY"):
  41 |         return 0.95
  42 |     return 0.15 if amount < 5000 else 0.55
```
##### Function/Method: `fraud-service-fastapi.publish_verdict_task` (Lines 46–49, CC=1)
- **Business & Architectural Role:** Enterprise Async Consumer for `celery.publish_verdict_task` (rabbitmq)
- **Purpose:** Implements **Publish Verdict Task** by orchestrating `kafka_producer.publish`.
- **Signature & Contract:** Public `python` routine `publish_verdict_task` (lines 46–49, CC=1) taking `order_id: str, risk_score: float`.
- **Decorators / Annotations:** Annotated with `@shared_task`.- **Control Flow & Calls:** Invokes: `kafka_producer.publish`.- **Side Effects & Post-Conditions:** Publishes events via `kafka_producer.publish`.
```python
  46 | def publish_verdict_task(order_id: str, risk_score: float):
  47 |     """Async Celery worker publishing fraud verdict to Kafka."""
  48 |     kafka_producer.publish("fraud.verdicts", {"order_id": order_id, "risk_score": risk_score})
  49 |     return True
```


---
## Module: `gateway-go`
- **Languages:** dockerfile, go
- **Frameworks:** Docker, GORM, Gin
- **Confidence Score:** **81.43%**

### Module Architectural Narrative & Runtime
Module `gateway-go` comprises 2 source/configuration file(s) written in dockerfile, go using Docker, GORM, Gin. It implements 3 business use case(s), exposes 2 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `d345f25e33470d4e302528445fce7b854a1a06ede689245847c75120a5b4d7a3`.

- **Dependencies:** Declared third-party dependencies (2): `github.com/gin-gonic/gin`, `gorm.io/gorm`
- **Container Runtime & Build Stages:**
  - Dockerfile `gateway-go/Dockerfile` stage `stage_0` builds from `golang:1.22-alpine@sha256:4444444444444444444444444444444444444444444444444444444444444444` (cryptographically pinned to `sha256:4444444444444444444444444444444444444444444444444444444444444444`), executes 4 build instruction(s), exposes port(s) `8088`, defines healthcheck `none defined`, and starts via `["/app/gateway"]`.
- **Exposed APIs & Messaging Contracts:**
  - `GET /health -> HealthCheck()`
  - `POST /v1/checkout -> RouteCheckout()`

### Class Diagram
```mermaid
classDiagram
    class Class_9 {
    }
    gorm_Model <|-- Class_9
    class RouteAudit {
    }
    gorm_Model <|-- RouteAudit
```

### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `gateway-go/Dockerfile` | dockerfile | 5 | 1 |
| `gateway-go/main.go` | go | 30 | 1 |

### Detailed Business Use Cases
#### UC-004: Health Check
- **Trigger:** `GET /health` (`gateway-go/main.go`)
- **Actors:** External Client / System Caller
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `gateway-go.HealthCheck` (CC=1)
- **Alternate / Exception Flows:** Standard error propagation on invalid input or downstream failure
- **Post-Conditions:** Returns deterministic response to caller
- **Data Entities:** Class_9, RouteAudit
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `gateway-go.HealthCheck` (Controller / API Layer, `gateway-go/main.go:15–17`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as External Client / System Caller
    participant Entry as gateway-go
    Actor->>Entry: GET /health
    Note over Entry: Execute `gateway-go.HealthCheck` (CC=1)
    Entry->>Class_9: Persist / Query
    Entry->>RouteAudit: Persist / Query
    Entry-->>Actor: Response
```
#### UC-005: Route Checkout
- **Trigger:** `POST /v1/checkout` (`gateway-go/main.go`)
- **Actors:** External Client / System Caller
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `gateway-go.RouteCheckout` (CC=1)
- **Alternate / Exception Flows:** Standard error propagation on invalid input or downstream failure
- **Post-Conditions:** Outbound API call `http.Post` from `RouteCheckout`
- **Data Entities:** Class_9, RouteAudit
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `gateway-go.RouteCheckout` (Controller / API Layer, `gateway-go/main.go:20–23`) **[LEAF]**
```mermaid
sequenceDiagram
    participant Actor as External Client / System Caller
    participant Entry as gateway-go
    Actor->>Entry: POST /v1/checkout
    Note over Entry: Execute `gateway-go.RouteCheckout` (CC=1)
    Entry->>Class_9: Persist / Query
    Entry->>RouteAudit: Persist / Query
    Entry-->>Actor: Response
```
#### UC-011: Container Runtime: Gateway Go
- **Trigger:** `Docker ENTRYPOINT/CMD `["/app/gateway"]`` (`gateway-go/Dockerfile`)
- **Actors:** Container Orchestrator / Runtime
- **Pre-Conditions:** Base image `golang:1.22-alpine@sha256:4444444444444444444444444444444444444444444444444444444444444444` built and healthy
- **Main Flow:**
1. Start container `gateway-go` with `["/app/gateway"]`
- **Alternate / Exception Flows:** Container exits non-zero and triggers orchestrator restart policy
- **Post-Conditions:** Exposes ports 8088
- **Data Entities:** None

```mermaid
sequenceDiagram
    participant Actor as Container Orchestrator / Runtime
    participant Entry as gateway-go
    Actor->>Entry: Docker ENTRYPOINT/CMD `["/app/gateway"]`
    Note over Entry: Start container `gateway-go` with `["/app/gateway"]`
    Entry-->>Actor: Response
```

### Class Inheritance & Interface Implementation (`extends` / `implements`)
| File | Class / Type | Kind | Inherits / Implements |
| :--- | :--- | :--- | :--- |
| `gateway-go/main.go` | `Class_9` | class | `gorm.Model` |
| `gateway-go/main.go` | `RouteAudit` | class | `gorm.Model` |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `gateway-go/main.go` (go)
`gateway-go/main.go` is a 30-line `go` file belonging to module `gateway-go`. It uses GORM, Gin and fulfills the architectural role(s) of API_Controller, ORM_Entity. It defines 2 class(es)/type(s), 3 function(s)/method(s), 2 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `"github.com/gin-gonic/gin"`, `"gorm.io/gorm"`, `"net/http"`, `import (
	"net/http"
	"github.com/gin-gonic/gin"
	"gorm.io/gorm"
)`
- **`Class_9`** (lines 9–12 extending `gorm.Model`): exposes no methods.
- **`RouteAudit`** (lines 9–12 extending `gorm.Model`): exposes no methods.
- Database entity `Class_9` mapped to table/object `class_9` (GORM, Gin).
- Database entity `RouteAudit` mapped to table/object `routeaudit` (GORM, Gin).

##### Function/Method: `gateway-go.HealthCheck` (Lines 15–17, CC=1)
- **Business & Architectural Role:** Middle-Tier API Handler for `GET /health` (Gin)
- **Purpose:** HealthCheck verifies gateway liveness.
- **Signature & Contract:** Public `go` routine `HealthCheck` (lines 15–17, CC=1) taking `c *gin.Context`.
- **Control Flow & Calls:** Invokes: `c.JSON`.
```go
  15 | func HealthCheck(c *gin.Context) {
  16 | 	c.JSON(http.StatusOK, gin.H{"status": "ok"})
  17 | }
```
##### Function/Method: `gateway-go.RouteCheckout` (Lines 20–23, CC=1)
- **Business & Architectural Role:** Middle-Tier API Handler for `POST /v1/checkout` (Gin)
- **Purpose:** RouteCheckout forwards checkout requests to order and fraud services.
- **Signature & Contract:** Public `go` routine `RouteCheckout` (lines 20–23, CC=1) taking `c *gin.Context`.
- **Control Flow & Calls:** Invokes: `c.JSON`, `http.Post`.- **Side Effects & Post-Conditions:** Calls external apis via `http.post`.
```go
  20 | func RouteCheckout(c *gin.Context) {
  21 | 	http.Post("http://order-service-spring:8080/v1/orders/submit", "application/json", nil)
  22 | 	c.JSON(http.StatusAccepted, gin.H{"queued": true})
  23 | }
```
##### Function/Method: `gateway-go.main` (Lines 25–30, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Main** by orchestrating `gin.Default`, `r.GET`, `r.POST`, `r.Run`.
- **Signature & Contract:** Public `go` routine `main` (lines 25–30, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `gin.Default`, `r.GET`, `r.POST`, `r.Run`.
```go
  25 | func main() {
  26 | 	r := gin.Default()
  27 | 	r.GET("/health", HealthCheck)
  28 | 	r.POST("/v1/checkout", RouteCheckout)
  29 | 	r.Run(":8088")
  30 | }
```


---
## Module: `infra`
- **Languages:** bash, hcl, json, sql, yaml
- **Frameworks:** Config (JSON), Kubernetes, SQLGlot, Terraform
- **Confidence Score:** **94.07%**

### Module Architectural Narrative & Runtime
Module `infra` comprises 5 source/configuration file(s) written in bash, hcl, json, sql, yaml using Config (JSON), Kubernetes, SQLGlot, Terraform. It implements 0 business use case(s), exposes 0 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `281e941759324e6dc702a3362850be2b7d80112fe32917a456b2f1dcfed615cc`.

- **Dependencies:** No external package manifest dependencies declared.

### Class Diagram
```mermaid
classDiagram
    class Class_1 {
    }
    class Class_8 {
    }
```

### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `infra/deploy.sh` | bash | 8 | 1 |
| `infra/deployment.yaml` | yaml | 14 | 1 |
| `infra/main.tf` | hcl | 9 | 1 |
| `infra/oci_export/manifest.json` | json | 10 | 1 |
| `infra/schema.sql` | sql | 18 | 1 |


### SQL & Data Layer Table Lineage
| Table | Operation | File | Line |
| :--- | :--- | :--- | :---: |
| `orders` | `UPDATE` | `infra/schema.sql` | 16 |
### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
| `infra/oci_export/manifest.json` | `` | `[1 items]` | json |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `infra/deploy.sh` (bash)
`infra/deploy.sh` is a 8-line `bash` file belonging to module `infra`. It uses standard language runtime and fulfills the architectural role(s) of general source module. It defines 0 class(es)/type(s), 1 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.

##### Function/Method: `infra.deploy_stack` (Lines 4–6, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Deploy Stack** by orchestrating `docker compose up -d --build`.
- **Signature & Contract:** Public `bash` routine `deploy_stack` (lines 4–6, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `docker compose up -d --build`.
```bash
   4 | deploy_stack() {
   5 |   docker compose up -d --build
   6 | }
```

#### File: `infra/deployment.yaml` (yaml)
`infra/deployment.yaml` is a 14-line `yaml` file belonging to module `infra`. It uses Kubernetes and fulfills the architectural role(s) of Infrastructure_Resource. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- Kubernetes resource `Deployment` named `order-service-deployment`.
- Kubernetes resource `Service` named `order-service-svc`.


```yaml
   1 | apiVersion: apps/v1
   2 | kind: Deployment
   3 | metadata:
   4 |   name: order-service-deployment
   5 | spec:
   6 |   replicas: 3
   7 | ---
   8 | apiVersion: v1
   9 | kind: Service
  10 | metadata:
  11 |   name: order-service-svc
  12 | spec:
  13 |   ports:
  14 |     - port: 8080
```
#### File: `infra/main.tf` (hcl)
`infra/main.tf` is a 9-line `hcl` file belonging to module `infra`. It uses Terraform and fulfills the architectural role(s) of Infrastructure_Resource. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- Terraform resource `aws_eks_cluster` named `fintech_cluster`.
- Terraform resource `aws_db_instance` named `fintech_postgres`.


```hcl
   1 | resource "aws_eks_cluster" "fintech_cluster" {
   2 |   name     = "fintech-prod-eks"
   3 |   role_arn = "arn:aws:iam::123456789012:role/eks-role"
   4 | }
   5 | 
   6 | resource "aws_db_instance" "fintech_postgres" {
   7 |   identifier = "fintech-core-db"
   8 |   engine     = "postgres"
   9 | }
```
#### File: `infra/oci_export/manifest.json` (json)
`infra/oci_export/manifest.json` is a 10-line `json` file belonging to module `infra`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
 = [1 items]
```
#### File: `infra/schema.sql` (sql)
`infra/schema.sql` is a 18-line `sql` file belonging to module `infra`. It uses SQLGlot and fulfills the architectural role(s) of Database_Object. It defines 2 class(es)/type(s), 1 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.
- **`Class_1`** (lines 1–6): exposes no methods.
- **`Class_8`** (lines 8–12): exposes no methods.
- Database table `orders` mapped to table/object `orders` (SQLGlot (postgres)).
- Database table `fraud_assessments` mapped to table/object `fraud_assessments` (SQLGlot (postgres)).
- Database procedure `archive_settled_orders` mapped to table/object `archive_settled_orders` (SQL).

##### Function/Method: `infra.anon_14` (Lines 14–18, CC=1)
- **Business & Architectural Role:** Data Persistence / Repository Operation
- **Purpose:** Implements **Anon 14** as a self-contained step.
- **Signature & Contract:** Public `sql` routine `anon_14` (lines 14–18, CC=1) taking `none`.

```sql
  14 | CREATE OR REPLACE FUNCTION archive_settled_orders() RETURNS VOID AS $$
  15 | BEGIN
  16 |     UPDATE orders SET status = 'ARCHIVED' WHERE status = 'SETTLED';
  17 | END;
  18 | $$ LANGUAGE plpgsql;
```


---
## Module: `order-service-spring`
- **Languages:** dockerfile, java, xml
- **Frameworks:** Apache Kafka, Config (XML), Docker, Hibernate/JPA, Spring Boot
- **Confidence Score:** **91.59%**

### Module Architectural Narrative & Runtime
Module `order-service-spring` comprises 4 source/configuration file(s) written in dockerfile, java, xml using Apache Kafka, Config (XML), Docker, Hibernate/JPA, Spring Boot. It implements 3 business use case(s), exposes 1 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `bf18b60867826b1629d2ea5c40a8a6bd841ca058ab6eee7f1e7ff98cd96d1a7a`.

- **Dependencies:** Declared third-party dependencies (2): `org.springframework.boot:spring-boot-starter-web`, `org.springframework.kafka:spring-kafka`
- **Container Runtime & Build Stages:**
  - Dockerfile `order-service-spring/Dockerfile` stage `builder` builds from `maven:3.9-eclipse-temurin-21@sha256:1111111111111111111111111111111111111111111111111111111111111111` (cryptographically pinned to `sha256:1111111111111111111111111111111111111111111111111111111111111111`), executes 4 build instruction(s), exposes port(s) `none`, defines healthcheck `none defined`, and starts via `inherited from base image`.
  - Dockerfile `order-service-spring/Dockerfile` stage `runtime` builds from `eclipse-temurin:21-jre-alpine@sha256:2222222222222222222222222222222222222222222222222222222222222222` (cryptographically pinned to `sha256:2222222222222222222222222222222222222222222222222222222222222222`), executes 5 build instruction(s), exposes port(s) `8080`, defines healthcheck `CMD wget -qO- http://localhost:8080/actuator/health || exit 1`, and starts via `["java", "-jar", "app.jar"]`.
- **Exposed APIs & Messaging Contracts:**
  - `POST /v1/orders/submit -> submitOrder()`
  - `CONSUME kafka `fraud.verdicts` -> onFraudVerdict()`

### Class Diagram
```mermaid
classDiagram
    class OrderController {
        +OrderController()
        +submitOrder()
        +onFraudVerdict()
    }
    class OrderEntity {
    }
    class OrderService {
        +createOrder()
        +updateOrderStatus()
    }
```

### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `order-service-spring/Dockerfile` | dockerfile | 12 | 1 |
| `order-service-spring/pom.xml` | xml | 16 | 1 |
| `order-service-spring/src/main/java/com/fintech/order/OrderController.java` | java | 40 | 2 |
| `order-service-spring/src/main/java/com/fintech/order/OrderService.java` | java | 33 | 2 |

### Detailed Business Use Cases
#### UC-006: Submit Order
- **Trigger:** `POST /v1/orders/submit` (`order-service-spring/src/main/java/com/fintech/order/OrderController.java`)
- **Actors:** Authenticated Actor (hasRole()
- **Pre-Conditions:** Schema/field constraint on parameter: @Valid OrderRequest request
- **Main Flow:**
1. Execute `order-service-spring.OrderController.submitOrder` (CC=1)
1. Execute `order-service-spring.OrderService.createOrder` (CC=1)
- **Alternate / Exception Flows:** Branch in `submitOrder`: if (request.amount <= 0) {; Exception handling in `submitOrder`: throw new IllegalArgumentException("Order amount must be positive");
- **Post-Conditions:** Domain event published via `kafkaTemplate.send` in `createOrder`; State mutation via `orderRepository.save` in `createOrder`; State mutation via `orderService.createOrder` in `submitOrder`
- **Data Entities:** OrderEntity
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `order-service-spring.OrderController.submitOrder` (Controller / API Layer, `order-service-spring/src/main/java/com/fintech/order/OrderController.java:24–31`)    - L27 [`validation`] Validates input/precondition: if (request.amount <= 0) {
    - L28 [`throw`] Raises error/exception to abort flow: throw new IllegalArgumentException("Order amount must be positive");
    - L30 [`return`] Returns result to caller: return orderService.createOrder(request);
  -   `order-service-spring.OrderService.createOrder` (Data Access / Repository Layer, `order-service-spring/src/main/java/com/fintech/order/OrderService.java:19–25`) **[LEAF]**    -   L20 [`assign`] Computes/assigns `OrderEntity entity`
    -   L21 [`expression`] Executes statement: entity.amount = req.amount;
    -   L22 [`state_mutation`] Persists/mutates state via `orderRepository.save`
    -   L23 [`event_publish`] Publishes asynchronous event/message via `kafkaTemplate.send`
    -   L24 [`return`] Returns result to caller: return entity;
- **Terminal / Side-Effect Statements Executed:**
  - `order-service-spring.OrderController.submitOrder` L27 [validation]: Validates input/precondition: if (request.amount <= 0) {
  - `order-service-spring.OrderService.createOrder` L22 [state_mutation]: Persists/mutates state via `orderRepository.save`
  - `order-service-spring.OrderService.createOrder` L23 [event_publish]: Publishes asynchronous event/message via `kafkaTemplate.send`
  - `order-service-spring.OrderService.createOrder` L24 [return]: Returns result to caller: return entity;

```mermaid
sequenceDiagram
    participant Actor as Authenticated Actor (hasRole()
    participant Entry as order-service-spring
    Actor->>Entry: POST /v1/orders/submit
    Note over Entry: Execute `order-service-spring.OrderController.submitOrder` (
    Note over Entry: Execute `order-service-spring.OrderService.createOrder` (CC=
    Entry->>OrderEntity: Persist / Query
    Entry-->>kafkaTemplate_send: Publish Event
    Entry-->>Actor: Response
```
#### UC-007: Process Fraud.verdicts
- **Trigger:** `KAFKA topic `fraud.verdicts`` (`order-service-spring/src/main/java/com/fintech/order/OrderController.java`)
- **Actors:** Message Broker / Async Producer
- **Pre-Conditions:** Caller reaches entry trigger with valid payload/context
- **Main Flow:**
1. Execute `order-service-spring.OrderController.onFraudVerdict` (CC=1)
1. Execute `order-service-spring.OrderService.updateOrderStatus` (CC=2)
- **Alternate / Exception Flows:** Branch in `updateOrderStatus`: if (verdict == null) {
- **Post-Conditions:** State mutation via `orderRepository.updateStatus` in `updateOrderStatus`; State mutation via `orderService.updateOrderStatus` in `onFraudVerdict`
- **Data Entities:** OrderEntity
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `order-service-spring.OrderController.onFraudVerdict` (Controller / API Layer, `order-service-spring/src/main/java/com/fintech/order/OrderController.java:36–39`)    - L38 [`state_mutation`] Persists/mutates state via `orderService.updateOrderStatus`
  -   `order-service-spring.OrderService.updateOrderStatus` (Data Access / Repository Layer, `order-service-spring/src/main/java/com/fintech/order/OrderService.java:27–32`) **[LEAF]**    -   L28 [`conditional`] Evaluates business branch condition: if (verdict == null) {
    -   L29 [`return`] Returns result to caller: return;
    -   L31 [`state_mutation`] Persists/mutates state via `orderRepository.updateStatus`
- **Terminal / Side-Effect Statements Executed:**
  - `order-service-spring.OrderController.onFraudVerdict` L38 [state_mutation]: Persists/mutates state via `orderService.updateOrderStatus`
  - `order-service-spring.OrderService.updateOrderStatus` L29 [return]: Returns result to caller: return;
  - `order-service-spring.OrderService.updateOrderStatus` L31 [state_mutation]: Persists/mutates state via `orderRepository.updateStatus`

```mermaid
sequenceDiagram
    participant Actor as Message Broker / Async Producer
    participant Entry as order-service-spring
    Actor->>Entry: KAFKA topic `fraud.verdicts`
    Note over Entry: Execute `order-service-spring.OrderController.onFraudVerdict
    Note over Entry: Execute `order-service-spring.OrderService.updateOrderStatus
    Entry->>OrderEntity: Persist / Query
    Entry-->>Actor: Response
```
#### UC-012: Container Runtime: Order Service Spring
- **Trigger:** `Docker ENTRYPOINT/CMD `["java", "-jar", "app.jar"]`` (`order-service-spring/Dockerfile`)
- **Actors:** Container Orchestrator / Runtime
- **Pre-Conditions:** Base image `eclipse-temurin:21-jre-alpine@sha256:2222222222222222222222222222222222222222222222222222222222222222` built and healthy
- **Main Flow:**
1. Start container `order-service-spring` with `["java", "-jar", "app.jar"]`
- **Alternate / Exception Flows:** Container exits non-zero and triggers orchestrator restart policy
- **Post-Conditions:** Exposes ports 8080
- **Data Entities:** None

```mermaid
sequenceDiagram
    participant Actor as Container Orchestrator / Runtime
    participant Entry as order-service-spring
    Actor->>Entry: Docker ENTRYPOINT/CMD `["java", "-jar", "app.jar"]`
    Note over Entry: Start container `order-service-spring` with `["java", "-jar"
    Entry-->>Actor: Response
```

### SQL & Data Layer Table Lineage
| Table | Operation | File | Line |
| :--- | :--- | :--- | :---: |
| `Kafka.` | `SELECT` | `order-service-spring/src/main/java/com/fintech/order/OrderController.java` | 34 |
### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
| `order-service-spring/pom.xml` | `modelVersion` | `4.0.0` | xml |
| `order-service-spring/pom.xml` | `groupId` | `com.fintech` | xml |
| `order-service-spring/pom.xml` | `artifactId` | `order-service` | xml |
| `order-service-spring/pom.xml` | `version` | `1.2.0` | xml |
| `order-service-spring/pom.xml` | `groupId` | `org.springframework.boot` | xml |
| `order-service-spring/pom.xml` | `artifactId` | `spring-boot-starter-web` | xml |
| `order-service-spring/pom.xml` | `groupId` | `org.springframework.kafka` | xml |
| `order-service-spring/pom.xml` | `artifactId` | `spring-kafka` | xml |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `order-service-spring/pom.xml` (xml)
`order-service-spring/pom.xml` is a 16-line `xml` file belonging to module `order-service-spring`. It uses Config (XML) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```xml
modelVersion = 4.0.0
groupId = com.fintech
artifactId = order-service
version = 1.2.0
groupId = org.springframework.boot
artifactId = spring-boot-starter-web
groupId = org.springframework.kafka
artifactId = spring-kafka
```
#### File: `order-service-spring/src/main/java/com/fintech/order/OrderController.java` (java)
`order-service-spring/src/main/java/com/fintech/order/OrderController.java` is a 40-line `java` file belonging to module `order-service-spring`. It uses Apache Kafka, Spring Boot and fulfills the architectural role(s) of API_Controller, Message_Broker. It defines 1 class(es)/type(s), 3 function(s)/method(s), 1 HTTP endpoint(s), and 1 messaging binding(s).

- Imports/dependencies: `import jakarta.validation.Valid;`, `import org.springframework.kafka.annotation.KafkaListener;`, `import org.springframework.security.access.prepost.PreAuthorize;`, `import org.springframework.web.bind.annotation.*;`
- **`OrderController`** (lines 11–40): exposes `OrderController()`, `submitOrder()`, `onFraudVerdict()` — REST Controller handling customer payment orders..

##### Function/Method: `order-service-spring.OrderController.OrderController` (Lines 17–19, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Order Controller** as a self-contained step.
- **Signature & Contract:** Public `java` routine `OrderController` (lines 17–19, CC=1) taking `OrderService orderService`.

```java
  17 |     public OrderController(OrderService orderService) {
  18 |         this.orderService = orderService;
  19 |     }
```
##### Function/Method: `order-service-spring.OrderController.submitOrder` (Lines 24–31, CC=1)
- **Business & Architectural Role:** Middle-Tier API Handler for `POST /v1/orders/submit` (Spring Boot)
- **Purpose:** Submit a new payment order for settlement.
- **Signature & Contract:** Public `java` routine `submitOrder` (lines 24–31, CC=1) taking `@Valid OrderRequest request`.
- **Decorators / Annotations:** Annotated with `@PostMapping("/submit")`, `@PreAuthorize("hasRole('MERCHANT')")`.- **Control Flow & Calls:** Branches on 1 condition(s): `if (request.amount <= 0) {`. Invokes: `orderService.createOrder`.- **Error Handling:** Handles errors/exceptions via: `throw new IllegalArgumentException("Order amount must be positive");`.- **Side Effects & Post-Conditions:** Persists/mutates state via `orderservice.createorder`.
```java
  24 |     @PostMapping("/submit")
  25 |     @PreAuthorize("hasRole('MERCHANT')")
  26 |     public OrderEntity submitOrder(@Valid OrderRequest request) {
  27 |         if (request.amount <= 0) {
  28 |             throw new IllegalArgumentException("Order amount must be positive");
  29 |         }
  30 |         return orderService.createOrder(request);
  31 |     }
```
##### Function/Method: `order-service-spring.OrderController.onFraudVerdict` (Lines 36–39, CC=1)
- **Business & Architectural Role:** Enterprise Async Consumer for `fraud.verdicts` (kafka)
- **Purpose:** Consume fraud verdict events from Kafka.
- **Signature & Contract:** Public `java` routine `onFraudVerdict` (lines 36–39, CC=1) taking `String verdictPayload`.
- **Decorators / Annotations:** Annotated with `@KafkaListener(topics = "fraud.verdicts")`.- **Control Flow & Calls:** Invokes: `orderService.updateOrderStatus`.- **Side Effects & Post-Conditions:** Persists/mutates state via `orderservice.updateorderstatus`.
```java
  36 |     @KafkaListener(topics = "fraud.verdicts")
  37 |     public void onFraudVerdict(String verdictPayload) {
  38 |         orderService.updateOrderStatus(verdictPayload);
  39 |     }
```

#### File: `order-service-spring/src/main/java/com/fintech/order/OrderService.java` (java)
`order-service-spring/src/main/java/com/fintech/order/OrderService.java` is a 33-line `java` file belonging to module `order-service-spring`. It uses Hibernate/JPA, Spring Boot and fulfills the architectural role(s) of ORM_Entity, Service_Layer. It defines 2 class(es)/type(s), 2 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import jakarta.persistence.Entity;`, `import jakarta.persistence.Table;`, `import org.springframework.stereotype.Service;`
- **`OrderEntity`** (lines 7–12): exposes no methods.
- **`OrderService`** (lines 14–33): exposes `createOrder()`, `updateOrderStatus()`.
- Database entity `OrderEntity` mapped to table/object `orderentity` (Hibernate/JPA, Spring Boot).

##### Function/Method: `order-service-spring.OrderService.createOrder` (Lines 19–25, CC=1)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Persist new order and publish order.created event.
- **Signature & Contract:** Public `java` routine `createOrder` (lines 19–25, CC=1) taking `OrderRequest req`.
- **Control Flow & Calls:** Invokes: `kafkaTemplate.send`, `orderRepository.save`.- **Side Effects & Post-Conditions:** Persists/mutates state via `orderrepository.save`; publishes events via `kafkatemplate.send`.
```java
  19 |     public OrderEntity createOrder(OrderRequest req) {
  20 |         OrderEntity entity = new OrderEntity();
  21 |         entity.amount = req.amount;
  22 |         orderRepository.save(entity);
  23 |         kafkaTemplate.send("order.created", entity);
  24 |         return entity;
  25 |     }
```
##### Function/Method: `order-service-spring.OrderService.updateOrderStatus` (Lines 27–32, CC=2)
- **Business & Architectural Role:** Business Logic & Domain Service Operation
- **Purpose:** Implements **Update Order Status** by orchestrating `orderRepository.updateStatus`.
- **Signature & Contract:** Public `java` routine `updateOrderStatus` (lines 27–32, CC=2) taking `String verdict`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if (verdict == null) {`. Invokes: `orderRepository.updateStatus`.- **Side Effects & Post-Conditions:** Persists/mutates state via `orderrepository.updatestatus`.
```java
  27 |     public void updateOrderStatus(String verdict) {
  28 |         if (verdict == null) {
  29 |             return;
  30 |         }
  31 |         orderRepository.updateStatus(verdict);
  32 |     }
```


---
## Module: `root`
- **Languages:** docker_compose, yaml
- **Frameworks:** Docker Compose
- **Confidence Score:** **50.0%**

### Module Architectural Narrative & Runtime
Module `root` comprises 2 source/configuration file(s) written in docker_compose, yaml using Docker Compose. It implements 0 business use case(s), exposes 0 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `dc81be15405da9af3cd10a21ea91658af0ec93a1565cfa258c81a3d740d7b465`.

- **Dependencies:** No external package manifest dependencies declared.


### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `docker-compose.yml` | docker_compose | 85 | 1 |
| `domain_glossary.yaml` | yaml | 19 | 1 |


### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
| `domain_glossary.yaml` | `terms.orders.business_name` | `Customer Payment Order` | yaml |
| `domain_glossary.yaml` | `terms.orders.owner` | `Order Fulfillment Squad` | yaml |
| `domain_glossary.yaml` | `terms.orders.sla` | `99.95% availability, p99 < 250ms` | yaml |
| `domain_glossary.yaml` | `terms.fraud_assessments.business_name` | `Real-Time Transaction Fraud Assessment` | yaml |
| `domain_glossary.yaml` | `terms.fraud_assessments.owner` | `Risk & Trust Team` | yaml |
| `domain_glossary.yaml` | `terms.fraud_assessments.sla` | `p99 < 150ms scoring latency` | yaml |
| `domain_glossary.yaml` | `actors.MERCHANT` | `Verified Merchant submitting payment orders via portal or API` | yaml |
| `domain_glossary.yaml` | `actors.RISK_ANALYST` | `Internal Risk Analyst reviewing flagged transactions` | yaml |
| `domain_glossary.yaml` | `actors.BillingAdmin` | `Finance Administrator generating settlement invoices` | yaml |
| `domain_glossary.yaml` | `capabilities.order-service-spring` | `Order Capture & Settlement Orchestration` | yaml |
| `domain_glossary.yaml` | `capabilities.fraud-service-fastapi` | `Automated Fraud Scoring & Risk Verdicting` | yaml |
| `domain_glossary.yaml` | `capabilities.billing-service-dotnet` | `Merchant Invoicing & Ledger Persistence` | yaml |
| `domain_glossary.yaml` | `capabilities.gateway-go` | `Edge API Gateway & Checkout Routing` | yaml |
| `domain_glossary.yaml` | `capabilities.web-portal-nextjs` | `Customer-Facing Checkout Web Portal` | yaml |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `domain_glossary.yaml` (yaml)
`domain_glossary.yaml` is a 19-line `yaml` file belonging to module `root`. It uses standard language runtime and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```yaml
terms.orders.business_name = Customer Payment Order
terms.orders.owner = Order Fulfillment Squad
terms.orders.sla = 99.95% availability, p99 < 250ms
terms.fraud_assessments.business_name = Real-Time Transaction Fraud Assessment
terms.fraud_assessments.owner = Risk & Trust Team
terms.fraud_assessments.sla = p99 < 150ms scoring latency
actors.MERCHANT = Verified Merchant submitting payment orders via portal or API
actors.RISK_ANALYST = Internal Risk Analyst reviewing flagged transactions
actors.BillingAdmin = Finance Administrator generating settlement invoices
capabilities.order-service-spring = Order Capture & Settlement Orchestration
capabilities.fraud-service-fastapi = Automated Fraud Scoring & Risk Verdicting
capabilities.billing-service-dotnet = Merchant Invoicing & Ledger Persistence
capabilities.gateway-go = Edge API Gateway & Checkout Routing
capabilities.web-portal-nextjs = Customer-Facing Checkout Web Portal
```

---
## Module: `web-portal-nextjs`
- **Languages:** dockerfile, json, tsx
- **Frameworks:** Config (JSON), Docker, React/Next.js
- **Confidence Score:** **96.66%**

### Module Architectural Narrative & Runtime
Module `web-portal-nextjs` comprises 3 source/configuration file(s) written in dockerfile, json, tsx using Config (JSON), Docker, React/Next.js. It implements 2 business use case(s), exposes 0 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `b1c8d1a8af8dea482b607b3de07ae55def7e39bd0ff5075561a7ae254af21720`.

- **Dependencies:** Declared third-party dependencies (3): `axios`, `next`, `react`
- **Container Runtime & Build Stages:**
  - Dockerfile `web-portal-nextjs/Dockerfile` stage `stage_0` builds from `node:20-alpine@sha256:5555555555555555555555555555555555555555555555555555555555555555` (cryptographically pinned to `sha256:5555555555555555555555555555555555555555555555555555555555555555`), executes 5 build instruction(s), exposes port(s) `3000`, defines healthcheck `none defined`, and starts via `["npm", "start"]`.


### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `web-portal-nextjs/Dockerfile` | dockerfile | 6 | 1 |
| `web-portal-nextjs/package.json` | json | 9 | 1 |
| `web-portal-nextjs/src/CheckoutPage.tsx` | tsx | 15 | 1 |

### Detailed Business Use Cases
#### UC-008: UI Workflow: Checkout Page
- **Trigger:** `Frontend Component `CheckoutPage.tsx`` (`web-portal-nextjs/src/CheckoutPage.tsx`)
- **Actors:** End User (Browser)
- **Pre-Conditions:** User session active in Web Portal
- **Main Flow:**
1. Render UI component `CheckoutPage.tsx` and invoke backend APIs
- **Alternate / Exception Flows:** Display validation or network error state on API failure
- **Post-Conditions:** Invokes outbound API via `fetch`
- **Data Entities:** None
- **End-to-End Call Trace (Entry → Leaf Statements):**
  - `web-portal-nextjs.CheckoutPage` (UI / Presentation Layer, `web-portal-nextjs/src/CheckoutPage.tsx:3–15`) **[LEAF]**    - L4 [`assign`] Computes/assigns `const [amount, setAmount]` using `useState`
    - L14 [`return`] Returns result to caller: return <button onClick={submitCheckout}>Submit Order</button>;
- **Terminal / Side-Effect Statements Executed:**
  - `web-portal-nextjs.CheckoutPage` L14 [return]: Returns result to caller: return <button onClick={submitCheckout}>Submit Order</button>;

```mermaid
sequenceDiagram
    participant Actor as End User (Browser)
    participant Entry as web-portal-nextjs
    Actor->>Entry: Frontend Component `CheckoutPage.tsx`
    Note over Entry: Render UI component `CheckoutPage.tsx` and invoke backend AP
    Entry-->>Actor: Response
```
#### UC-013: Container Runtime: Web Portal Nextjs
- **Trigger:** `Docker ENTRYPOINT/CMD `["npm", "start"]`` (`web-portal-nextjs/Dockerfile`)
- **Actors:** Container Orchestrator / Runtime
- **Pre-Conditions:** Base image `node:20-alpine@sha256:5555555555555555555555555555555555555555555555555555555555555555` built and healthy
- **Main Flow:**
1. Start container `web-portal-nextjs` with `["npm", "start"]`
- **Alternate / Exception Flows:** Container exits non-zero and triggers orchestrator restart policy
- **Post-Conditions:** Exposes ports 3000
- **Data Entities:** None

```mermaid
sequenceDiagram
    participant Actor as Container Orchestrator / Runtime
    participant Entry as web-portal-nextjs
    Actor->>Entry: Docker ENTRYPOINT/CMD `["npm", "start"]`
    Note over Entry: Start container `web-portal-nextjs` with `["npm", "start"]`
    Entry-->>Actor: Response
```

### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
| `web-portal-nextjs/package.json` | `name` | `web-portal-nextjs` | json |
| `web-portal-nextjs/package.json` | `version` | `1.0.0` | json |
| `web-portal-nextjs/package.json` | `dependencies.next` | `14.2.5` | json |
| `web-portal-nextjs/package.json` | `dependencies.react` | `18.3.1` | json |
| `web-portal-nextjs/package.json` | `dependencies.axios` | `1.7.7` | json |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `web-portal-nextjs/package.json` (json)
`web-portal-nextjs/package.json` is a 9-line `json` file belonging to module `web-portal-nextjs`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = web-portal-nextjs
version = 1.0.0
dependencies.next = 14.2.5
dependencies.react = 18.3.1
dependencies.axios = 1.7.7
```
#### File: `web-portal-nextjs/src/CheckoutPage.tsx` (tsx)
`web-portal-nextjs/src/CheckoutPage.tsx` is a 15-line `tsx` file belonging to module `web-portal-nextjs`. It uses React/Next.js and fulfills the architectural role(s) of UI_Component. It defines 0 class(es)/type(s), 2 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import React, { useState } from "react";`

##### Function/Method: `web-portal-nextjs.CheckoutPage` (Lines 3–15, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Checkout Page** by orchestrating `JSON.stringify`, `fetch`, `res.json`, `useState`.
- **Signature & Contract:** Public `tsx` routine `CheckoutPage` (lines 3–15, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `JSON.stringify`, `fetch`, `res.json`, `useState`.- **Side Effects & Post-Conditions:** Calls external apis via `fetch`.
```tsx
   3 | export function CheckoutPage() {
   4 |   const [amount, setAmount] = useState(100);
   5 | 
   6 |   async function submitCheckout() {
   7 |     const res = await fetch("/v1/checkout", {
   8 |       method: "POST",
   9 |       body: JSON.stringify({ amount }),
  10 |     });
  11 |     return res.json();
  12 |   }
  13 | 
  14 |   return <button onClick={submitCheckout}>Submit Order</button>;
  15 | }
```
##### Function/Method: `web-portal-nextjs.submitCheckout` (Lines 6–12, CC=1)
- **Business & Architectural Role:** Frontend UI Component / User Interaction Handler
- **Purpose:** Implements **Submit Checkout** by orchestrating `JSON.stringify`, `fetch`, `res.json`.
- **Signature & Contract:** Public asynchronous `tsx` routine `submitCheckout` (lines 6–12, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `JSON.stringify`, `fetch`, `res.json`.- **Side Effects & Post-Conditions:** Calls external apis via `fetch`.
```tsx
   6 |   async function submitCheckout() {
   7 |     const res = await fetch("/v1/checkout", {
   8 |       method: "POST",
   9 |       body: JSON.stringify({ amount }),
  10 |     });
  11 |     return res.json();
  12 |   }
```


---
