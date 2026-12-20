# High-Level Design (HLD): sample_repo

## 1. Executive System Overview, Business Purpose & Layer Architecture
Static reverse-analysis of `sample_repo` reveals a business domain centered on BillingController, BillingDbContext, Class_9, FraudCheckRequest, OrderEntity, RouteAudit, archive_settled_orders, fraud_assessments, delivering capabilities including: Generate Invoice, Evaluate Transaction, Process Celery.publish Verdict Task, Health Check, Route Checkout, Submit Order, Process Fraud.verdicts, UI Workflow: Checkout Page, Container Runtime: Billing Service Dotnet, Container Runtime: Fraud Service Fastapi.

The `sample_repo` repository is a polyglot, containerized enterprise system comprising 7 logical service module(s) across 21 analyzed file(s) using bash, csharp, docker_compose, dockerfile, go, hcl, java, json, python, sql, tsx, xml, yaml. It leverages ASP.NET Core, Apache Kafka, Celery, Config (JSON), Config (XML), Docker, Docker Compose, Entity Framework Core, FastAPI, GORM, Gin, Hibernate/JPA, Kubernetes, React/Next.js, SQLAlchemy, SQLGlot, Spring Boot, Terraform to implement 13 deterministic business use case(s), exposing 5 HTTP API endpoint(s), 2 asynchronous messaging channel(s), and 9 persisted database entity/table definition(s). The codebase snapshot is cryptographically attested by Master SHA-256 `31e2db86dafb214a75c442df1f33968e048e4af6a17f45a03bdb8d8f444e5608`.

