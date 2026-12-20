# Low-Level Design (LLD): ThailandHolidays_Codex (root)

- **Git HEAD Commit:** `949cf593517648741adc150670a06f44b700d11b`

---

## Module: `root`
- **Languages:** docker_compose, dockerfile, env, javascript, json, python
- **Frameworks:** Astro, Config (ENV), Config (JSON), Docker, Docker Compose
- **Confidence Score:** **94.53%**

### Module Architectural Narrative & Runtime
Module `root` comprises 8 source/configuration file(s) written in docker_compose, dockerfile, env, javascript, json, python using Astro, Config (ENV), Config (JSON), Docker, Docker Compose. It implements 1 business use case(s), exposes 0 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `7c350e30310f6e0f25d3fa15078a28ca50ea1e505176d2c72ead511a715307bf`.

- **Dependencies:** Declared third-party dependencies (18): `@astrojs/node`, `@types/bcrypt`, `@types/better-sqlite3`, `@types/node`, `@types/nodemailer`, `@types/qrcode`, `@vitest/coverage-v8`, `astro`, `bcrypt`, `better-sqlite3`, `jose`, `nodemailer`, `otplib`, `playwright`, `qrcode`, `typescript`, `vitest`, `zod`
- **Container Runtime & Build Stages:**
  - Dockerfile `Dockerfile` stage `builder` builds from `node:22-alpine` (UNPINNED (missing `@sha256:` digest — supply-chain determinism risk)), executes 10 build instruction(s), exposes port(s) `none`, defines healthcheck `none defined`, and starts via `inherited from base image`.
  - Dockerfile `Dockerfile` stage `runtime` builds from `node:22-alpine` (UNPINNED (missing `@sha256:` digest — supply-chain determinism risk)), executes 17 build instruction(s), exposes port(s) `4321`, defines healthcheck `--interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:4321/health || exit 1`, and starts via `["/sbin/tini", "--"]`.


### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `.env.example` | env | 33 | 1 |
| `Dockerfile` | dockerfile | 102 | 1 |
| `astro.config.mjs` | javascript | 25 | 1 |
| `deploy.py` | python | 333 | 12 |
| `docker-compose.yml` | docker_compose | 100 | 1 |
| `ecosystem.config.cjs` | javascript | 24 | 1 |
| `package.json` | json | 46 | 1 |
| `tsconfig.json` | json | 14 | 1 |

### Detailed Business Use Cases
#### UC-092: Container Runtime: Root
- **Trigger:** `Docker ENTRYPOINT/CMD `["/sbin/tini", "--"]`` (`Dockerfile`)
- **Actors:** Container Orchestrator / Runtime
- **Pre-Conditions:** Base image `node:22-alpine` built and healthy
- **Main Flow:**
1. Start container `root` with `["/sbin/tini", "--"]`
- **Alternate / Exception Flows:** Container exits non-zero and triggers orchestrator restart policy
- **Post-Conditions:** Exposes ports 4321
- **Data Entities:** None

```mermaid
sequenceDiagram
    participant Actor as Container Orchestrator / Runtime
    participant Entry as root
    Actor->>Entry: Docker ENTRYPOINT/CMD `["/sbin/tini", "--"]`
    Note over Entry: Start container `root` with `["/sbin/tini", "--"]`
    Entry-->>Actor: Response
```

