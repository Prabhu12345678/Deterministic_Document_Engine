# Low-Level Design (LLD): ThailandHolidays_Codex (evidence)

- **Git HEAD Commit:** `949cf593517648741adc150670a06f44b700d11b`


---


## Module: `evidence`


- **Languages:** json
- **Frameworks:** Config (JSON)
- **Confidence Score:** **50.0%**


### Module Architectural Narrative & Runtime
Module `evidence` comprises 8 source/configuration file(s) written in json using Config (JSON). It implements 0 business use case(s), exposes 0 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `349069c1245eba179df75a4a417ef674703999124bb4e45d65108761716f8390`.

- **Dependencies:** No external package manifest dependencies declared.







### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `evidence/2fa_e2e_results.json` | json | 36 | 1 |
| `evidence/admin_mutations_results.json` | json | 47 | 1 |
| `evidence/load_wal_stress_report.json` | json | 49 | 1 |
| `evidence/login_2fa_regression_results.json` | json | 80 | 1 |
| `evidence/network_dr_results.json` | json | 20 | 1 |
| `evidence/points_1_and_4_results.json` | json | 65 | 1 |
| `evidence/public_subroutes_results.json` | json | 101 | 1 |
| `evidence/regression_results.json` | json | 200 | 1 |














































### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
| `evidence/2fa_e2e_results.json` | `executedAt` | `2026-11-29T19:48:42.888Z` | json |
| `evidence/2fa_e2e_results.json` | `total` | `4` | json |
| `evidence/2fa_e2e_results.json` | `passed` | `4` | json |
| `evidence/2fa_e2e_results.json` | `failed` | `0` | json |
| `evidence/2fa_e2e_results.json` | `results` | `[4 items]` | json |
| `evidence/admin_mutations_results.json` | `` | `[5 items]` | json |
| `evidence/load_wal_stress_report.json` | `timestamp` | `2026-11-25T16:14:28.939Z` | json |
| `evidence/load_wal_stress_report.json` | `read_load_test.total_requests` | `300` | json |
| `evidence/load_wal_stress_report.json` | `read_load_test.successful` | `300` | json |
| `evidence/load_wal_stress_report.json` | `read_load_test.failed` | `0` | json |
| `evidence/load_wal_stress_report.json` | `read_load_test.elapsed_seconds` | `26.43` | json |
| `evidence/load_wal_stress_report.json` | `read_load_test.rps` | `11.4` | json |
| `evidence/load_wal_stress_report.json` | `read_load_test.latencies_ms.min` | `17` | json |
| `evidence/load_wal_stress_report.json` | `read_load_test.latencies_ms.p50` | `2374` | json |
| `evidence/load_wal_stress_report.json` | `read_load_test.latencies_ms.p95` | `4839` | json |
| `evidence/load_wal_stress_report.json` | `read_load_test.latencies_ms.p99` | `6975` | json |
| `evidence/load_wal_stress_report.json` | `read_load_test.latencies_ms.max` | `7144` | json |
| `evidence/load_wal_stress_report.json` | `read_load_test.latencies_ms.avg` | `2549` | json |
| `evidence/load_wal_stress_report.json` | `write_load_test.total_inquiries` | `60` | json |
| `evidence/load_wal_stress_report.json` | `write_load_test.successful` | `60` | json |
| `evidence/load_wal_stress_report.json` | `write_load_test.failed` | `0` | json |
| `evidence/load_wal_stress_report.json` | `write_load_test.elapsed_seconds` | `0.82` | json |
| `evidence/load_wal_stress_report.json` | `write_load_test.writes_per_sec` | `72.8` | json |
| `evidence/load_wal_stress_report.json` | `write_load_test.latencies_ms.min` | `19` | json |
| `evidence/load_wal_stress_report.json` | `write_load_test.latencies_ms.p50` | `43` | json |
| `evidence/load_wal_stress_report.json` | `write_load_test.latencies_ms.p95` | `630` | json |
| `evidence/load_wal_stress_report.json` | `write_load_test.latencies_ms.p99` | `745` | json |
| `evidence/load_wal_stress_report.json` | `write_load_test.latencies_ms.max` | `745` | json |
| `evidence/load_wal_stress_report.json` | `write_load_test.latencies_ms.avg` | `166` | json |
| `evidence/load_wal_stress_report.json` | `wal_checkpoint_stress.passive_checkpoint.busy` | `0` | json |
| `evidence/load_wal_stress_report.json` | `wal_checkpoint_stress.passive_checkpoint.log` | `465` | json |
| `evidence/load_wal_stress_report.json` | `wal_checkpoint_stress.passive_checkpoint.checkpointed` | `465` | json |
| `evidence/load_wal_stress_report.json` | `wal_checkpoint_stress.restart_checkpoint.busy` | `0` | json |
| `evidence/load_wal_stress_report.json` | `wal_checkpoint_stress.restart_checkpoint.log` | `465` | json |
| `evidence/load_wal_stress_report.json` | `wal_checkpoint_stress.restart_checkpoint.checkpointed` | `465` | json |
| `evidence/load_wal_stress_report.json` | `wal_checkpoint_stress.integrity_check` | `ok` | json |
| `evidence/load_wal_stress_report.json` | `wal_checkpoint_stress.total_live_inquiries` | `71` | json |
| `evidence/load_wal_stress_report.json` | `wal_checkpoint_stress.status` | `PASS` | json |
| `evidence/load_wal_stress_report.json` | `verdict` | `PASS` | json |
| `evidence/login_2fa_regression_results.json` | `executedAt` | `2026-11-29T20:05:43.180Z` | json |
| `evidence/login_2fa_regression_results.json` | `total` | `8` | json |
| `evidence/login_2fa_regression_results.json` | `passed` | `8` | json |
| `evidence/login_2fa_regression_results.json` | `failed` | `0` | json |
| `evidence/login_2fa_regression_results.json` | `results` | `[8 items]` | json |
| `evidence/network_dr_results.json` | `` | `[2 items]` | json |
| `evidence/points_1_and_4_results.json` | `` | `[7 items]` | json |
| `evidence/public_subroutes_results.json` | `` | `[11 items]` | json |
| `evidence/regression_results.json` | `` | `[22 items]` | json |




