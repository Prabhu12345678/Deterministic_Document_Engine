# Low-Level Design (LLD): Route26 (root)

- **Git HEAD Commit:** `Non-Git Snapshot`

---

## Module: `root`
- **Languages:** env, javascript, json, toml
- **Frameworks:** Astro, Config (ENV), Config (JSON), Config (TOML)
- **Confidence Score:** **42.49%**

### Module Architectural Narrative & Runtime
Module `root` comprises 7 source/configuration file(s) written in env, javascript, json, toml using Astro, Config (ENV), Config (JSON), Config (TOML). It implements 0 business use case(s), exposes 0 API endpoint(s), and is cryptographically sealed with Module Merkle SHA-256 `3eb22d2f51b3a915d113763c8c910ba2a46782aae6113fe57f1b06494c55a75d`.

- **Dependencies:** Declared third-party dependencies (3): `@astrojs/tailwind`, `astro`, `tailwindcss`


### File Inventory
| File | Language | LOC | Max CC |
| :--- | :--- | :---: | :---: |
| `.env.form-providers.example` | env | 44 | 1 |
| `astro.config.mjs` | javascript | 10 | 1 |
| `netlify.toml` | toml | 90 | 1 |
| `package.json` | json | 16 | 1 |
| `tailwind.config.mjs` | javascript | 31 | 1 |
| `tsconfig.json` | json | 3 | 1 |
| `vercel.json` | json | 79 | 1 |


### SQL & Data Layer Table Lineage
| Table | Operation | File | Line |
| :--- | :--- | :--- | :---: |
| `workers` | `SELECT` | `.env.form-providers.example` | 6 |
### Configuration Inventory (Secrets Redacted)
| File | Key | Value | Format |
| :--- | :--- | :--- | :--- |
| `.env.form-providers.example` | `CUSTOM_FORM_ENDPOINT` | `https://your-worker.your-subdomain.workers.dev/api/forms/travel-inquiry` | env |
| `.env.form-providers.example` | `CUSTOM_FORM_API_KEY` | `***REDACTED***` | env |
| `.env.form-providers.example` | `FORMSPREE_ID_1` | `your-first-form-id` | env |
| `.env.form-providers.example` | `FORMSPREE_ID_2` | `your-second-form-id` | env |
| `.env.form-providers.example` | `FORMSPREE_ID_3` | `your-third-form-id` | env |
| `.env.form-providers.example` | `GETFORM_ID_1` | `your-getform-id` | env |
| `.env.form-providers.example` | `WEB3FORMS_KEY_1` | `your-access-key-1` | env |
| `.env.form-providers.example` | `WEB3FORMS_KEY_2` | `your-access-key-2` | env |
| `.env.form-providers.example` | `BASIN_ID_1` | `your-basin-id` | env |
| `netlify.toml` | `build.command` | `npm run build` | toml |
| `netlify.toml` | `build.publish` | `dist` | toml |
| `netlify.toml` | `build.functions` | `netlify/functions` | toml |
| `netlify.toml` | `build.environment.NODE_VERSION` | `20` | toml |
| `netlify.toml` | `build.environment.NPM_VERSION` | `10` | toml |
| `netlify.toml` | `headers` | `[5 items]` | toml |
| `netlify.toml` | `redirects` | `[3 items]` | toml |
| `netlify.toml` | `functions.node_bundler` | `esbuild` | toml |
| `netlify.toml` | `functions.included_files` | `netlify/functions/**/*` | toml |
| `netlify.toml` | `edge_functions` | `[1 items]` | toml |
| `netlify.toml` | `context.production.command` | `npm run build` | toml |
| `netlify.toml` | `context.production.publish` | `dist` | toml |
| `netlify.toml` | `context.deploy-preview.command` | `npm run build` | toml |
| `netlify.toml` | `context.deploy-preview.publish` | `dist` | toml |
| `netlify.toml` | `context.branch-deploy.command` | `npm run build` | toml |
| `netlify.toml` | `context.branch-deploy.publish` | `dist` | toml |
| `package.json` | `name` | `route26holidays` | json |
| `package.json` | `type` | `module` | json |
| `package.json` | `version` | `1.0.0` | json |
| `package.json` | `private` | `True` | json |
| `package.json` | `scripts.dev` | `astro dev` | json |
| `package.json` | `scripts.build` | `astro build` | json |
| `package.json` | `scripts.preview` | `astro preview` | json |
| `package.json` | `dependencies.astro` | `^5.7.10` | json |
| `package.json` | `dependencies.@astrojs/tailwind` | `^6.0.2` | json |
| `package.json` | `dependencies.tailwindcss` | `^3.4.17` | json |
| `tsconfig.json` | `extends` | `astro/tsconfigs/base` | json |
| `vercel.json` | `buildCommand` | `npm run build` | json |
| `vercel.json` | `outputDirectory` | `dist` | json |
| `vercel.json` | `devCommand` | `npm run dev` | json |
| `vercel.json` | `installCommand` | `npm install` | json |
| `vercel.json` | `framework` | `astro` | json |
| `vercel.json` | `headers` | `[3 items]` | json |
| `vercel.json` | `rewrites` | `[1 items]` | json |
| `vercel.json` | `redirects` | `[2 items]` | json |
| `vercel.json` | `github.enabled` | `True` | json |
| `vercel.json` | `github.autoAlias` | `True` | json |
| `vercel.json` | `github.silent` | `False` | json |