### SQL & Data Layer Table Lineage
| Table | Operation | File | Line |
| :--- | :--- | :--- | :---: |
| `pathlib` | `SELECT` | `deploy.py` | 16 |
### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
| `.env.example` | `NODE_ENV` | `production` | env |
| `.env.example` | `PORT` | `4321` | env |
| `.env.example` | `SITE_URL` | `https://route26holidays.com` | env |
| `.env.example` | `LOG_LEVEL` | `info` | env |
| `.env.example` | `JWT_SECRET` | `***REDACTED***` | env |
| `.env.example` | `JWT_EXPIRY` | `24h` | env |
| `.env.example` | `JWT_REFRESH_EXPIRY` | `7d` | env |
| `.env.example` | `COOKIE_SECURE` | `true` | env |
| `.env.example` | `COOKIE_SAME_SITE` | `strict` | env |
| `.env.example` | `DATABASE_PATH` | `/data/route26.db` | env |
| `.env.example` | `DATABASE_WAL_MODE` | `true` | env |
| `.env.example` | `ADMIN_EMAIL` | `admin@route26holidays.com` | env |
| `.env.example` | `ADMIN_PASSWORD` | `***REDACTED***` | env |
| `.env.example` | `INITIAL_SETUP` | `false` | env |
| `.env.example` | `RATE_LIMIT_WINDOW_MS` | `900000` | env |
| `.env.example` | `RATE_LIMIT_MAX_REQUESTS` | `100` | env |
| `.env.example` | `SMTP_HOST` | `` | env |
| `.env.example` | `SMTP_PORT` | `587` | env |
| `.env.example` | `SMTP_USER` | `` | env |
| `.env.example` | `SMTP_PASS` | `` | env |
| `.env.example` | `SMTP_FROM` | `noreply@route26holidays.com` | env |
| `.env.example` | `SMTP_TO` | `helloroute26@gmail.com` | env |
| `package.json` | `name` | `route26-holidays` | json |
| `package.json` | `version` | `1.0.0` | json |
| `package.json` | `description` | `Route26 Holidays — Personalized Private Experiential Journeys` | json |
| `package.json` | `type` | `module` | json |
| `package.json` | `engines.node` | `>=22.0.0` | json |
| `package.json` | `scripts.dev` | `astro dev` | json |
| `package.json` | `scripts.build` | `astro build` | json |
| `package.json` | `scripts.preview` | `astro preview` | json |
| `package.json` | `scripts.start` | `node --env-file-if-exists=.env dist/server/entry.mjs` | json |
| `package.json` | `scripts.test` | `vitest run` | json |
| `package.json` | `scripts.test:watch` | `vitest` | json |
| `package.json` | `scripts.test:coverage` | `vitest run --coverage` | json |
| `package.json` | `scripts.test:integration` | `vitest run --config vitest.integration.config.ts` | json |
| `package.json` | `scripts.typecheck` | `astro check && tsc --noEmit` | json |
| `package.json` | `scripts.lint` | `eslint src --ext .ts,.tsx,.astro` | json |
| `package.json` | `scripts.db:migrate` | `node --experimental-vm-modules scripts/migrate.js` | json |
| `package.json` | `scripts.db:seed` | `node --experimental-vm-modules scripts/seed.js` | json |
| `package.json` | `scripts.admin:reset` | `node scripts/reset-admin.js` | json |
| `package.json` | `dependencies.@astrojs/node` | `11.1.10` | json |
| `package.json` | `dependencies.astro` | `7.4.7` | json |
| `package.json` | `dependencies.bcrypt` | `5.1.1` | json |
| `package.json` | `dependencies.better-sqlite3` | `13.0.3` | json |
| `package.json` | `dependencies.jose` | `5.9.6` | json |
| `package.json` | `dependencies.nodemailer` | `^10.6.1` | json |
| `package.json` | `dependencies.otplib` | `12.0.1` | json |
| `package.json` | `dependencies.qrcode` | `1.5.4` | json |
| `package.json` | `dependencies.zod` | `3.24.2` | json |
| `package.json` | `devDependencies.@types/bcrypt` | `^5.0.2` | json |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `.env.example` (env)
`.env.example` is a 33-line `env` file belonging to module `root`. It uses Config (ENV) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```env
NODE_ENV = production
PORT = 4321
SITE_URL = https://route26holidays.com
LOG_LEVEL = info
JWT_SECRET = ***REDACTED***
JWT_EXPIRY = 24h
JWT_REFRESH_EXPIRY = 7d
COOKIE_SECURE = true
COOKIE_SAME_SITE = strict
DATABASE_PATH = /data/route26.db
DATABASE_WAL_MODE = true
ADMIN_EMAIL = admin@route26holidays.com
ADMIN_PASSWORD = ***REDACTED***
INITIAL_SETUP = false
RATE_LIMIT_WINDOW_MS = 900000
RATE_LIMIT_MAX_REQUESTS = 100
SMTP_HOST = 
SMTP_PORT = 587
SMTP_USER = 
SMTP_PASS = 
SMTP_FROM = noreply@route26holidays.com
SMTP_TO = helloroute26@gmail.com
```
#### File: `astro.config.mjs` (javascript)
`astro.config.mjs` is a 25-line `javascript` file belonging to module `root`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import node from '@astrojs/node';`, `import { defineConfig } from 'astro/config';`


```javascript
   1 | import { defineConfig } from 'astro/config';
   2 | import node from '@astrojs/node';
   3 | 
   4 | export default defineConfig({
   5 |   output: 'server',
   6 |   adapter: node({
   7 |     mode: 'standalone'
   8 |   }),
   9 |   server: {
  10 |     port: 4321,
  11 |     host: true
  12 |   },
  13 |   security: {
  14 |     checkOrigin: process.env.NODE_ENV === 'production'
  15 |   },
  16 |   vite: {
  17 |     server: {
  18 |       allowedHosts: [
  19 |         '.trycloudflare.com',
  20 |         'route26holidays.com',
  21 |         'www.route26holidays.com'
  22 |       ]
  23 |     }
  24 |   }
  25 | });
