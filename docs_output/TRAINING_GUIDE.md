# Developer Training & Onboarding Guide: sample_repo

- **Modules:** 7 | **Source Files:** 21 | **Business Use Cases:** 13 | **Confidence Score:** **92.09%**

---

## 1. Recommended Day-1 Reading Order
1. **Architecture Big Picture:** Read `HLD.html` (or `HLD.md`) for the system overview, UML Use Case, ER/Table, and Component diagrams.
2. **Core Entry Points & APIs:** Start with these highest-impact modules (ranked by Knowledge Graph centrality & blast radius):
- **`order-service-spring`** (dockerfile, java, xml · Apache Kafka, Config (XML), Docker, Hibernate/JPA, Spring Boot · 4 files · Blast Radius: 67)
- **`fraud-service-fastapi`** (dockerfile, python · Celery, Docker, FastAPI, SQLAlchemy · 2 files · Blast Radius: 63)
- **`gateway-go`** (dockerfile, go · Docker, GORM, Gin · 2 files · Blast Radius: 50)
- **`web-portal-nextjs`** (dockerfile, json, tsx · Config (JSON), Docker, React/Next.js · 3 files · Blast Radius: 44)
- **`billing-service-dotnet`** (csharp, dockerfile, xml · ASP.NET Core, Config (XML), Docker, Entity Framework Core · 3 files · Blast Radius: 41)
- **`infra`** (bash, hcl, json, sql, yaml · Config (JSON), Kubernetes, SQLGlot, Terraform · 5 files · Blast Radius: 21)
- **`root`** (docker_compose, yaml · Docker Compose · 2 files · Blast Radius: 4)

3. **Data Model & Lifecycles:** Inspect the ER diagram and database entities: BillingController, BillingDbContext, Class_9, FraudCheckRequest, OrderEntity, RouteAudit, archive_settled_orders, fraud_assessments, orders.
4. **Module Deep Dives:** Open the individual module LLDs under `modules/`.

---

## 2. Core Business Rules Every Engineer Must Know

| Rule ID | Module | Plain-English Policy | Source |
| :--- | :--- | :--- | :--- |
| `BR-001` | `billing-service-dotnet` | Reject request when amount is zero or negative — Error: "Invoice amount must be positive". | `billing-service-dotnet/BillingController.cs:29` |
| `BR-002` | `fraud-service-fastapi` | Reject request when payload.amount exceeds 100000 — Error: "Exceeds single-transaction threshold". | `fraud-service-fastapi/main.py:30` |
| `BR-003` | `fraud-service-fastapi` | Input field `order_id` (str) must satisfy `min_length=4`. | `fraud-service-fastapi/main.py:11` |
| `BR-004` | `fraud-service-fastapi` | Input field `amount` (float) must satisfy `gt=0`. | `fraud-service-fastapi/main.py:12` |
| `BR-005` | `fraud-service-fastapi` | Input field `country_code` (str) must satisfy `max_length=2`. | `fraud-service-fastapi/main.py:13` |
| `BR-006` | `order-service-spring` | Reject request when request.amount is zero or negative — Error: "Order amount must be positive". | `order-service-spring/src/main/java/com/fintech/order/OrderController.java:27` |



---

## 3. Complexity & Risk Hotspots (Handle With Extra Care)

- Container/supply-chain risk: Unpinned Docker base image 'python:3.11-slim' without '@sha256:' digest in fraud-service-fastapi/Dockerfile



---

## 4. Role-Based Onboarding Tracks

### Backend / API Engineer
- Start with API module(s): billing-service-dotnet, fraud-service-fastapi, gateway-go, order-service-spring.
- Review 6 lifted business rule(s) and data entities: BillingController, BillingDbContext, Class_9, FraudCheckRequest, OrderEntity, RouteAudit, archive_settled_orders, fraud_assessments.
- Walk the Guided Call-Trace Labs below from HTTP trigger to leaf DB/return statements.


### Frontend / UI Engineer
- Inspect UI module(s): web-portal-nextjs.
- Review USER_MANUAL.html for user-facing workflows, form rules, and validation messages.


### DevOps / SRE
- Review 5 Dockerfile(s) and 1 Compose file(s) in HLD.html.
- Verify required environment variables: none explicitly referenced.
- Address 1 container/supply-chain finding(s) listed in Hotspots.


