#!/usr/bin/env node
// Official @astrojs/compiler AST exporter for doc-engine.
// Usage: node export-astro.mjs <repo_path> <output_json_path>

import fs from "node:fs";
import path from "node:path";
import { parse } from "@astrojs/compiler";

const IGNORE_DIRS = new Set([".git", "node_modules", ".astro", "dist", "build", ".venv", "venv"]);

function walkAstroFiles(dir, root, out = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.isDirectory()) {
      if (!IGNORE_DIRS.has(entry.name)) {
        walkAstroFiles(path.join(dir, entry.name), root, out);
      }
    } else if (entry.isFile() && entry.name.endsWith(".astro")) {
      out.push(path.join(dir, entry.name));
    }
  }
  return out;
}

function collectAstInfo(node, info) {
  if (!node || typeof node !== "object") return;
  if (node.type === "frontmatter" && typeof node.value === "string") {
    info.frontmatter = node.value;
    if (/export\s+const\s+prerender\s*=\s*false/.test(node.value)) {
      info.is_ssr = true;
    } else if (/export\s+const\s+prerender\s*=\s*true/.test(node.value)) {
      info.is_ssr = false;
    }
    for (const m of node.value.matchAll(/import\s+[\s\S]*?from\s+['"]([^'"]+)['"]/g)) {
      info.imports.push(m[1]);
    }
  } else if (node.type === "component" && typeof node.name === "string") {
    info.components.push(node.name);
    for (const attr of node.attributes || []) {
      if (typeof attr.name === "string" && (attr.name.startsWith("client:") || attr.name === "server:defer")) {
        info.directives.push(`${node.name}[${attr.name}]`);
      }
    }
  } else if (node.type === "element" && node.name === "script") {
    info.script_count += 1;
  } else if (node.type === "element" && node.name === "style") {
    info.style_count += 1;
  }
  for (const child of node.children || []) {
    collectAstInfo(child, info);
  }
}

async function main() {
  const [, , repoArg, outArg] = process.argv;
  if (!repoArg || !outArg) {
    console.error("Usage: node export-astro.mjs <repo_path> <output_json_path>");
    process.exit(1);
  }
  const repoRoot = path.resolve(repoArg);
  const outPath = path.resolve(outArg);
  const astroFiles = walkAstroFiles(repoRoot, repoRoot).sort();
  const files = [];

  for (const fp of astroFiles) {
    const rel = path.relative(repoRoot, fp).replaceAll("\\", "/");
    const source = fs.readFileSync(fp, "utf-8");
    const parsed = await parse(source, { position: false });
    const info = {
      relative_path: rel,
      is_ssr: null,
      imports: [],
      components: [],
      directives: [],
      script_count: 0,
      style_count: 0,
      frontmatter: "",
    };
    collectAstInfo(parsed.ast, info);
    delete info.frontmatter;
    info.imports = [...new Set(info.imports)].sort();
    info.components = [...new Set(info.components)].sort();
    info.directives = [...new Set(info.directives)].sort();
    files.push(info);
  }

  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  fs.writeFileSync(outPath, JSON.stringify({ analyzer: "astro_compiler", files }, null, 2), "utf-8");
  console.log(`AstroExporter: analyzed ${files.length} .astro file(s) -> ${outPath}`);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