```
#### File: `deploy.py` (python)
`deploy.py` is a 333-line `python` file belonging to module `root`. It uses standard language runtime and fulfills the architectural role(s) of general source module. It defines 0 class(es)/type(s), 15 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `from pathlib import Path`, `import argparse`, `import json`, `import os`, `import subprocess`, `import sys`, `import time`, `import urllib.error`, `import urllib.request`

##### Function/Method: `root.colorize` (Lines 44–46, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Colorize** by orchestrating `COLORS.get`.
- **Signature & Contract:** Public `python` routine `colorize` (lines 44–46, CC=1) taking `text: str, color: str`.
- **Control Flow & Calls:** Invokes: `COLORS.get`.
```python
  44 | def colorize(text: str, color: str) -> str:
  45 |     """Apply ANSI color to text."""
  46 |     return f"{COLORS.get(color, '')}{text}{COLORS['reset']}"
```
##### Function/Method: `root.print_banner` (Lines 49–57, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Print Banner** by orchestrating `colorize`, `print`.
- **Signature & Contract:** Public `python` routine `print_banner` (lines 49–57, CC=1) taking `none`.
- **Control Flow & Calls:** Invokes: `colorize`, `print`.
```python
  49 | def print_banner():
  50 |     """Print deployment banner."""
  51 |     banner = """
  52 | ╔══════════════════════════════════════════════════════╗
  53 | ║          Route26 Holidays Deployment Tool            ║
  54 | ║       Where Every Mile Brings You Closer             ║
  55 | ╚══════════════════════════════════════════════════════╝
  56 |     """
  57 |     print(colorize(banner, "cyan"))
```
##### Function/Method: `root.print_step` (Lines 60–62, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Print Step** by orchestrating `colorize`, `print`.
- **Signature & Contract:** Public `python` routine `print_step` (lines 60–62, CC=1) taking `step: str, description: str`.
- **Control Flow & Calls:** Invokes: `colorize`, `print`.
```python
  60 | def print_step(step: str, description: str):
  61 |     """Print a deployment step."""
  62 |     print(f"\n{colorize('→', 'blue')} {colorize(f'[{step}]', 'bold')} {description}")
