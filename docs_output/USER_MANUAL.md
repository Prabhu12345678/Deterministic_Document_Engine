# End-User Manual: sample_repo

## 1. Welcome & Product Overview
Static reverse-analysis of `sample_repo` reveals a business domain centered on BillingController, BillingDbContext, Class_9, FraudCheckRequest, OrderEntity, RouteAudit, archive_settled_orders, fraud_assessments, delivering capabilities including: Generate Invoice, Evaluate Transaction, Process Celery.publish Verdict Task, Health Check, Route Checkout, Submit Order, Process Fraud.verdicts, UI Workflow: Checkout Page, Container Runtime: Billing Service Dotnet, Container Runtime: Fraud Service Fastapi.

- **Modules:** 7 | **User-Facing Workflows:** 8 | **Validation Rules:** 6

---

## 2. User Roles & Permissions
| Role / Actor | Workflows Accessible | Example Actions |
| :--- | :---: | :--- |
| **External Client / System Caller** | 2 | Health Check, Route Checkout |
| **Message Broker / Async Producer** | 2 | Process Celery.publish Verdict Task, Process Fraud.verdicts |
| **Authenticated Actor (BillingAdmin)** | 1 | Generate Invoice |
| **Authenticated Actor (get_current_user)** | 1 | Evaluate Transaction |
| **Authenticated Actor (hasRole()** | 1 | Submit Order |
| **End User (Browser)** | 1 | UI Workflow: Checkout Page |


---

## 3. Getting Started & Environment Setup

No explicit environment variable references detected.



**Health Check Endpoints:**
- `GET /health`



---

## 4. Feature & Workflow Guides

### UC-001: Generate Invoice
- **Who can use this:** Authenticated Actor (BillingAdmin)
- **How to start:** `POST /api/billing/invoice`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `billing-service-dotnet.BillingController.GenerateInvoice` (CC=1)

- **Expected Result:** State mutation via `_db.SaveChanges` in `GenerateInvoice`

- **Validation Rules to Know:**
- Reject request when amount is zero or negative — Error: "Invoice amount must be positive".



### UC-002: Evaluate Transaction
- **Who can use this:** Authenticated Actor (get_current_user)
- **How to start:** `POST /v1/fraud/evaluate`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `fraud-service-fastapi.evaluate_transaction` (CC=2)
1. Execute `fraud-service-fastapi.compute_risk_score` (CC=3)

- **Expected Result:** Domain event published via `publish_verdict_task.delay` in `evaluate_transaction`; Outbound API call `HTTPException` from `evaluate_transaction`; State mutation via `db_session.save` in `evaluate_transaction`

- **Validation Rules to Know:**
- Reject request when payload.amount exceeds 100000 — Error: "Exceeds single-transaction threshold".
- Input field `order_id` (str) must satisfy `min_length=4`.
- Input field `amount` (float) must satisfy `gt=0`.
- Input field `country_code` (str) must satisfy `max_length=2`.



### UC-003: Process Celery.publish Verdict Task
- **Who can use this:** Message Broker / Async Producer
- **How to start:** `RABBITMQ topic `celery.publish_verdict_task``
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `fraud-service-fastapi.publish_verdict_task` (CC=1)

- **Expected Result:** Domain event published via `kafka_producer.publish` in `publish_verdict_task`


### UC-004: Health Check
- **Who can use this:** External Client / System Caller
- **How to start:** `GET /health`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `gateway-go.HealthCheck` (CC=1)

- **Expected Result:** Returns deterministic response to caller


### UC-005: Route Checkout
- **Who can use this:** External Client / System Caller
- **How to start:** `POST /v1/checkout`
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `gateway-go.RouteCheckout` (CC=1)

- **Expected Result:** Outbound API call `http.Post` from `RouteCheckout`


### UC-006: Submit Order
- **Who can use this:** Authenticated Actor (hasRole()
- **How to start:** `POST /v1/orders/submit`
- **Before you begin:** Schema/field constraint on parameter: @Valid OrderRequest request
- **Steps:**
1. Execute `order-service-spring.OrderController.submitOrder` (CC=1)
1. Execute `order-service-spring.OrderService.createOrder` (CC=1)

- **Expected Result:** Domain event published via `kafkaTemplate.send` in `createOrder`; State mutation via `orderRepository.save` in `createOrder`; State mutation via `orderService.createOrder` in `submitOrder`

- **Validation Rules to Know:**
- Reject request when request.amount is zero or negative — Error: "Order amount must be positive".



### UC-007: Process Fraud.verdicts
- **Who can use this:** Message Broker / Async Producer
- **How to start:** `KAFKA topic `fraud.verdicts``
- **Before you begin:** Caller reaches entry trigger with valid payload/context
- **Steps:**
1. Execute `order-service-spring.OrderController.onFraudVerdict` (CC=1)
1. Execute `order-service-spring.OrderService.updateOrderStatus` (CC=2)

- **Expected Result:** State mutation via `orderRepository.updateStatus` in `updateOrderStatus`; State mutation via `orderService.updateOrderStatus` in `onFraudVerdict`


### UC-008: UI Workflow: Checkout Page
- **Who can use this:** End User (Browser)
- **How to start:** `Frontend Component `CheckoutPage.tsx``
- **Before you begin:** User session active in Web Portal
- **Steps:**
1. Render UI component `CheckoutPage.tsx` and invoke backend APIs

- **Expected Result:** Invokes outbound API via `fetch`



---

## 5. Status & Lifecycle Guide

| Record / Entity | From Status | To Status | Triggered By |
| :--- | :--- | :--- | :--- |
| `orders` | `SETTLED` | `ARCHIVED` | `SQL UPDATE in infra/schema.sql` |



---

## 6. Validation & Error Message Reference

| Rule ID | Condition | Message / Behavior | Module |
| :--- | :--- | :--- | :--- |
| `BR-001` | Reject request when amount is zero or negative — Error: "Invoice amount must be positive". | `Invoice amount must be positive` | `billing-service-dotnet` |
| `BR-002` | Reject request when payload.amount exceeds 100000 — Error: "Exceeds single-transaction threshold". | `Exceeds single-transaction threshold` | `fraud-service-fastapi` |
| `BR-003` | Input field `order_id` (str) must satisfy `min_length=4`. | `Schema validation failure (HTTP 422)` | `fraud-service-fastapi` |
| `BR-004` | Input field `amount` (float) must satisfy `gt=0`. | `Schema validation failure (HTTP 422)` | `fraud-service-fastapi` |
| `BR-005` | Input field `country_code` (str) must satisfy `max_length=2`. | `Schema validation failure (HTTP 422)` | `fraud-service-fastapi` |
| `BR-006` | Reject request when request.amount is zero or negative — Error: "Order amount must be positive". | `Order amount must be positive` | `order-service-spring` |



---

## 7. Troubleshooting & FAQ

**Q: How do I verify the application is up and running?**
A: Call the health check endpoint(s): GET /health.

**Q: Why did I receive 'Invoice amount must be positive'?**
A: This is enforced by business rule BR-001: Reject request when amount is zero or negative — Error: "Invoice amount must be positive".

**Q: Why did I receive 'Exceeds single-transaction threshold'?**
A: This is enforced by business rule BR-002: Reject request when payload.amount exceeds 100000 — Error: "Exceeds single-transaction threshold".

**Q: Why did I receive 'Schema validation failure (HTTP 422)'?**
A: This is enforced by business rule BR-003: Input field `order_id` (str) must satisfy `min_length=4`.

**Q: Why did I receive 'Schema validation failure (HTTP 422)'?**
A: This is enforced by business rule BR-004: Input field `amount` (float) must satisfy `gt=0`.
