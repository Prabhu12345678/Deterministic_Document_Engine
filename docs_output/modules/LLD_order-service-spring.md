# Low-Level Design (LLD): sample_repo (order-service-spring)

- **Git HEAD Commit:** `Non-Git Snapshot`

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
