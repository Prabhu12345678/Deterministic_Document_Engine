# Low-Level Design (LLD): sample_repo (infra)

- **Git HEAD Commit:** `Non-Git Snapshot`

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
