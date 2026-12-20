# Low-Level Design (LLD): Route26 (public)

- **Git HEAD Commit:** `Non-Git Snapshot`

---

## Module: `public`
- **Languages:** yaml
- **Frameworks:** Standard
- **Confidence Score:** **50.0%**

### Module Architectural Narrative & Runtime
Module `public` comprises 2 source/configuration file(s) written in yaml using standard libraries. It implements 0 business use case(s), exposes 0 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `ae2f78280f667b9a5917ef9c2e55961b4e488c488a3e23c91d1a66a488130de4`.

- **Dependencies:** No external package manifest dependencies declared.


### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `public/admin/config.yml` | yaml | 113 | 1 |
| `public/admin/config.yml.yml` | yaml | 0 | 1 |


### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
| `public/admin/config.yml` | `backend.name` | `git-gateway` | yaml |
| `public/admin/config.yml` | `backend.branch` | `main` | yaml |
| `public/admin/config.yml` | `media_folder` | `public/assets` | yaml |
| `public/admin/config.yml` | `public_folder` | `/assets` | yaml |
| `public/admin/config.yml` | `site_url` | `https://route26holidays.com` | yaml |
| `public/admin/config.yml` | `publish_mode` | `editorial_workflow` | yaml |
| `public/admin/config.yml` | `collections` | `[3 items]` | yaml |
| `public/admin/config.yml` | `slug.encoding` | `ascii` | yaml |
| `public/admin/config.yml` | `slug.sanitize_replacement` | `_` | yaml |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `public/admin/config.yml` (yaml)
`public/admin/config.yml` is a 113-line `yaml` file belonging to module `public`. It uses standard language runtime and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```yaml
backend.name = git-gateway
backend.branch = main
media_folder = public/assets
public_folder = /assets
site_url = https://route26holidays.com
publish_mode = editorial_workflow
collections = [3 items]
slug.encoding = ascii
slug.sanitize_replacement = _
```
#### File: `public/admin/config.yml.yml` (yaml)
`public/admin/config.yml.yml` is a 0-line `yaml` file belonging to module `public`. It uses standard language runtime and fulfills the architectural role(s) of general source module. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.



---