```
##### Function/Method: `root.print_success` (Lines 65–67, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Print Success** by orchestrating `colorize`, `print`.
- **Signature & Contract:** Public `python` routine `print_success` (lines 65–67, CC=1) taking `message: str`.
- **Control Flow & Calls:** Invokes: `colorize`, `print`.
```python
  65 | def print_success(message: str):
  66 |     """Print a success message."""
  67 |     print(f"  {colorize('✓', 'green')} {message}")
```
##### Function/Method: `root.print_warning` (Lines 70–72, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Print Warning** by orchestrating `colorize`, `print`.
- **Signature & Contract:** Public `python` routine `print_warning` (lines 70–72, CC=1) taking `message: str`.
- **Control Flow & Calls:** Invokes: `colorize`, `print`.
```python
  70 | def print_warning(message: str):
  71 |     """Print a warning message."""
  72 |     print(f"  {colorize('⚠', 'yellow')} {message}")
```
##### Function/Method: `root.print_error` (Lines 75–77, CC=1)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Print Error** by orchestrating `colorize`, `print`.
- **Signature & Contract:** Public `python` routine `print_error` (lines 75–77, CC=1) taking `message: str`.
- **Control Flow & Calls:** Invokes: `colorize`, `print`.
```python
  75 | def print_error(message: str):
  76 |     """Print an error message."""
  77 |     print(f"  {colorize('✗', 'red')} {message}")
