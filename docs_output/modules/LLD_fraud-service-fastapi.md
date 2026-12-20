# Low-Level Design (LLD): sample_repo (fraud-service-fastapi)

- **Git HEAD Commit:** `Non-Git Snapshot`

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