### End-to-End Source Code & Snippet Walkthroughs

#### File: `evidence/2fa_e2e_results.json` (json)
`evidence/2fa_e2e_results.json` is a 36-line `json` file belonging to module `evidence`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.






```json
executedAt = 2026-11-29T19:48:42.888Z
total = 4
passed = 4
failed = 0
results = [4 items]
```


#### File: `evidence/admin_mutations_results.json` (json)
`evidence/admin_mutations_results.json` is a 47-line `json` file belonging to module `evidence`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.






```json
 = [5 items]
```


#### File: `evidence/load_wal_stress_report.json` (json)
`evidence/load_wal_stress_report.json` is a 49-line `json` file belonging to module `evidence`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.






```json
timestamp = 2026-11-25T16:14:28.939Z
read_load_test.total_requests = 300
read_load_test.successful = 300
read_load_test.failed = 0
read_load_test.elapsed_seconds = 26.43
read_load_test.rps = 11.4
read_load_test.latencies_ms.min = 17
read_load_test.latencies_ms.p50 = 2374
read_load_test.latencies_ms.p95 = 4839
read_load_test.latencies_ms.p99 = 6975
read_load_test.latencies_ms.max = 7144
read_load_test.latencies_ms.avg = 2549
write_load_test.total_inquiries = 60
write_load_test.successful = 60
write_load_test.failed = 0
write_load_test.elapsed_seconds = 0.82
write_load_test.writes_per_sec = 72.8
write_load_test.latencies_ms.min = 19
write_load_test.latencies_ms.p50 = 43
write_load_test.latencies_ms.p95 = 630
write_load_test.latencies_ms.p99 = 745
write_load_test.latencies_ms.max = 745
write_load_test.latencies_ms.avg = 166
wal_checkpoint_stress.passive_checkpoint.busy = 0
wal_checkpoint_stress.passive_checkpoint.log = 465
wal_checkpoint_stress.passive_checkpoint.checkpointed = 465
wal_checkpoint_stress.restart_checkpoint.busy = 0
wal_checkpoint_stress.restart_checkpoint.log = 465
wal_checkpoint_stress.restart_checkpoint.checkpointed = 465
wal_checkpoint_stress.integrity_check = ok
wal_checkpoint_stress.total_live_inquiries = 71
wal_checkpoint_stress.status = PASS
verdict = PASS
```


#### File: `evidence/login_2fa_regression_results.json` (json)
`evidence/login_2fa_regression_results.json` is a 80-line `json` file belonging to module `evidence`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.






```json
executedAt = 2026-11-29T20:05:43.180Z
total = 8
passed = 8
failed = 0
results = [8 items]
```


#### File: `evidence/network_dr_results.json` (json)
`evidence/network_dr_results.json` is a 20-line `json` file belonging to module `evidence`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.






```json
 = [2 items]
```


#### File: `evidence/points_1_and_4_results.json` (json)
`evidence/points_1_and_4_results.json` is a 65-line `json` file belonging to module `evidence`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.






```json
 = [7 items]
```


#### File: `evidence/public_subroutes_results.json` (json)
`evidence/public_subroutes_results.json` is a 101-line `json` file belonging to module `evidence`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.






```json
 = [11 items]
```


#### File: `evidence/regression_results.json` (json)
`evidence/regression_results.json` is a 200-line `json` file belonging to module `evidence`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.






```json
 = [22 items]
```




---