```
##### Function/Method: `root.load_env_file` (Lines 80–96, CC=6)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Load Env File** by orchestrating `Path`, `env_path.exists`, `key.strip`, `line.partition`.
- **Signature & Contract:** Public `python` routine `load_env_file` (lines 80–96, CC=6) taking `env_file: str`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if not env_path.exists():`; `if line and not line.startswith('#') and '=' in line:`. Invokes: `Path`, `env_path.exists`, `key.strip`, `line.partition`, `line.startswith`, `line.strip`.
```python
  80 | def load_env_file(env_file: str) -> dict:
  81 |     """Load environment variables from .env file."""
  82 |     env_vars = {}
  83 |     env_path = Path(env_file)
  84 | 
  85 |     if not env_path.exists():
  86 |         print_warning(f"Env file not found: {env_file}")
  87 |         return env_vars
  88 | 
  89 |     with open(env_path) as f:
  90 |         for line in f:
  91 |             line = line.strip()
  92 |             if line and not line.startswith('#') and '=' in line:
  93 |                 key, _, value = line.partition('=')
  94 |                 env_vars[key.strip()] = value.strip().strip('"').strip("'")
  95 | 
  96 |     return env_vars
```
##### Function/Method: `root.validate_environment` (Lines 99–128, CC=10)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Validate Environment** by orchestrating `env_vars.get`, `len`, `os.environ.get`, `print_error`.
- **Signature & Contract:** Public `python` routine `validate_environment` (lines 99–128, CC=10) taking `env_vars: dict`.
- **Control Flow & Calls:** Branches on 3 condition(s): `if not value:`; `if var == "JWT_SECRET" and len(value) < 32:`; `if value:`. Invokes: `env_vars.get`, `len`, `os.environ.get`, `print_error`, `print_step`, `print_success`.
```python
  99 | def validate_environment(env_vars: dict) -> bool:
 100 |     """Validate all required environment variables are set."""
 101 |     print_step("1", "Validating environment variables")
 102 | 
 103 |     all_valid = True
 104 | 
 105 |     # Check required vars
 106 |     for var in REQUIRED_ENV_VARS:
 107 |         value = env_vars.get(var) or os.environ.get(var)
 108 |         if not value:
 109 |             print_error(f"Missing required: {var}")
 110 |             all_valid = False
 111 |         else:
 112 |             # Validate JWT_SECRET length
 113 |             if var == "JWT_SECRET" and len(value) < 32:
 114 |                 print_error(f"{var} must be at least 32 characters (got {len(value)})")
 115 |                 all_valid = False
 116 |             else:
 117 |                 masked = value[:4] + "****" if len(value) > 4 else "****"
 118 |                 print_success(f"{var} = {masked}")
 119 | 
 120 |     # Check optional vars
 121 |     for var in OPTIONAL_ENV_VARS:
 122 |         value = env_vars.get(var) or os.environ.get(var)
 123 |         if value:
 124 |             print_success(f"{var} = {value}")
 125 |         else:
 126 |             print_warning(f"{var} not set (using default)")
 127 | 
 128 |     return all_valid
```
##### Function/Method: `root.create_directories` (Lines 131–148, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Create Directories** by orchestrating `Path`, `directory.chmod`, `directory.mkdir`, `print_step`.
- **Signature & Contract:** Public `python` routine `create_directories` (lines 131–148, CC=2) taking `none`.
- **Control Flow & Calls:** Invokes: `Path`, `directory.chmod`, `directory.mkdir`, `print_step`, `print_success`.
```python
 131 | def create_directories() -> bool:
 132 |     """Create necessary host directories."""
 133 |     print_step("2", "Creating host directories")
 134 | 
 135 |     directories = [
 136 |         Path("data"),
 137 |         Path("logs"),
 138 |         Path("caddy/data"),
 139 |         Path("caddy/config"),
 140 |     ]
 141 | 
 142 |     for directory in directories:
 143 |         directory.mkdir(parents=True, exist_ok=True)
 144 |         # Set appropriate permissions
 145 |         directory.chmod(0o755)
 146 |         print_success(f"Directory ready: {directory}")
 147 | 
 148 |     return True
```
##### Function/Method: `root.build_docker_images` (Lines 151–170, CC=3)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Build Docker Images** by orchestrating `cmd.append`, `print_error`, `print_step`, `print_success`.
- **Signature & Contract:** Public `python` routine `build_docker_images` (lines 151–170, CC=3) taking `no_cache: bool = False`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if no_cache:`. Invokes: `cmd.append`, `print_error`, `print_step`, `print_success`, `subprocess.run`.- **Error Handling:** Handles errors/exceptions via: `try:`; `except subprocess.CalledProcessError as e:`.
```python
 151 | def build_docker_images(no_cache: bool = False) -> bool:
 152 |     """Build Docker images."""
 153 |     print_step("3", "Building Docker images")
 154 | 
 155 |     cmd = ["docker", "compose", "build"]
 156 |     if no_cache:
 157 |         cmd.append("--no-cache")
 158 | 
 159 |     try:
 160 |         result = subprocess.run(
 161 |             cmd,
 162 |             check=True,
 163 |             capture_output=True,
 164 |             text=True
 165 |         )
 166 |         print_success("Docker images built successfully")
 167 |         return True
 168 |     except subprocess.CalledProcessError as e:
 169 |         print_error(f"Docker build failed:\n{e.stderr}")
 170 |         return False
```
##### Function/Method: `root.start_containers` (Lines 173–190, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Start Containers** by orchestrating `print_error`, `print_step`, `print_success`, `subprocess.run`.
- **Signature & Contract:** Public `python` routine `start_containers` (lines 173–190, CC=2) taking `env_file: str`.
- **Control Flow & Calls:** Invokes: `print_error`, `print_step`, `print_success`, `subprocess.run`.- **Error Handling:** Handles errors/exceptions via: `try:`; `except subprocess.CalledProcessError as e:`.
```python
 173 | def start_containers(env_file: str) -> bool:
 174 |     """Start Docker containers."""
 175 |     print_step("4", "Starting containers")
 176 | 
 177 |     cmd = ["docker", "compose", "--env-file", env_file, "up", "-d"]
 178 | 
 179 |     try:
 180 |         result = subprocess.run(
 181 |             cmd,
 182 |             check=True,
 183 |             capture_output=True,
 184 |             text=True
 185 |         )
 186 |         print_success("Containers started")
 187 |         return True
 188 |     except subprocess.CalledProcessError as e:
 189 |         print_error(f"Failed to start containers:\n{e.stderr}")
 190 |         return False