- **Architectural Style:** Distributed Microservices & Event-Driven Architecture orchestrated via Docker Compose
- **UI / Presentation Layer (Frontend):** Comprises 1 UI component/page file(s) (web-portal-nextjs/src/CheckoutPage.tsx), rendering user interfaces and dispatching requests to middle-tier APIs.
- **Middle Tier & API Layer:** Exposes 5 HTTP endpoint(s) across middle-tier controllers/routes: POST /api/billing/invoice (billing-service-dotnet/BillingController.cs), POST /v1/fraud/evaluate (fraud-service-fastapi/main.py), GET /health (gateway-go/main.go), POST /v1/checkout (gateway-go/main.go), POST /v1/orders/submit (order-service-spring/src/main/java/com/fintech/order/OrderController.java).
- **Business & Service Layer:** Encompasses 1 business/service module file(s) (order-service-spring/src/main/java/com/fintech/order/OrderService.java) enforcing domain validations, guard rules, and workflow orchestration across 13 use case(s).
- **Data & Persistence Layer:** Manages 9 persisted database table/entity/procedure object(s): BillingController [entity], BillingDbContext [entity], Class_9 [entity], FraudCheckRequest [entity], OrderEntity [entity], RouteAudit [entity], archive_settled_orders [procedure], fraud_assessments [table], orders [table].
- **Security & Validation Posture:** Detected explicit role/authentication enforcement across 3 security pattern(s): Authenticated Actor (BillingAdmin), Authenticated Actor (get_current_user), Authenticated Actor (hasRole(). Input validation and guard clauses are statically verified per endpoint before state mutation.
- **Container & Supply-Chain Posture:** Analyzed 5 Dockerfile(s) (6 build stage(s): 5 SHA-256 pinned, 1 unpinned) and 1 Docker Compose topology file(s). Detected 1 supply-chain pinning risk(s) requiring `@sha256:` digest remediation.

---

## 2. Repository Snapshot & Integrity Summary
| Attribute | Value |
| :--- | :--- |
| **Repository** | `sample_repo` |
| **Git HEAD Commit** | `Non-Git Snapshot` |
| **Commit Timestamp (ISO)** | `Non-Git Snapshot` |
| **Graph Update Mode** | `FULL_INITIAL_BUILD` (Changed files: 21, Deleted: 0, Reused cached: 0) |
| **Affected Modules** | billing-service-dotnet, fraud-service-fastapi, gateway-go, infra, order-service-spring, root, web-portal-nextjs |
| **Overall Confidence Score** | **92.09%** |
| **Knowledge Graph Size** | 215 nodes / 377 edges |


### Module Inventory
| Module | Languages | Frameworks | Files |
| :--- | :--- | :--- | :---: |
| `billing-service-dotnet` | csharp, dockerfile, xml | ASP.NET Core, Config (XML), Docker, Entity Framework Core | 3 |
| `fraud-service-fastapi` | dockerfile, python | Celery, Docker, FastAPI, SQLAlchemy | 2 |
| `gateway-go` | dockerfile, go | Docker, GORM, Gin | 2 |
| `infra` | bash, hcl, json, sql, yaml | Config (JSON), Kubernetes, SQLGlot, Terraform | 5 |
| `order-service-spring` | dockerfile, java, xml | Apache Kafka, Config (XML), Docker, Hibernate/JPA, Spring Boot | 4 |
| `root` | docker_compose, yaml | Docker Compose | 2 |
| `web-portal-nextjs` | dockerfile, json, tsx | Config (JSON), Docker, React/Next.js | 3 |

---

## 3. Deterministic Confidence Score Breakdown
| Level / Target | Overall | Code→KG Line Coverage (50%) | KG→Doc Translation (50%) | Lines Captured | Hierarchy Translated |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Repository (`sample_repo`)** | **92.09%** | 84.17% | 100.0% | 367 / 436 | 47 / 47 |
| Module: `billing-service-dotnet` | 89.22% | 78.43% | 100.0% | 40 / 51 | 7 / 7 |
| Module: `fraud-service-fastapi` | 83.03% | 66.07% | 100.0% | 37 / 56 | 8 / 8 |
| Module: `gateway-go` | 81.43% | 62.86% | 100.0% | 22 / 35 | 9 / 9 |
| Module: `infra` | 94.07% | 88.14% | 100.0% | 52 / 59 | 11 / 11 |
| Module: `order-service-spring` | 91.59% | 83.17% | 100.0% | 84 / 101 | 10 / 10 |
| Module: `root` | 50.0% | 100.0% | 0.0% | 104 / 104 | 0 / 0 |
| Module: `web-portal-nextjs` | 96.66% | 93.33% | 100.0% | 28 / 30 | 2 / 2 |

### Verification Warnings & Supply-Chain Findings
- No verification warnings or supply-chain pinning risks detected.

---

## 4. Knowledge Graph Hierarchy & 6-Layer Reverse Analysis
### Business, Data & Configuration Hierarchy (Captured from Knowledge Graph)
| Hierarchy Domain | Mapped Entities (Count) | Sample Mapped Nodes |
| :--- | :---: | :--- |
| **Business** | 27 | APIEndpoint: GET /health, APIEndpoint: POST /api/billing/invoice, APIEndpoint: POST /v1/checkout, APIEndpoint: POST /v1/fraud/evaluate, APIEndpoint: POST /v1/orders/submit, BusinessRule: BR-001: Reject request when amount is zero or negative — Error: "Invoice amount must be  |
| **Data** | 16 | DatabaseEntity: BillingController, DatabaseEntity: BillingDbContext, DatabaseEntity: Class_9, DatabaseEntity: FraudCheckRequest, DatabaseEntity: OrderEntity, DatabaseEntity: RouteAudit |
| **Configuration** | 27 | DockerContainer: billing-service-dotnet, DockerContainer: fraud-service-fastapi, DockerContainer: gateway-go, DockerContainer: order-service-spring, DockerContainer: web-portal-nextjs, ExternalDependency: MassTransit |

### Architectural Layer Reverse-Analysis Matrix
| Architectural Layer | Mapped Components (Count) | Mapped Nodes |
| :--- | :---: | :--- |
| `Frontend` | 1 | File: web-portal-nextjs/src/CheckoutPage.tsx |
| `Middle_Tier_API` | 5 | APIEndpoint: GET /health, APIEndpoint: POST /api/billing/invoice, APIEndpoint: POST /v1/checkout, APIEndpoint: POST /v1/fraud/evaluate, APIEndpoint: POST /v1/orders/submit |
| `Business_Service` | 15 | BusinessUseCase: Container Runtime: Billing Service Dotnet, BusinessUseCase: Container Runtime: Fraud Service Fastapi, BusinessUseCase: Container Runtime: Gateway Go, BusinessUseCase: Container Runtime: Order Service Spring, BusinessUseCase: Container Runtime: Web Portal Nextjs, BusinessUseCase: Evaluate Transaction |
| `Data_Persistence` | 14 | DatabaseEntity: BillingController, DatabaseEntity: BillingDbContext, DatabaseEntity: Class_9, DatabaseEntity: FraudCheckRequest, DatabaseEntity: OrderEntity, DatabaseEntity: RouteAudit |
| `Enterprise_Messaging` | 2 | MessageTopic: celery.publish_verdict_task, MessageTopic: fraud.verdicts |
| `Configuration_Infra` | 14 | DockerContainer: billing-service-dotnet, DockerContainer: fraud-service-fastapi, DockerContainer: gateway-go, DockerContainer: order-service-spring, DockerContainer: web-portal-nextjs, File: billing-service-dotnet/BillingService.csproj |

### Domain Glossary & Business Ownership (`domain_glossary.yaml`)
| Service / Module | Business Capability |
| :--- | :--- |
| `order-service-spring` | Order Capture & Settlement Orchestration |
| `fraud-service-fastapi` | Automated Fraud Scoring & Risk Verdicting |
| `billing-service-dotnet` | Merchant Invoicing & Ledger Persistence |
| `gateway-go` | Edge API Gateway & Checkout Routing |
| `web-portal-nextjs` | Customer-Facing Checkout Web Portal |
| Technical Term | Business Name | Owner | SLA |
| :--- | :--- | :--- | :--- |
| `orders` | Customer Payment Order | Order Fulfillment Squad | 99.95% availability, p99 < 250ms |
| `fraud_assessments` | Real-Time Transaction Fraud Assessment | Risk & Trust Team | p99 < 150ms scoring latency |

### Lifted Business Rules & Decision Tables (Grouped by Module)
#### Module: `billing-service-dotnet` (1 rule(s))
| Rule ID | Type | Business Rule (Plain English) | Source |
| :--- | :--- | :--- | :--- |
| `BR-001` | threshold | Reject request when amount is zero or negative — Error: "Invoice amount must be positive". | `billing-service-dotnet/BillingController.cs:29` |
#### Module: `fraud-service-fastapi` (4 rule(s))
| Rule ID | Type | Business Rule (Plain English) | Source |
| :--- | :--- | :--- | :--- |
| `BR-002` | threshold | Reject request when payload.amount exceeds 100000 — Error: "Exceeds single-transaction threshold". | `fraud-service-fastapi/main.py:30` |
| `BR-003` | validation | Input field `order_id` (str) must satisfy `min_length=4`. | `fraud-service-fastapi/main.py:11` |
| `BR-004` | validation | Input field `amount` (float) must satisfy `gt=0`. | `fraud-service-fastapi/main.py:12` |
| `BR-005` | validation | Input field `country_code` (str) must satisfy `max_length=2`. | `fraud-service-fastapi/main.py:13` |
#### Module: `order-service-spring` (1 rule(s))
| Rule ID | Type | Business Rule (Plain English) | Source |
| :--- | :--- | :--- | :--- |
| `BR-006` | threshold | Reject request when request.amount is zero or negative — Error: "Order amount must be positive". | `order-service-spring/src/main/java/com/fintech/order/OrderController.java:27` |

### UML Use Case Diagram
```mermaid
flowchart LR
    subgraph System["sample_repo"]
        UC_001(["UC-001: Generate Invoice"])
        UC_002(["UC-002: Evaluate Transaction"])
        UC_003(["UC-003: Process Celery.publish Verdict Task"])
        UC_004(["UC-004: Health Check"])
        UC_005(["UC-005: Route Checkout"])
        UC_006(["UC-006: Submit Order"])
        UC_007(["UC-007: Process Fraud.verdicts"])
        UC_008(["UC-008: UI Workflow: Checkout Page"])
    end
    actor_Authenticated_Actor__Billing["Actor: Authenticated Actor (BillingAdmi"]
    actor_Authenticated_Actor__Billing --> UC_001
    actor_Authenticated_Actor__get_cur["Actor: Authenticated Actor (get_current"]
    actor_Authenticated_Actor__get_cur --> UC_002
    actor_Message_Broker___Async_Produ["Actor: Message Broker / Async Producer"]
    actor_Message_Broker___Async_Produ --> UC_003
    actor_External_Client___System_Cal["Actor: External Client / System Caller"]
    actor_External_Client___System_Cal --> UC_004
    actor_External_Client___System_Cal --> UC_005
    actor_Authenticated_Actor__hasRole["Actor: Authenticated Actor (hasRole()"]
    actor_Authenticated_Actor__hasRole --> UC_006
    actor_Message_Broker___Async_Produ --> UC_007
    actor_End_User__Browser_["Actor: End User (Browser)"]
    actor_End_User__Browser_ --> UC_008
```

### UML ER / Database Table Diagram
```mermaid
erDiagram
    BILLINGCONTROLLER {
        string kind "entity"
        string source "BillingController.cs"
    }
    BILLINGDBCONTEXT {
        string kind "entity"
        string source "BillingController.cs"
    }
    CLASS_9 {
        string kind "entity"
        string source "main.go"
    }
    FRAUDCHECKREQUEST {
        string kind "entity"
        string source "main.py"
    }
    ORDERENTITY {
        string kind "entity"
        string source "OrderService.java"
    }
    ROUTEAUDIT {
        string kind "entity"
        string source "main.go"
    }
    ARCHIVE_SETTLED_ORDERS {
        string kind "procedure"
        string source "schema.sql"
    }
    FRAUD_ASSESSMENTS {
        string kind "table"
        string source "schema.sql"
    }
    ORDERS {
        string kind "table"
        string source "schema.sql"
    }
    ORDERS ||--o{ FRAUDCHECKREQUEST : "assesses"
    ORDERS ||--o{ FRAUD_ASSESSMENTS : "assesses"
```

### Entity Lifecycle State Diagram
```mermaid
stateDiagram-v2
    SETTLED --> ARCHIVED : orders
```
| Entity | From State | To State | Trigger |
| :--- | :--- | :--- | :--- |
| `orders` | `SETTLED` | `ARCHIVED` | `SQL UPDATE in infra/schema.sql` |

### Cross-Service Journey Sequence Diagrams
#### Journey: `UC-002`
```mermaid
sequenceDiagram
    %% Cross-Service Journey: UC-002 (Evaluate Transaction)
    Authenticated_Actor__get->>fraud_service_fastapi: POST /v1/fraud/evaluate
    fraud_service_fastapi->>order_service_spring: EVENT fraud.verdicts
```
#### Journey: `UC-003`
```mermaid
sequenceDiagram
    %% Cross-Service Journey: UC-003 (Process Celery.publish Verdict Task)
    Message_Broker___Async_P->>fraud_service_fastapi: RABBITMQ topic `celery.publish_verdict_task`
    fraud_service_fastapi->>order_service_spring: EVENT fraud.verdicts
```
#### Journey: `UC-004`
```mermaid
sequenceDiagram
    %% Cross-Service Journey: UC-004 (Health Check)
    External_Client___System->>gateway_go: GET /health
    gateway_go->>order_service_spring: HTTP POST /v1/orders/submit
```
#### Journey: `UC-005`
```mermaid
sequenceDiagram
    %% Cross-Service Journey: UC-005 (Route Checkout)
    External_Client___System->>gateway_go: POST /v1/checkout
    gateway_go->>order_service_spring: HTTP POST /v1/orders/submit
```
#### Journey: `UC-006`
```mermaid
sequenceDiagram
    %% Cross-Service Journey: UC-006 (Submit Order)
    Authenticated_Actor__has->>order_service_spring: POST /v1/orders/submit
    order_service_spring->>Broker: PUBLISH order.created
```
#### Journey: `UC-007`
```mermaid
sequenceDiagram
    %% Cross-Service Journey: UC-007 (Process Fraud.verdicts)
    Message_Broker___Async_P->>order_service_spring: KAFKA topic `fraud.verdicts`
    order_service_spring->>Broker: PUBLISH order.created
```
#### Journey: `UC-008`
```mermaid
sequenceDiagram
    %% Cross-Service Journey: UC-008 (UI Workflow: Checkout Page)
    End_User__Browser_->>web_portal_nextjs: Frontend Component `CheckoutPage.tsx`
    web_portal_nextjs->>gateway_go: HTTP POST /v1/checkout
```
#### Journey: `UC-010`
```mermaid
sequenceDiagram
    %% Cross-Service Journey: UC-010 (Container Runtime: Fraud Service Fastapi)
    Container_Orchestrator__->>fraud_service_fastapi: Docker ENTRYPOINT/CMD `["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]`
    fraud_service_fastapi->>order_service_spring: EVENT fraud.verdicts
```
#### Journey: `UC-011`
```mermaid
sequenceDiagram
    %% Cross-Service Journey: UC-011 (Container Runtime: Gateway Go)
    Container_Orchestrator__->>gateway_go: Docker ENTRYPOINT/CMD `["/app/gateway"]`
    gateway_go->>order_service_spring: HTTP POST /v1/orders/submit
```
#### Journey: `UC-012`
```mermaid
sequenceDiagram
    %% Cross-Service Journey: UC-012 (Container Runtime: Order Service Spring)
    Container_Orchestrator__->>order_service_spring: Docker ENTRYPOINT/CMD `["java", "-jar", "app.jar"]`
    order_service_spring->>Broker: PUBLISH order.created
```
#### Journey: `UC-013`
```mermaid
sequenceDiagram
    %% Cross-Service Journey: UC-013 (Container Runtime: Web Portal Nextjs)
    Container_Orchestrator__->>web_portal_nextjs: Docker ENTRYPOINT/CMD `["npm", "start"]`
    web_portal_nextjs->>gateway_go: HTTP POST /v1/checkout
```

---

## 5. System Component Architecture
```mermaid
flowchart LR
    %% System Component Architecture (HLD)
    billing_service_dotnet["billing-service-dotnet<br/>(ASP.NET Core, Config (XML))"]
    fraud_service_fastapi["fraud-service-fastapi<br/>(Celery, Docker)"]
    gateway_go["gateway-go<br/>(Docker, GORM)"]
    infra["infra<br/>(Config (JSON), Kubernetes)"]
    order_service_spring["order-service-spring<br/>(Apache Kafka, Config (XML))"]
    root["root<br/>(Docker Compose)"]
    web_portal_nextjs["web-portal-nextjs<br/>(Config (JSON), Docker)"]
    BillingController[("BillingController")]
    billing_service_dotnet -->|MAPS_TO_TABLE| BillingController
    BillingDbContext[("BillingDbContext")]
    billing_service_dotnet -->|MAPS_TO_TABLE| BillingDbContext
    FraudCheckRequest[("FraudCheckRequest")]
    fraud_service_fastapi -->|MAPS_TO_TABLE| FraudCheckRequest
    celery_publish_verdict_task{{"celery.publish_verdict_task"}}
    fraud_service_fastapi -->|CONSUMES_EVENT| celery_publish_verdict_task
    Class_9[("Class_9")]
    gateway_go -->|MAPS_TO_TABLE| Class_9
    RouteAudit[("RouteAudit")]
    gateway_go -->|MAPS_TO_TABLE| RouteAudit
    archive_settled_orders[("archive_settled_orders")]
    infra -->|MAPS_TO_TABLE| archive_settled_orders
    fraud_assessments[("fraud_assessments")]
    infra -->|MAPS_TO_TABLE| fraud_assessments
    orders[("orders")]
    infra -->|MAPS_TO_TABLE| orders
    OrderEntity[("OrderEntity")]
    order_service_spring -->|MAPS_TO_TABLE| OrderEntity
    fraud_verdicts{{"fraud.verdicts"}}
    order_service_spring -->|CONSUMES_EVENT| fraud_verdicts
```

---

## 6. Container & Deployment Topology
```mermaid
flowchart TD
    %% Container & Deployment Topology
    billing_service_dotnet["billing-service-dotnet<br/>ports: 5000:5000<br/>UNPINNED"]
    billing_service_dotnet -->|depends_on| postgres
    fraud_service_fastapi["fraud-service-fastapi<br/>ports: 8001:8001<br/>UNPINNED"]
    fraud_service_fastapi -->|depends_on| postgres
    fraud_service_fastapi -->|depends_on| kafka
    gateway_go["gateway-go<br/>ports: 8088:8088<br/>UNPINNED"]
    gateway_go -->|depends_on| order_service_spring
    gateway_go -->|depends_on| fraud_service_fastapi
    kafka["kafka<br/>ports: 9092:9092<br/>PINNED"]
    order_service_spring["order-service-spring<br/>ports: 8080:8080<br/>UNPINNED"]
    order_service_spring -->|depends_on| postgres
    order_service_spring -->|depends_on| kafka
    postgres["postgres<br/>ports: 5432:5432<br/>PINNED"]
    web_portal_nextjs["web-portal-nextjs<br/>ports: 3000:3000<br/>UNPINNED"]
    web_portal_nextjs -->|depends_on| gateway_go
    img_mcr_microsoft_com_dotnet_aspnet_8_0_["mcr.microsoft.com/dotnet/aspnet:8.0@sha256:3333333333333333333333333333333333333333333333333333333333333333<br/>sha256:333333333333..."]
    billing_service_dotnet -.->|FROM| img_mcr_microsoft_com_dotnet_aspnet_8_0_
    img_python_3_11_slim["python:3.11-slim<br/>NO_SHA256"]
    fraud_service_fastapi -.->|FROM| img_python_3_11_slim
    img_golang_1_22_alpine_sha256_4444444444["golang:1.22-alpine@sha256:4444444444444444444444444444444444444444444444444444444444444444<br/>sha256:444444444444..."]
    gateway_go -.->|FROM| img_golang_1_22_alpine_sha256_4444444444
    img_maven_3_9_eclipse_temurin_21_sha256_["maven:3.9-eclipse-temurin-21@sha256:1111111111111111111111111111111111111111111111111111111111111111<br/>sha256:111111111111..."]
    order_service_spring -.->|FROM| img_maven_3_9_eclipse_temurin_21_sha256_
    img_eclipse_temurin_21_jre_alpine_sha256["eclipse-temurin:21-jre-alpine@sha256:2222222222222222222222222222222222222222222222222222222222222222<br/>sha256:222222222222..."]
    order_service_spring -.->|FROM| img_eclipse_temurin_21_jre_alpine_sha256
    img_node_20_alpine_sha256_55555555555555["node:20-alpine@sha256:5555555555555555555555555555555555555555555555555555555555555555<br/>sha256:555555555555..."]
    web_portal_nextjs -.->|FROM| img_node_20_alpine_sha256_55555555555555
```

### Dockerfile & Base Image Inventory
| Dockerfile | Stage | Base Image | Pinned | Exposed Ports |
| :--- | :--- | :--- | :---: | :--- |
| `billing-service-dotnet/Dockerfile` | `stage_0` | `mcr.microsoft.com/dotnet/aspnet:8.0@sha256:3333333333333333333333333333333333333333333333333333333333333333` | YES | 5000 |
| `fraud-service-fastapi/Dockerfile` | `stage_0` | `python:3.11-slim` | NO | 8001 |
| `gateway-go/Dockerfile` | `stage_0` | `golang:1.22-alpine@sha256:4444444444444444444444444444444444444444444444444444444444444444` | YES | 8088 |
| `order-service-spring/Dockerfile` | `builder` | `maven:3.9-eclipse-temurin-21@sha256:1111111111111111111111111111111111111111111111111111111111111111` | YES | - |
| `order-service-spring/Dockerfile` | `runtime` | `eclipse-temurin:21-jre-alpine@sha256:2222222222222222222222222222222222222222222222222222222222222222` | YES | 8080 |
| `web-portal-nextjs/Dockerfile` | `stage_0` | `node:20-alpine@sha256:5555555555555555555555555555555555555555555555555555555555555555` | YES | 3000 |

### Docker Compose Service Topology
**Compose File:** `docker-compose.yml`| Service | Image / Build | Ports | Networks | Depends On | Pinned |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `billing-service-dotnet` | `build:./billing-service-dotnet` | 5000:5000 | core-net | postgres | NO |
| `fraud-service-fastapi` | `build:./fraud-service-fastapi` | 8001:8001 | core-net | postgres, kafka | NO |
| `gateway-go` | `build:./gateway-go` | 8088:8088 | core-net | order-service-spring, fraud-service-fastapi | NO |
| `kafka` | `bitnami/kafka:3.7@sha256:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb` | 9092:9092 | core-net | - | YES |
| `order-service-spring` | `build:./order-service-spring` | 8080:8080 | core-net | postgres, kafka | NO |
| `postgres` | `postgres:16-alpine@sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa` | 5432:5432 | core-net | - | YES |
| `web-portal-nextjs` | `build:./web-portal-nextjs` | 3000:3000 | core-net | gateway-go | NO |

---

## 7. End-to-End Business & Data Flow Walkthroughs
- **UC-001 (Generate Invoice) [Translation Confidence: 85.13%]:** Triggered by `POST /api/billing/invoice` from Authenticated Actor (BillingAdmin), execution flows through `billing-service-dotnet` touching entity/table `BillingController, BillingDbContext`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `_db.SaveChanges` in `GenerateInvoice`.
- **UC-002 (Evaluate Transaction) [Translation Confidence: 80.61%]:** Triggered by `POST /v1/fraud/evaluate` from Authenticated Actor (get_current_user), execution flows through `fraud-service-fastapi` touching entity/table `FraudCheckRequest` while calling `HTTPException` and publishing `publish_verdict_task.delay`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `publish_verdict_task.delay` in `evaluate_transaction`.
- **UC-003 (Process Celery.publish Verdict Task) [Translation Confidence: 80.61%]:** Triggered by `RABBITMQ topic `celery.publish_verdict_task`` from Message Broker / Async Producer, execution flows through `fraud-service-fastapi` touching entity/table `FraudCheckRequest` and publishing `kafka_producer.publish`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Domain event published via `kafka_producer.publish` in `publish_verdict_task`.
- **UC-004 (Health Check) [Translation Confidence: 78.34%]:** Triggered by `GET /health` from External Client / System Caller, execution flows through `gateway-go` touching entity/table `Class_9, RouteAudit`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Returns deterministic response to caller.
- **UC-005 (Route Checkout) [Translation Confidence: 78.34%]:** Triggered by `POST /v1/checkout` from External Client / System Caller, execution flows through `gateway-go` touching entity/table `Class_9, RouteAudit` while calling `http.Post`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: Outbound API call `http.Post` from `RouteCheckout`.
- **UC-006 (Submit Order) [Translation Confidence: 87.5%]:** Triggered by `POST /v1/orders/submit` from Authenticated Actor (hasRole(), execution flows through `order-service-spring` touching entity/table `OrderEntity` and publishing `kafkaTemplate.send`. Pre-conditions: Schema/field constraint on parameter: @Valid OrderRequest request. Post-conditions: Domain event published via `kafkaTemplate.send` in `createOrder`.
- **UC-007 (Process Fraud.verdicts) [Translation Confidence: 87.5%]:** Triggered by `KAFKA topic `fraud.verdicts`` from Message Broker / Async Producer, execution flows through `order-service-spring` touching entity/table `OrderEntity`. Pre-conditions: Caller reaches entry trigger with valid payload/context. Post-conditions: State mutation via `orderRepository.updateStatus` in `updateOrderStatus`.
- **UC-008 (UI Workflow: Checkout Page) [Translation Confidence: 93.34%]:** Triggered by `Frontend Component `CheckoutPage.tsx`` from End User (Browser), execution flows through `web-portal-nextjs` while calling `fetch`. Pre-conditions: User session active in Web Portal. Post-conditions: Invokes outbound API via `fetch`.
- **UC-009 (Container Runtime: Billing Service Dotnet) [Translation Confidence: 100.0%]:** Triggered by `Docker ENTRYPOINT/CMD `["dotnet", "BillingService.dll"]`` from Container Orchestrator / Runtime, execution flows through `billing-service-dotnet`. Pre-conditions: Base image `mcr.microsoft.com/dotnet/aspnet:8.0@sha256:3333333333333333333333333333333333333333333333333333333333333333` built and healthy. Post-conditions: Exposes ports 5000.
- **UC-010 (Container Runtime: Fraud Service Fastapi) [Translation Confidence: 100.0%]:** Triggered by `Docker ENTRYPOINT/CMD `["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]`` from Container Orchestrator / Runtime, execution flows through `fraud-service-fastapi`. Pre-conditions: Base image `python:3.11-slim` built and healthy. Post-conditions: Exposes ports 8001.
- **UC-011 (Container Runtime: Gateway Go) [Translation Confidence: 100.0%]:** Triggered by `Docker ENTRYPOINT/CMD `["/app/gateway"]`` from Container Orchestrator / Runtime, execution flows through `gateway-go`. Pre-conditions: Base image `golang:1.22-alpine@sha256:4444444444444444444444444444444444444444444444444444444444444444` built and healthy. Post-conditions: Exposes ports 8088.
- **UC-012 (Container Runtime: Order Service Spring) [Translation Confidence: 100.0%]:** Triggered by `Docker ENTRYPOINT/CMD `["java", "-jar", "app.jar"]`` from Container Orchestrator / Runtime, execution flows through `order-service-spring`. Pre-conditions: Base image `eclipse-temurin:21-jre-alpine@sha256:2222222222222222222222222222222222222222222222222222222222222222` built and healthy. Post-conditions: Exposes ports 8080.
- **UC-013 (Container Runtime: Web Portal Nextjs) [Translation Confidence: 100.0%]:** Triggered by `Docker ENTRYPOINT/CMD `["npm", "start"]`` from Container Orchestrator / Runtime, execution flows through `web-portal-nextjs`. Pre-conditions: Base image `node:20-alpine@sha256:5555555555555555555555555555555555555555555555555555555555555555` built and healthy. Post-conditions: Exposes ports 3000.

### Business Use-Case Catalog
| ID | Use Case | Module | Trigger | Actors | Confidence |
| :--- | :--- | :--- | :--- | :--- | :---: |
| `UC-001` | Generate Invoice | `billing-service-dotnet` | `POST /api/billing/invoice` | Authenticated Actor (BillingAdmin) | 85.13% |
| `UC-002` | Evaluate Transaction | `fraud-service-fastapi` | `POST /v1/fraud/evaluate` | Authenticated Actor (get_current_user) | 80.61% |
| `UC-003` | Process Celery.publish Verdict Task | `fraud-service-fastapi` | `RABBITMQ topic `celery.publish_verdict_task`` | Message Broker / Async Producer | 80.61% |
| `UC-004` | Health Check | `gateway-go` | `GET /health` | External Client / System Caller | 78.34% |
| `UC-005` | Route Checkout | `gateway-go` | `POST /v1/checkout` | External Client / System Caller | 78.34% |
| `UC-006` | Submit Order | `order-service-spring` | `POST /v1/orders/submit` | Authenticated Actor (hasRole() | 87.5% |
| `UC-007` | Process Fraud.verdicts | `order-service-spring` | `KAFKA topic `fraud.verdicts`` | Message Broker / Async Producer | 87.5% |
| `UC-008` | UI Workflow: Checkout Page | `web-portal-nextjs` | `Frontend Component `CheckoutPage.tsx`` | End User (Browser) | 93.34% |
| `UC-009` | Container Runtime: Billing Service Dotnet | `billing-service-dotnet` | `Docker ENTRYPOINT/CMD `["dotnet", "BillingService.dll"]`` | Container Orchestrator / Runtime | 100.0% |
| `UC-010` | Container Runtime: Fraud Service Fastapi | `fraud-service-fastapi` | `Docker ENTRYPOINT/CMD `["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]`` | Container Orchestrator / Runtime | 100.0% |
| `UC-011` | Container Runtime: Gateway Go | `gateway-go` | `Docker ENTRYPOINT/CMD `["/app/gateway"]`` | Container Orchestrator / Runtime | 100.0% |
| `UC-012` | Container Runtime: Order Service Spring | `order-service-spring` | `Docker ENTRYPOINT/CMD `["java", "-jar", "app.jar"]`` | Container Orchestrator / Runtime | 100.0% |
| `UC-013` | Container Runtime: Web Portal Nextjs | `web-portal-nextjs` | `Docker ENTRYPOINT/CMD `["npm", "start"]`` | Container Orchestrator / Runtime | 100.0% |

---

## 8. Appendix — Managed Service Onboarding Metrics
### Top PageRank Centrality Nodes
| Node ID | PageRank Score |
| :--- | :---: |
| `hierarchy:Configuration` | 0.05315 |
| `hierarchy:Business` | 0.04047 |
| `hierarchy:Data` | 0.0191 |
| `layer:Configuration_Infra` | 0.01861 |
| `layer:Business_Service` | 0.01724 |
| `layer:Data_Persistence` | 0.01647 |
| `stmt:order-service-spring/src/main/java/com/fintech/order/OrderService.java:createOrder:24:5` | 0.01255 |
| `stmt:fraud-service-fastapi/main.py:evaluate_transaction:35:4` | 0.011 |
| `stmt:billing-service-dotnet/BillingController.cs:GenerateInvoice:34:4` | 0.0108 |
| `stmt:order-service-spring/src/main/java/com/fintech/order/OrderService.java:createOrder:23:4` | 0.01078 |
| `stmt:fraud-service-fastapi/main.py:compute_risk_score:42:3` | 0.01007 |
| `stmt:order-service-spring/src/main/java/com/fintech/order/OrderService.java:updateOrderStatus:31:3` | 0.0099 |
| `stmt:order-service-spring/src/main/java/com/fintech/order/OrderController.java:submitOrder:30:3` | 0.00966 |
| `stmt:fraud-service-fastapi/main.py:evaluate_transaction:32:3` | 0.00888 |
| `stmt:billing-service-dotnet/BillingController.cs:GenerateInvoice:33:3` | 0.00872 |

### Module Blast Radius & Average Complexity
| Module | Blast Radius (Nodes) | Avg Max Cyclomatic Complexity |
| :--- | :---: | :---: |
| `billing-service-dotnet` | 41 | 1.33 |
| `fraud-service-fastapi` | 63 | 2.0 |
| `gateway-go` | 50 | 1.0 |
| `infra` | 21 | 1.0 |
| `order-service-spring` | 67 | 1.5 |
| `root` | 4 | 1.0 |
| `web-portal-nextjs` | 44 | 1.0 |