### End-to-End Source Code & Snippet Walkthroughs
#### File: `.env.form-providers.example` (env)
`.env.form-providers.example` is a 44-line `env` file belonging to module `root`. It uses Config (ENV) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```env
CUSTOM_FORM_ENDPOINT = https://your-worker.your-subdomain.workers.dev/api/forms/travel-inquiry
CUSTOM_FORM_API_KEY = ***REDACTED***
FORMSPREE_ID_1 = your-first-form-id
FORMSPREE_ID_2 = your-second-form-id
FORMSPREE_ID_3 = your-third-form-id
GETFORM_ID_1 = your-getform-id
WEB3FORMS_KEY_1 = your-access-key-1
WEB3FORMS_KEY_2 = your-access-key-2
BASIN_ID_1 = your-basin-id
```
#### File: `astro.config.mjs` (javascript)
`astro.config.mjs` is a 10-line `javascript` file belonging to module `root`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- Imports/dependencies: `import tailwind from '@astrojs/tailwind';`, `import { defineConfig } from 'astro/config';`


```javascript
   1 | import { defineConfig } from 'astro/config';
   2 | import tailwind from '@astrojs/tailwind';
   3 | 
   4 | export default defineConfig({
   5 |   output: 'static',
   6 |   integrations: [tailwind()],
   7 |   build: {
   8 |     assets: '_assets'
   9 |   }
  10 | });
```
#### File: `netlify.toml` (toml)
`netlify.toml` is a 90-line `toml` file belonging to module `root`. It uses Config (TOML) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```toml
build.command = npm run build
build.publish = dist
build.functions = netlify/functions
build.environment.NODE_VERSION = 20
build.environment.NPM_VERSION = 10
headers = [5 items]
redirects = [3 items]
functions.node_bundler = esbuild
functions.included_files = netlify/functions/**/*
edge_functions = [1 items]
context.production.command = npm run build
context.production.publish = dist
context.deploy-preview.command = npm run build
context.deploy-preview.publish = dist
context.branch-deploy.command = npm run build
context.branch-deploy.publish = dist
```
#### File: `package.json` (json)
`package.json` is a 16-line `json` file belonging to module `root`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
name = route26holidays
type = module
version = 1.0.0
private = True
scripts.dev = astro dev
scripts.build = astro build
scripts.preview = astro preview
dependencies.astro = ^5.7.10
dependencies.@astrojs/tailwind = ^6.0.2
dependencies.tailwindcss = ^3.4.17
```
#### File: `tailwind.config.mjs` (javascript)
`tailwind.config.mjs` is a 31-line `javascript` file belonging to module `root`. It uses Astro and fulfills the architectural role(s) of UI_Component. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```javascript
   1 | /** @type {import('tailwindcss').Config} */
   2 | export default {
   3 |   content: ['./src/**/*.{astro,html,js,ts}'],
   4 |   theme: {
   5 |     extend: {
   6 |       fontFamily: {
   7 |         heading: ['Playfair Display', 'serif'],
   8 |         body: ['Inter', 'sans-serif'],
   9 |       },
  10 |       colors: {
  11 |         brand: {
  12 |           50: '#f0f7ff',
  13 |           100: '#e0effe',
  14 |           200: '#bae0fd',
  15 |           300: '#7cc8fb',
  16 |           400: '#36adf6',
  17 |           500: '#0c93e7',
  18 |           600: '#0074c5',
  19 |           700: '#015da0',
  20 |           800: '#064f84',
  21 |           900: '#0b426e',
  22 |           950: '#072a49',
  23 |         },
  24 |       },
  25 |       transitionDuration: {
  26 |         '700': '700ms',
  27 |       },
  28 |     },
  29 |   },
  30 |   plugins: [],
  31 | };
```
#### File: `tsconfig.json` (json)
`tsconfig.json` is a 3-line `json` file belonging to module `root`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
extends = astro/tsconfigs/base
```
#### File: `vercel.json` (json)
`vercel.json` is a 79-line `json` file belonging to module `root`. It uses Config (JSON) and fulfills the architectural role(s) of Configuration. It defines 0 class(es)/type(s), 0 function(s)/method(s), 0 HTTP endpoint(s), and 0 messaging binding(s).

- No external imports declared.


```json
buildCommand = npm run build
outputDirectory = dist
devCommand = npm run dev
installCommand = npm install
framework = astro
headers = [3 items]
rewrites = [1 items]
redirects = [2 items]
github.enabled = True
github.autoAlias = True
github.silent = False
```

---