```
##### Function/Method: `root.wait_for_health` (Lines 193–241, CC=12)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Wait For Health** by orchestrating `container.get`, `containers.append`, `json.loads`, `print`.
- **Signature & Contract:** Public `python` routine `wait_for_health` (lines 193–241, CC=12) taking `max_attempts: int = 20, delay: int = 10`.
- **Control Flow & Calls:** Branches on 5 condition(s): `if line:`; `if state != "running":`; `elif health in ["healthy", ""]:`; `if all_healthy:`. Invokes: `container.get`, `containers.append`, `json.loads`, `print`, `print_error`, `print_step`.- **Error Handling:** Handles errors/exceptions via: `try:`; `try:`; `except json.JSONDecodeError:`; `except subprocess.CalledProcessError:`.
```python
 193 | def wait_for_health(max_attempts: int = 20, delay: int = 10) -> bool:
 194 |     """Wait for containers to become healthy."""
 195 |     print_step("5", f"Waiting for health checks (max {max_attempts * delay}s)")
 196 | 
 197 |     for attempt in range(max_attempts):
 198 |         try:
 199 |             result = subprocess.run(
 200 |                 ["docker", "compose", "ps", "--format", "json"],
 201 |                 capture_output=True,
 202 |                 text=True,
 203 |                 check=True
 204 |             )
 205 | 
 206 |             containers = []
 207 |             for line in result.stdout.strip().split('\n'):
 208 |                 if line:
 209 |                     try:
 210 |                         containers.append(json.loads(line))
 211 |                     except json.JSONDecodeError:
 212 |                         pass
 213 | 
 214 |             all_healthy = True
 215 |             for container in containers:
 216 |                 name = container.get("Name", "unknown")
 217 |                 health = container.get("Health", "unknown")
 218 |                 state = container.get("State", "unknown")
 219 | 
 220 |                 if state != "running":
 221 |                     all_healthy = False
 222 |                     print_warning(f"  {name}: {state} ({health})")
 223 |                 elif health in ["healthy", ""]:
 224 |                     print_success(f"  {name}: {state} ({health or 'no health check'})")
 225 |                 else:
 226 |                     all_healthy = False
 227 |                     print_warning(f"  {name}: {state} ({health}) - waiting...")
 228 | 
 229 |             if all_healthy:
 230 |                 print_success("All containers are healthy!")
 231 |                 return True
 232 | 
 233 |         except subprocess.CalledProcessError:
 234 |             pass
 235 | 
 236 |         if attempt < max_attempts - 1:
 237 |             print(f"  Attempt {attempt + 1}/{max_attempts} - retrying in {delay}s...")
 238 | ... (4 more lines truncated)
```
##### Function/Method: `root.check_app_response` (Lines 244–266, CC=5)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Check App Response** by orchestrating `json.loads`, `print_error`, `print_step`, `print_success`.
- **Signature & Contract:** Public `python` routine `check_app_response` (lines 244–266, CC=5) taking `none`.
- **Control Flow & Calls:** Branches on 2 condition(s): `if response.status == 200:`; `if attempt < 4:`. Invokes: `json.loads`, `print_error`, `print_step`, `print_success`, `print_warning`, `range`.- **Error Handling:** Handles errors/exceptions via: `try:`; `except (urllib.error.URLError, json.JSONDecodeError, Exception) as e:`.
```python
 244 | def check_app_response() -> bool:
 245 |     """Check if the application responds."""
 246 |     print_step("6", "Checking application response")
 247 | 
 248 |     import urllib.request
 249 |     import urllib.error
 250 | 
 251 |     url = "http://localhost:4321/health"
 252 | 
 253 |     for attempt in range(5):
 254 |         try:
 255 |             with urllib.request.urlopen(url, timeout=5) as response:
 256 |                 if response.status == 200:
 257 |                     data = json.loads(response.read())
 258 |                     print_success(f"Application responding: {data}")
 259 |                     return True
 260 |         except (urllib.error.URLError, json.JSONDecodeError, Exception) as e:
 261 |             if attempt < 4:
 262 |                 print_warning(f"  Attempt {attempt + 1}/5 failed: {e} - retrying...")
 263 |                 time.sleep(5)
 264 | 
 265 |     print_error("Application is not responding")
 266 |     return False