### QA & Support
- Use USER_MANUAL.html Section 6 for exact validation error messages and FAQs.
- Prioritize regression tests around high-complexity functions listed in Section 3.




---

## 5. Guided Call-Trace Labs (Entry → Leaf Statement)

### Lab 1: UC-001: Generate Invoice
- **Trigger:** `POST /api/billing/invoice` (`billing-service-dotnet/BillingController.cs`)
- **Walk these exact code frames:**
1. `billing-service-dotnet.BillingController.GenerateInvoice (Controller / API Layer, billing-service-dotnet/BillingController.cs:25–35)`


- **Verify terminal/leaf outcome:** `billing-service-dotnet.BillingController.GenerateInvoice` L29 [validation]: Validates input/precondition: if (amount <= 0)


### Lab 2: UC-002: Evaluate Transaction
- **Trigger:** `POST /v1/fraud/evaluate` (`fraud-service-fastapi/main.py`)
- **Walk these exact code frames:**
1. `fraud-service-fastapi.evaluate_transaction (Controller / API Layer, fraud-service-fastapi/main.py:28–35)`
1. `fraud-service-fastapi.compute_risk_score (Controller / API Layer, fraud-service-fastapi/main.py:38–42)`


- **Verify terminal/leaf outcome:** `fraud-service-fastapi.evaluate_transaction` L30 [validation]: Validates input/precondition: if payload.amount > 100000:


### Lab 3: UC-003: Process Celery.publish Verdict Task
- **Trigger:** `RABBITMQ topic `celery.publish_verdict_task`` (`fraud-service-fastapi/main.py`)
- **Walk these exact code frames:**
1. `fraud-service-fastapi.publish_verdict_task (Controller / API Layer, fraud-service-fastapi/main.py:46–49)`


- **Verify terminal/leaf outcome:** `fraud-service-fastapi.publish_verdict_task` L49 [return]: Returns result to caller: return True


### Lab 4: UC-004: Health Check
- **Trigger:** `GET /health` (`gateway-go/main.go`)
- **Walk these exact code frames:**
1. `gateway-go.HealthCheck (Controller / API Layer, gateway-go/main.go:15–17)`



### Lab 5: UC-005: Route Checkout
- **Trigger:** `POST /v1/checkout` (`gateway-go/main.go`)
- **Walk these exact code frames:**
1. `gateway-go.RouteCheckout (Controller / API Layer, gateway-go/main.go:20–23)`





---

## 6. Knowledge-Check Quiz (Generated From Live Codebase)

**Q1. Which HTTP endpoint triggers the 'Generate Invoice' use case in `billing-service-dotnet`?**
> **Answer:** `POST /api/billing/invoice` implemented in `billing-service-dotnet/BillingController.cs` (Actors: Authenticated Actor (BillingAdmin)).

**Q2. Which HTTP endpoint triggers the 'Evaluate Transaction' use case in `fraud-service-fastapi`?**
> **Answer:** `POST /v1/fraud/evaluate` implemented in `fraud-service-fastapi/main.py` (Actors: Authenticated Actor (get_current_user)).

**Q3. What condition triggers business rule `BR-001` in `billing-service-dotnet`?**
> **Answer:** Reject request when amount is zero or negative — Error: "Invoice amount must be positive". (Source: `billing-service-dotnet/BillingController.cs:29`).

**Q4. What condition triggers business rule `BR-002` in `fraud-service-fastapi`?**
> **Answer:** Reject request when payload.amount exceeds 100000 — Error: "Exceeds single-transaction threshold". (Source: `fraud-service-fastapi/main.py:30`).

**Q5. What condition triggers business rule `BR-003` in `fraud-service-fastapi`?**
> **Answer:** Input field `order_id` (str) must satisfy `min_length=4`. (Source: `fraud-service-fastapi/main.py:11`).

**Q6. What state transition is defined for entity `orders`?**
> **Answer:** `SETTLED` → `ARCHIVED` triggered by `SQL UPDATE in infra/schema.sql`.

**Q7. What is the primary business capability of module `order-service-spring`?**
> **Answer:** Order Capture & Settlement Orchestration.

**Q8. What is the primary business capability of module `fraud-service-fastapi`?**
> **Answer:** Automated Fraud Scoring & Risk Verdicting.