```
##### Function/Method: `root.print_summary` (Lines 269–282, CC=2)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Print Summary** by orchestrating `colorize`, `print`.
- **Signature & Contract:** Public `python` routine `print_summary` (lines 269–282, CC=2) taking `success: bool, site_url: str`.
- **Control Flow & Calls:** Branches on 1 condition(s): `if success:`. Invokes: `colorize`, `print`.
```python
 269 | def print_summary(success: bool, site_url: str):
 270 |     """Print deployment summary."""
 271 |     print("\n" + "=" * 60)
 272 |     if success:
 273 |         print(colorize("🎉 DEPLOYMENT SUCCESSFUL", "green"))
 274 |         print(f"\n  🌏 Application: {colorize(f'https://{site_url}', 'cyan')}")
 275 |         print(f"  🔧 Admin Panel: {colorize(f'https://{site_url}/admin', 'cyan')}")
 276 |         print(f"  📊 Portal:      {colorize(f'https://{site_url}/portal', 'cyan')}")
 277 |         print(f"\n  Logs:  docker compose logs -f")
 278 |         print(f"  Stop:  docker compose down")
 279 |     else:
 280 |         print(colorize("❌ DEPLOYMENT FAILED", "red"))
 281 |         print("\n  Check logs with: docker compose logs")
 282 |     print("=" * 60 + "\n")
```
##### Function/Method: `root.main` (Lines 285–329, CC=9)
- **Business & Architectural Role:** Supporting Module / Infrastructure Utility
- **Purpose:** Implements **Main** by orchestrating `argparse.ArgumentParser`, `build_docker_images`, `check_app_response`, `env_vars.get`.
- **Signature & Contract:** Public `python` routine `main` (lines 285–329, CC=9) taking `none`.
- **Control Flow & Calls:** Branches on 3 condition(s): `if args.health_only:`; `if not args.skip_build:`; `if not success:`. Invokes: `argparse.ArgumentParser`, `build_docker_images`, `check_app_response`, `env_vars.get`, `load_env_file`, `os.environ.get`.
```python
 285 | def main():
 286 |     parser = argparse.ArgumentParser(description="Route26 Holidays deployment tool")
 287 |     parser.add_argument("--env-file", default=".env", help="Path to .env file")
 288 |     parser.add_argument("--skip-build", action="store_true", help="Skip Docker build step")
 289 |     parser.add_argument("--no-cache", action="store_true", help="Build without cache")
 290 |     parser.add_argument("--health-only", action="store_true", help="Only check container health")
 291 |     args = parser.parse_args()
 292 | 
 293 |     print_banner()
 294 | 
 295 |     # Load environment variables
 296 |     env_vars = load_env_file(args.env_file)
 297 |     site_url = env_vars.get("SITE_URL") or os.environ.get("SITE_URL") or "route26holidays.com"
 298 |     # Strip protocol if present
 299 |     site_url = site_url.replace("https://", "").replace("http://", "")
 300 | 
 301 |     if args.health_only:
 302 |         success = wait_for_health() and check_app_response()
 303 |         print_summary(success, site_url)
 304 |         sys.exit(0 if success else 1)
 305 | 
 306 |     # Full deployment pipeline
 307 |     steps = [
 308 |         ("Validate env", lambda: validate_environment(env_vars)),
 309 |         ("Create dirs", create_directories),
 310 |     ]
 311 | 
 312 |     if not args.skip_build:
 313 |         steps.append(("Build images", lambda: build_docker_images(args.no_cache)))
 314 | 
 315 |     steps.extend([
 316 |         ("Start containers", lambda: start_containers(args.env_file)),
 317 |         ("Health checks", wait_for_health),
 318 |         ("App response", check_app_response),
 319 |     ])
 320 | 
 321 |     for step_name, step_fn in steps:
 322 |         success = step_fn()
 323 |         if not success:
 324 |             print_error(f"\nDeployment failed at step: {step_name}")
 325 |             print_summary(False, site_url)
 326 |             sys.exit(1)
 327 | 
 328 |     print_summary(True, site_url)
 329 |     sys.exit(0)
```

#### File: `ecosystem.config.cjs` (javascript)
`ecosystem.config.cjs` is a 24-line `javascript` file belonging to module `root`. It uses standard language runtime and fulfills the architectural role(s) of general source module. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```javascript
   1 | module.exports = {
   2 |   apps: [
   3 |     {
   4 |       name: 'route26-holidays',
   5 |       script: 'dist/server/entry.mjs',
   6 |       instances: 1,
   7 |       exec_mode: 'fork',
   8 |       max_memory_restart: '512M',
   9 |       env: {
  10 |         NODE_ENV: 'production',
  11 |         PORT: 4321,
  12 |         HOST: '0.0.0.0'
  13 |       },
  14 |       error_file: '/app/logs/error.log',
  15 |       out_file: '/app/logs/out.log',
  16 |       log_date_format: 'YYYY-MM-DD HH:mm:ss Z',
  17 |       restart_delay: 1000,
  18 |       max_restarts: 10,
  19 |       min_uptime: '10s',
  20 |       watch: false,
  21 |       autorestart: true
  22 |     }
  23 |   ]
  24 | };
```
#### File: `package.json` (json)
`package.json` is a 46-line `json` file belonging to module `root`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = route26-holidays
version = 1.0.0
description = Route26 Holidays — Personalized Private Experiential Journeys
type = module
engines.node = >=22.0.0
scripts.dev = astro dev
scripts.build = astro build
scripts.preview = astro preview
scripts.start = node --env-file-if-exists=.env dist/server/entry.mjs
scripts.test = vitest run
scripts.test:watch = vitest
scripts.test:coverage = vitest run --coverage
scripts.test:integration = vitest run --config vitest.integration.config.ts
scripts.typecheck = astro check && tsc --noEmit
scripts.lint = eslint src --ext .ts,.tsx,.astro
scripts.db:migrate = node --experimental-vm-modules scripts/migrate.js
scripts.db:seed = node --experimental-vm-modules scripts/seed.js
scripts.admin:reset = node scripts/reset-admin.js
dependencies.@astrojs/node = 11.1.10
dependencies.astro = 7.4.7
dependencies.bcrypt = 5.1.1
dependencies.better-sqlite3 = 13.0.3
dependencies.jose = 5.9.6
dependencies.nodemailer = ^10.6.1
dependencies.otplib = 12.0.1
dependencies.qrcode = 1.5.4
dependencies.zod = 3.24.2
devDependencies.@types/bcrypt = ^5.0.2
devDependencies.@types/better-sqlite3 = ^7.6.12
devDependencies.@types/node = ^22.0.0
devDependencies.@types/nodemailer = ^8.0.2
devDependencies.@types/qrcode = ^1.5.5
devDependencies.@vitest/coverage-v8 = ^2.1.0
devDependencies.playwright = ^1.65.1
devDependencies.typescript = ^5.5.0
devDependencies.vitest = ^2.1.0
```
#### File: `tsconfig.json` (json)
`tsconfig.json` is a 14-line `json` file belonging to module `root`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
extends = astro/tsconfigs/strict
compilerOptions.baseUrl = .
compilerOptions.paths.@/* = src/*
compilerOptions.paths.@lib/* = src/lib/*
compilerOptions.paths.@components/* = src/components/*
compilerOptions.paths.@layouts/* = src/layouts/*
compilerOptions.types = vitest/globals
include = src, scripts, tests
```

---
