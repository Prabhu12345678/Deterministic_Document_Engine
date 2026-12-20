"""Optional Pluggable LLM Prose Enhancer (Ollama / OpenAI-Compatible / Claude).

Strictly opt-in (--llm-provider none|ollama|openai|claude). Uses Python stdlib
urllib.request so zero extra SDK dependencies are required. Never modifies
deterministic SHA-256 hashes, UML diagrams, Knowledge Graph topology, or
confidence scores. Caches responses by SHA-256(provider|model|prompt) and
gracefully falls back to deterministic narratives when unreachable.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import time
from typing import Any
import urllib.error
import urllib.request

import yaml

from doc_engine.models import BusinessRule, BusinessUseCase, RepositoryAnalysis
from doc_engine.narrative_synthesizer import DocumentationNarratives

DEFAULT_MODELS = {
    "ollama": "llama3.2",
    "openai": "gpt-4o-mini",
    "claude": "claude-3-5-haiku-latest",
    "antigravity": "antigravity-default",
}

DEFAULT_BASE_URLS = {
    "ollama": "http://localhost:11434",
    "openai": "https://api.openai.com",
    "claude": "https://api.anthropic.com",
    "antigravity": "",
}


@dataclass
class LLMConfig:
    """Configuration for optional grounded LLM prose enhancement."""

    provider: str = "none"  # none | ollama | openai | claude
    model: str = ""
    base_url: str = ""
    api_key: str = ""
    temperature: float = 0.0
    timeout_seconds: int = 30
    max_tokens: int = 256
    seed: int = 42

    def normalized(self) -> "LLMConfig":
        prov = (self.provider or "none").strip().lower()
        if prov == "anthropic":
            prov = "claude"
        if prov not in ("none", "ollama", "openai", "claude", "antigravity"):
            raise ValueError(
                f"Unsupported LLM provider '{self.provider}'. Use: none, ollama, openai, claude, antigravity."
            )
        model = self.model.strip() or DEFAULT_MODELS.get(prov, "")
        base_url = (self.base_url.strip() or DEFAULT_BASE_URLS.get(prov, "")).rstrip("/")
        if base_url and not base_url.startswith(("http://", "https://")):
            base_url = f"http://{base_url}"
        return LLMConfig(
            provider=prov,
            model=model,
            base_url=base_url,
            api_key=self.api_key.strip(),
            temperature=float(self.temperature),
            timeout_seconds=int(self.timeout_seconds),
            max_tokens=int(self.max_tokens),
            seed=int(self.seed),
        )


def resolve_llm_config(
    provider: str | None = None,
    model: str | None = None,
    base_url: str | None = None,
    api_key: str | None = None,
    timeout_seconds: int | None = None,
    config_file: str | Path | None = None,
) -> LLMConfig:
    """Resolve LLM config: CLI args > config file > environment variables > defaults."""
    file_cfg: dict[str, Any] = {}
    if config_file:
        cpath = Path(config_file)
        if cpath.is_file():
            raw = cpath.read_text(encoding="utf-8", errors="replace")
            if cpath.suffix.lower() in (".yaml", ".yml"):
                file_cfg = yaml.safe_load(raw) or {}
            else:
                file_cfg = json.loads(raw)

    resolved_provider = (
        provider
        or file_cfg.get("provider")
        or os.environ.get("DOC_ENGINE_LLM_PROVIDER")
        or "none"
    )
    resolved_model = (
        model
        or file_cfg.get("model")
        or os.environ.get("DOC_ENGINE_LLM_MODEL")
        or ""
    )
    prov_norm = str(resolved_provider).strip().lower()
    if prov_norm == "anthropic":
        prov_norm = "claude"

    env_url = os.environ.get("DOC_ENGINE_LLM_BASE_URL") or (
        os.environ.get("OLLAMA_HOST") if prov_norm == "ollama" else ""
    )
    resolved_url = base_url or file_cfg.get("base_url") or env_url or ""

    env_key = os.environ.get("DOC_ENGINE_LLM_API_KEY") or os.environ.get("LLM_API_KEY") or ""
    if not env_key:
        if prov_norm == "openai":
            env_key = os.environ.get("OPENAI_API_KEY", "")
        elif prov_norm == "claude":
            env_key = os.environ.get("ANTHROPIC_API_KEY", "")
        elif prov_norm == "antigravity":
            env_key = os.environ.get("GEMINI_API_KEY", "")
    resolved_key = api_key or file_cfg.get("api_key") or env_key or ""

    resolved_timeout = timeout_seconds if timeout_seconds is not None else int(file_cfg.get("timeout_seconds", 30))

    return LLMConfig(
        provider=str(resolved_provider),
        model=str(resolved_model),
        base_url=str(resolved_url),
        api_key=str(resolved_key),
        temperature=float(file_cfg.get("temperature", 0.0)),
        timeout_seconds=resolved_timeout,
        max_tokens=int(file_cfg.get("max_tokens", 600)),
        seed=int(file_cfg.get("seed", 42)),
    ).normalized()


def _prompt_cache_key(cfg: LLMConfig, system_prompt: str, user_prompt: str) -> str:
    blob = f"{cfg.provider}|{cfg.model}|{cfg.temperature}|{cfg.seed}|{system_prompt}|{user_prompt}"
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def _load_cache(cache_path: Path) -> dict[str, str]:
    if cache_path.is_file():
        try:
            data = json.loads(cache_path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return {str(k): str(v) for k, v in data.items()}
        except Exception:
            pass
    return {}


def _save_cache(cache_path: Path, cache: dict[str, str]) -> None:
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(cache, indent=2, sort_keys=True), encoding="utf-8")


def _build_request(
    cfg: LLMConfig,
    system_prompt: str,
    user_prompt: str,
    json_schema: dict[str, Any] | None = None,
) -> tuple[str, dict[str, str], dict[str, Any]]:
    """Build (url, headers, json_body) for Ollama, OpenAI-compatible, or Claude."""
    headers = {"Content-Type": "application/json"}

    if cfg.provider == "ollama":
        url = f"{cfg.base_url}/api/chat"
        body: dict[str, Any] = {
            "model": cfg.model,
            "stream": False,
            "keep_alive": -1,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "options": {
                "temperature": cfg.temperature,
                "seed": cfg.seed,
                "num_predict": cfg.max_tokens,
                "num_ctx": 2048,
            },
        }
        if json_schema is not None:
            body["format"] = json_schema
        return url, headers, body

    if cfg.provider == "openai":
        url = f"{cfg.base_url}/v1/chat/completions"
        if cfg.api_key:
            headers["Authorization"] = f"Bearer {cfg.api_key}"
        body = {
            "model": cfg.model,
            "temperature": cfg.temperature,
            "seed": cfg.seed,
            "max_tokens": cfg.max_tokens,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        if json_schema is not None:
            body["response_format"] = {"type": "json_object"}
        return url, headers, body

    if cfg.provider == "claude":
        url = f"{cfg.base_url}/v1/messages"
        if cfg.api_key:
            headers["x-api-key"] = cfg.api_key
        headers["anthropic-version"] = "2023-06-01"
        body = {
            "model": cfg.model,
            "max_tokens": cfg.max_tokens,
            "temperature": cfg.temperature,
            "system": system_prompt,
            "messages": [
                {"role": "user", "content": user_prompt},
            ],
        }
        return url, headers, body

    raise ValueError(f"Cannot build HTTP request for provider '{cfg.provider}'.")


_THINK_BLOCK_RE = re.compile(r"<think>[\s\S]*?</think>\s*", re.IGNORECASE)


def _strip_reasoning_tags(text: str) -> str:
    """Remove <think>...</think> reasoning blocks emitted by DeepSeek-R1 style models."""
    return _THINK_BLOCK_RE.sub("", text).strip()


def _extract_response_text(cfg: LLMConfig, payload: dict[str, Any]) -> str:
    if cfg.provider == "ollama":
        raw = str((payload.get("message") or {}).get("content", "")).strip()
        return _strip_reasoning_tags(raw)
    if cfg.provider == "openai":
        choices = payload.get("choices") or []
        if choices:
            raw = str((choices[0].get("message") or {}).get("content", "")).strip()
            return _strip_reasoning_tags(raw)
        return ""
    if cfg.provider == "claude":
        blocks = payload.get("content") or []
        texts = [str(b.get("text", "")) for b in blocks if isinstance(b, dict) and b.get("type") == "text"]
        return _strip_reasoning_tags("\n".join(texts).strip())
    return ""


def _call_antigravity_sdk(cfg: LLMConfig, system_prompt: str, user_prompt: str) -> str | None:
    """Invoke the optional google-antigravity Python SDK in read-only mode."""
    import asyncio

    try:
        from google.antigravity import Agent, LocalAgentConfig  # type: ignore[import-not-found]
    except ImportError:
        return None

    if cfg.api_key and not os.environ.get("GEMINI_API_KEY"):
        os.environ["GEMINI_API_KEY"] = cfg.api_key

    async def _run() -> str:
        agent_cfg = LocalAgentConfig(system_instructions=system_prompt)
        async with Agent(agent_cfg) as agent:
            response = await agent.chat(user_prompt)
            chunks: list[str] = []
            async for token in response:
                chunks.append(str(token))
            return "".join(chunks).strip()

    try:
        text = asyncio.run(asyncio.wait_for(_run(), timeout=cfg.timeout_seconds))
        return text or None
    except Exception:
        return None


def _trace_llm_enabled() -> bool:
    """Return True unless DOC_ENGINE_LLM_TRACE is explicitly disabled (0/false/no)."""
    return os.environ.get("DOC_ENGINE_LLM_TRACE", "1").strip().lower() not in ("0", "false", "no", "off")


def _log_llm_io(label: str, text: str) -> None:
    if _trace_llm_enabled():
        print(f"[llm_enhancer] --- {label} ---\n{text}\n[llm_enhancer] --- END {label} ---", file=sys.stderr, flush=True)


def call_llm(
    cfg: LLMConfig,
    system_prompt: str,
    user_prompt: str,
    cache_path: Path | None = None,
    json_schema: dict[str, Any] | None = None,
) -> tuple[str | None, bool]:
    """Call configured LLM with content-hash caching, optional JSON schema, and graceful fallback.

    Returns (text_or_none, cache_hit).
    """
    cfg = cfg.normalized()
    if cfg.provider == "none":
        return None, False

    schema_sig = json.dumps(json_schema, sort_keys=True) if json_schema is not None else ""
    key = _prompt_cache_key(cfg, system_prompt, f"{user_prompt}|{schema_sig}")
    cache = _load_cache(cache_path) if cache_path else {}
    if key in cache:
        cached = cache[key]
        print(
            f"[llm_enhancer] CACHE HIT {cfg.provider}:{cfg.model} key={key[:12]} ({len(cached)} chars)",
            file=sys.stderr,
            flush=True,
        )
        _log_llm_io("SYSTEM PROMPT", system_prompt)
        _log_llm_io("USER PROMPT", user_prompt)
        _log_llm_io("RESPONSE (CACHED)", cached)
        return cached, True

    if cfg.provider == "antigravity":
        t0 = time.monotonic()
        print(
            f"[llm_enhancer] CALL -> antigravity:{cfg.model} "
            f"(prompt_chars={len(system_prompt) + len(user_prompt)}, timeout={cfg.timeout_seconds}s)",
            file=sys.stderr,
            flush=True,
        )
        _log_llm_io("SYSTEM PROMPT", system_prompt)
        _log_llm_io("USER PROMPT", user_prompt)
        text = _call_antigravity_sdk(cfg, system_prompt, user_prompt)
        elapsed = time.monotonic() - t0
        if text:
            print(
                f"[llm_enhancer] OK <- antigravity:{cfg.model} in {elapsed:.2f}s ({len(text)} chars)",
                file=sys.stderr,
                flush=True,
            )
            _log_llm_io("RESPONSE", text)
            if cache_path:
                cache[key] = text
                _save_cache(cache_path, cache)
        else:
            print(
                f"[llm_enhancer] WARNING: antigravity:{cfg.model} returned no text after {elapsed:.2f}s",
                file=sys.stderr,
                flush=True,
            )
        return (text or None), False

    url, headers, body = _build_request(cfg, system_prompt, user_prompt, json_schema=json_schema)
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    max_attempts = 2
    for attempt in range(1, max_attempts + 1):
        t0 = time.monotonic()
        print(
            f"[llm_enhancer] CALL -> POST {url} "
            f"(provider={cfg.provider}, model={cfg.model}, attempt={attempt}/{max_attempts}, "
            f"prompt_chars={len(system_prompt) + len(user_prompt)}, "
            f"max_tokens={cfg.max_tokens}, timeout={cfg.timeout_seconds}s)",
            file=sys.stderr,
            flush=True,
        )
        if attempt == 1:
            _log_llm_io("SYSTEM PROMPT", system_prompt)
            _log_llm_io("USER PROMPT", user_prompt)
        try:
            with urllib.request.urlopen(req, timeout=cfg.timeout_seconds) as resp:
                status = getattr(resp, "status", 200)
                raw = resp.read().decode("utf-8", errors="replace")
                elapsed = time.monotonic() - t0
                data = json.loads(raw)
                text = _extract_response_text(cfg, data)
                if not text:
                    raw_content = ""
                    if cfg.provider == "ollama":
                        raw_content = str((data.get("message") or {}).get("content", ""))
                    elif cfg.provider == "openai":
                        choices = data.get("choices") or []
                        if choices:
                            raw_content = str((choices[0].get("message") or {}).get("content", ""))
                    elif cfg.provider == "claude":
                        blocks = data.get("content") or []
                        raw_content = "\n".join(str(b.get("text", "")) for b in blocks if isinstance(b, dict))
                    if raw_content.strip():
                        print(
                            f"[llm_enhancer] WARNING: {cfg.provider}:{cfg.model} returned empty content after "
                            f"stripping <think> reasoning block (raw_chars={len(raw_content)}, max_tokens={cfg.max_tokens}). "
                            f"Increase max_tokens or use a non-thinking model.",
                            file=sys.stderr,
                            flush=True,
                        )
                        _log_llm_io("RAW RESPONSE", raw_content)
                    else:
                        print(
                            f"[llm_enhancer] WARNING: {cfg.provider}:{cfg.model} returned empty content "
                            f"(HTTP {status} in {elapsed:.2f}s, body_bytes={len(raw)})",
                            file=sys.stderr,
                            flush=True,
                        )
                else:
                    print(
                        f"[llm_enhancer] OK <- HTTP {status} in {elapsed:.2f}s "
                        f"(body_bytes={len(raw)}, final_chars={len(text)})",
                        file=sys.stderr,
                        flush=True,
                    )
                    _log_llm_io("RESPONSE", text)
                if text and cache_path:
                    cache[key] = text
                    _save_cache(cache_path, cache)
                return (text or None), False
        except urllib.error.HTTPError as exc:
            elapsed = time.monotonic() - t0
            print(
                f"[llm_enhancer] WARNING: {cfg.provider}:{cfg.model} HTTP {exc.code} at {url} after {elapsed:.2f}s: {exc}",
                file=sys.stderr,
                flush=True,
            )
            if attempt < max_attempts and exc.code in (500, 502, 503, 504):
                print("[llm_enhancer] RETRY: waiting 8s for server recovery...", file=sys.stderr, flush=True)
                time.sleep(8)
                continue
            return None, False
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError) as exc:
            elapsed = time.monotonic() - t0
            print(
                f"[llm_enhancer] WARNING: {cfg.provider}:{cfg.model} call failed at {url} after {elapsed:.2f}s: {exc}",
                file=sys.stderr,
                flush=True,
            )
            if attempt < max_attempts and isinstance(exc, (ConnectionResetError, urllib.error.URLError)):
                print("[llm_enhancer] RETRY: waiting 8s for server recovery...", file=sys.stderr, flush=True)
                time.sleep(8)
                continue
            return None, False
    return None, False


def _extract_json_dict(raw_text: str) -> dict[str, Any] | None:
    """Safely parse a JSON object from an LLM response (tolerating markdown fences)."""
    cleaned = raw_text.strip()
    fence = re.search(r"```(?:json)?\s*\n([\s\S]*?)```", cleaned, re.IGNORECASE)
    if fence:
        cleaned = fence.group(1).strip()
    try:
        obj = json.loads(cleaned)
        return obj if isinstance(obj, dict) else None
    except Exception:
        # Try slicing outermost {...}
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end > start:
            try:
                obj = json.loads(cleaned[start : end + 1])
                return obj if isinstance(obj, dict) else None
            except Exception:
                return None
    return None


def _deduplicate_sentences(text: str) -> str:
    """Remove verbatim repeated sentences emitted by small local LLMs while preserving order."""
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    if len(parts) <= 1:
        return text.strip()
    seen: set[str] = set()
    unique: list[str] = []
    for sentence in parts:
        norm = " ".join(sentence.lower().split())
        if norm and norm not in seen:
            seen.add(norm)
            unique.append(sentence.strip())
    return " ".join(unique)


def _has_placeholder(text: str) -> bool:
    """Detect template placeholders like <exact_entity_name> echoed by small models."""
    return bool(re.search(r"<[a-zA-Z_][a-zA-Z0-9_ ]{2,40}>", text))


def verify_llm_output_against_kg(text: str, allowed_tokens: set[str]) -> list[str]:
    """Programmatically verify backticked identifiers in LLM text against known KG tokens.

    Returns a sorted list of ungrounded/unknown identifiers (empty list = verified clean).
    """
    allowed_low = {t.lower() for t in allowed_tokens if t}
    unknown: set[str] = set()
    for tok in re.findall(r"`([A-Za-z0-9_./:-]{2,80})`", text):
        low = tok.lower()
        tail = low.split("/")[-1].split(".")[-1]
        if low not in allowed_low and tail not in allowed_low:
            unknown.add(tok)
    return sorted(unknown)


def _chunked(items: list[Any], size: int) -> list[list[Any]]:
    return [items[i : i + size] for i in range(0, len(items), size)]


def _safe_call_llm(
    cfg: LLMConfig,
    sys_prompt: str,
    user_prompt: str,
    cache_path: Path | None = None,
    json_schema: dict[str, Any] | None = None,
) -> tuple[str | None, bool]:
    """Call call_llm passing json_schema when supported (safe for mocked test signatures)."""
    if json_schema is None:
        return call_llm(cfg, sys_prompt, user_prompt, cache_path=cache_path)
    try:
        return call_llm(cfg, sys_prompt, user_prompt, cache_path=cache_path, json_schema=json_schema)
    except TypeError:
        return call_llm(cfg, sys_prompt, user_prompt, cache_path=cache_path)


def _fmt_duration(seconds: float) -> str:
    s = max(0, int(round(seconds)))
    if s >= 3600:
        return f"{s // 3600}h{(s % 3600) // 60:02d}m"
    if s >= 60:
        return f"{s // 60}m{s % 60:02d}s"
    return f"{s}s"


def enhance_narratives_with_llm(
    cfg: LLMConfig,
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    business_rules: list[BusinessRule],
    narratives: DocumentationNarratives,
    cache_path: Path | None = None,
    stages: set[str] | None = None,
) -> dict[str, Any]:
    """Enhance HLD & LLD narratives across 5 grounded stages with NO call-count cap.

    Every structured stage uses JSON-schema grammar constraints (Ollama `format`),
    validates keys & rejects placeholders against real Knowledge Graph facts,
    caches every response by SHA-256, and logs live `[k/N | % | ETA]` progress.
    """
    cfg = cfg.normalized()
    stats: dict[str, Any] = {
        "provider": cfg.provider,
        "model": cfg.model,
        "enhanced": False,
        "cache_hits": 0,
        "calls_made": 0,
        "fallback_used": False,
        "rejected_hallucinations": 0,
        "hld_layers_enhanced": False,
        "flows_enhanced": 0,
        "modules_enhanced": 0,
        "rules_enhanced": 0,
        "functions_enhanced": 0,
    }
    if cfg.provider == "none":
        return stats

    enabled = {s.strip().lower() for s in (stages or {"hld", "layers", "flows", "modules", "rules", "functions"})}
    if "all" in enabled:
        enabled = {"hld", "layers", "flows", "modules", "rules", "functions"}

    # Pre-compute stage worklists for accurate [k/N | % | ETA] progress reporting
    all_flow_ucs = [u for u in use_cases if u.call_trace or u.main_flow] if "flows" in enabled else []
    flow_chunks = _chunked(all_flow_ucs, 8)

    candidate_mods = []
    if "modules" in enabled:
        for mod in sorted(analysis.modules, key=lambda m: (-m.file_count, m.name)):
            mn = narratives.modules.get(mod.name)
            if mn is None:
                continue
            mod_files = [f for f in analysis.files if f.module_name == mod.name]
            mod_ucs = [u for u in use_cases if u.module_name == mod.name]
            mod_entities = sorted(
                {
                    db.name
                    for f in mod_files
                    for db in f.database_entities
                    if db.kind in ("table", "entity", "view", "procedure")
                }
            )
            mod_eps = [f"{ep.method} {ep.path}" for f in mod_files for ep in f.endpoints][:12]
            mod_fns = sorted({fn.name for f in mod_files for fn in f.functions if not fn.name.startswith("anon_")})[:15]
            if mod_ucs or mod_eps or mod_entities or mod_fns:
                candidate_mods.append((mod, mn, mod_entities, mod_eps, mod_ucs, mod_fns))

    rule_chunks = _chunked(business_rules, 10) if "rules" in enabled else []

    all_fn_pairs = []
    if "functions" in enabled:
        for _, mn in narratives.modules.items():
            for fe in mn.file_explanations:
                for fn_exp in fe.function_explanations:
                    if ".anon_" not in fn_exp.qualified_name:
                        all_fn_pairs.append((fn_exp.cyclomatic_complexity, fn_exp, fe.relative_path))
        all_fn_pairs.sort(key=lambda x: (-x[0], x[1].qualified_name))
    fn_chunks = _chunked(all_fn_pairs, 10)

    total_planned = (
        (1 if "hld" in enabled else 0)
        + (1 if "layers" in enabled else 0)
        + len(flow_chunks)
        + len(candidate_mods)
        + len(rule_chunks)
        + len(fn_chunks)
    )
    run_start = time.monotonic()
    live_durations: list[float] = []
    call_idx = 0

    def _log_progress(label: str) -> None:
        nonlocal call_idx
        call_idx += 1
        pct = (call_idx / total_planned * 100.0) if total_planned else 100.0
        elapsed = time.monotonic() - run_start
        remaining = max(0, total_planned - call_idx + 1)
        if live_durations:
            avg_s = sum(live_durations) / len(live_durations)
            eta_str = _fmt_duration(avg_s * remaining)
        else:
            eta_str = "estimating..."
        print(
            f"[llm_enhancer] PROGRESS [{call_idx}/{total_planned} · {pct:5.1f}% · "
            f"elapsed={_fmt_duration(elapsed)} · ETA={eta_str}] {label}",
            file=sys.stderr,
            flush=True,
        )

    def _tracked_call(
        label: str,
        sys_p: str,
        usr_p: str,
        json_schema: dict[str, Any] | None = None,
    ) -> tuple[str | None, bool]:
        _log_progress(label)
        t0 = time.monotonic()
        res_text, is_hit = _safe_call_llm(cfg, sys_p, usr_p, cache_path=cache_path, json_schema=json_schema)
        dt = time.monotonic() - t0
        if not is_hit:
            live_durations.append(dt)
        stats["calls_made"] += 1
        if is_hit:
            stats["cache_hits"] += 1
        return res_text, is_hit

    badge = f"[Prose enhanced via {cfg.provider}:{cfg.model} · Grounded in deterministic AST/Graph] "
    real_entities = sorted(
        {db.name for f in analysis.files for db in f.database_entities if db.kind in ("table", "entity", "view", "procedure")}
    )

    # --- Stage 1: HLD Executive Business Overview ---
    if "hld" in enabled:
        facts = {
            "repo": analysis.repo_name,
            "desc": (analysis.project_description or "")[:240],
            "modules": [
                {"name": m.name, "langs": m.languages[:3], "fws": m.frameworks[:3], "files": m.file_count}
                for m in analysis.modules
            ],
            "use_cases": [u.name for u in use_cases[:15]],
            "entities": real_entities[:15],
            "risks": len(analysis.risk_findings),
        }
        sys_prompt = (
            "You are a Principal Software Architect. Using ONLY the JSON facts provided, "
            "write one crisp 3-5 sentence business overview. Do not invent facts or numbers."
        )
        text, _ = _tracked_call("Stage 1: HLD Executive Overview", sys_prompt, json.dumps(facts, separators=(",", ":"), sort_keys=True))
        if text and not _has_placeholder(text):
            narratives.hld.project_business_purpose = _deduplicate_sentences(text)
            stats["enhanced"] = True
        else:
            if text:
                stats["rejected_hallucinations"] += 1
            stats["fallback_used"] = True

    # --- Stage 2: HLD Architecture, Security & Data-Layer Narratives ---
    if "layers" in enabled:
        layer_facts = {
            "current_style": narratives.hld.architectural_style,
            "layers": {k: len(v) for k, v in (narratives.hld.architectural_layers or {}).items()},
            "entities": real_entities[:15],
            "endpoint_count": sum(len(f.endpoints) for f in analysis.files),
            "frameworks": sorted({fw for m in analysis.modules for fw in m.frameworks}),
            "security_summary": narratives.hld.security_and_validation_posture[:240],
            "container_risks": len(analysis.risk_findings),
        }
        layer_schema = {
            "type": "object",
            "properties": {
                "executive_overview": {"type": "string"},
                "data_layer_summary": {"type": "string"},
                "security_and_validation_posture": {"type": "string"},
            },
            "required": ["executive_overview", "data_layer_summary", "security_and_validation_posture"],
        }
        layer_sys = (
            "You are a Principal Software Architect writing an HLD. Return ONLY a valid JSON object with keys "
            "`executive_overview`, `data_layer_summary`, and `security_and_validation_posture` "
            "(each a concise 2-3 sentence string grounded strictly in the provided JSON facts). "
            "No markdown fences or extra text."
        )
        layer_text, _ = _tracked_call(
            "Stage 2: HLD Architecture, Data & Security",
            layer_sys,
            json.dumps(layer_facts, separators=(",", ":"), sort_keys=True),
            json_schema=layer_schema,
        )
        layer_obj = _extract_json_dict(layer_text) if layer_text else None
        if layer_obj:
            for field_name in ("executive_overview", "data_layer_summary", "security_and_validation_posture"):
                val = layer_obj.get(field_name)
                if isinstance(val, str) and len(val.strip()) >= 20 and not _has_placeholder(val):
                    setattr(narratives.hld, field_name, _deduplicate_sentences(val.strip()))
                    stats["hld_layers_enhanced"] = True
                    stats["enhanced"] = True
        elif not layer_text:
            stats["fallback_used"] = True

    # --- Stage 3: HLD End-to-End Flow Walkthroughs (ALL use cases, chunked by 8) ---
    new_flows: list[str] = []
    for ci, chunk in enumerate(flow_chunks, start=1):
        flow_facts = {
            "flows": [
                {
                    "id": u.use_case_id,
                    "name": u.name,
                    "trigger": u.trigger_signature,
                    "trace": [s.qualified_name for s in u.call_trace[:8]],
                    "entities": u.data_entities[:5],
                }
                for u in chunk
            ]
        }
        flow_schema = {
            "type": "object",
            "properties": {u.use_case_id: {"type": "string"} for u in chunk},
            "required": [u.use_case_id for u in chunk],
        }
        flow_sys = (
            "You are a Principal Software Architect. Return ONLY a valid JSON object mapping each exact use-case `id` "
            "to one crisp 1-2 sentence end-to-end business flow description grounded strictly in the JSON input. "
            "No markdown fences or extra text."
        )
        flow_text, _ = _tracked_call(
            f"Stage 3: Flows chunk {ci}/{len(flow_chunks)}",
            flow_sys,
            json.dumps(flow_facts, separators=(",", ":"), sort_keys=True),
            json_schema=flow_schema,
        )
        flow_obj = _extract_json_dict(flow_text) if flow_text else None
        if flow_obj:
            valid_uc_ids = {u.use_case_id: u for u in chunk}
            for uc_id, desc in flow_obj.items():
                if uc_id in valid_uc_ids and isinstance(desc, str) and desc.strip() and not _has_placeholder(desc):
                    u = valid_uc_ids[uc_id]
                    new_flows.append(f"**{u.use_case_id} ({u.name}):** {desc.strip()} _(Source: `{u.file_path}`)_")
                    stats["flows_enhanced"] += 1
                    stats["enhanced"] = True
        elif not flow_text:
            stats["fallback_used"] = True
    if new_flows:
        narratives.hld.end_to_end_flows = new_flows

    # --- Stage 4: LLD Per-Module Executive Summaries (ALL active modules) ---
    mod_enhanced = 0
    for mi, (mod, mn, mod_entities, mod_eps, mod_ucs, mod_fns) in enumerate(candidate_mods, start=1):
        mod_facts = {
            "module": mod.name,
            "files": mod.file_count,
            "languages": mod.languages,
            "frameworks": mod.frameworks,
            "endpoints": mod_eps,
            "entities": mod_entities,
            "use_cases": [u.name for u in mod_ucs[:10]],
            "key_functions": mod_fns,
        }
        mod_sys_prompt = (
            "You are a Principal Software Architect. Using ONLY the JSON facts provided, "
            "write one concise 2-3 sentence technical & business summary for this module's LLD. "
            "Do not invent facts, files, or numbers."
        )
        mod_text, _ = _tracked_call(
            f"Stage 4: Module '{mod.name}' ({mi}/{len(candidate_mods)})",
            mod_sys_prompt,
            json.dumps(mod_facts, separators=(",", ":"), sort_keys=True),
        )
        if mod_text and not _has_placeholder(mod_text):
            mn.executive_summary = _deduplicate_sentences(mod_text)
            mod_enhanced += 1
            stats["enhanced"] = True
        else:
            if mod_text:
                stats["rejected_hallucinations"] += 1
            stats["fallback_used"] = True
    stats["modules_enhanced"] = mod_enhanced

    # --- Stage 5a: LLD Business Rules Phrasing (ALL rules, chunked by 10) ---
    rule_map = {r.rule_id: r for r in business_rules}
    for ri, chunk in enumerate(rule_chunks, start=1):
        rule_facts = {
            "rules": [
                {"id": r.rule_id, "type": r.rule_type, "condition": r.condition[:100], "outcome": r.outcome_message[:100]}
                for r in chunk
            ]
        }
        rule_schema = {
            "type": "object",
            "properties": {r.rule_id: {"type": "string"} for r in chunk},
            "required": [r.rule_id for r in chunk],
        }
        rule_sys = (
            "You are a Principal Business Analyst. Return ONLY a valid JSON object mapping each exact rule `id` "
            "to one clear, plain-English business rule sentence preserving the exact condition and outcome. "
            "No markdown fences or extra text."
        )
        rule_text, _ = _tracked_call(
            f"Stage 5a: Business Rules chunk {ri}/{len(rule_chunks)}",
            rule_sys,
            json.dumps(rule_facts, separators=(",", ":"), sort_keys=True),
            json_schema=rule_schema,
        )
        rule_obj = _extract_json_dict(rule_text) if rule_text else None
        if rule_obj:
            for rid, phrased in rule_obj.items():
                if rid in rule_map and isinstance(phrased, str) and len(phrased.strip()) >= 10 and not _has_placeholder(phrased):
                    rule_map[rid].plain_english = phrased.strip()
                    stats["rules_enhanced"] += 1
                    stats["enhanced"] = True
        elif not rule_text:
            stats["fallback_used"] = True

    # --- Stage 5b: LLD Function Business Purposes (ALL named functions, chunked by 10) ---
    fn_map = {fexp.qualified_name: fexp for _, fexp, _ in all_fn_pairs}
    for fi, chunk in enumerate(fn_chunks, start=1):
        fn_facts = {
            "functions": [
                {
                    "name": fexp.qualified_name,
                    "role": fexp.business_role,
                    "file": fpath,
                    "flow": fexp.control_flow_text[:80],
                    "effects": fexp.side_effects_text[:70],
                }
                for _, fexp, fpath in chunk
            ]
        }
        fn_schema = {
            "type": "object",
            "properties": {fexp.qualified_name: {"type": "string"} for _, fexp, _ in chunk},
            "required": [fexp.qualified_name for _, fexp, _ in chunk],
        }
        fn_sys = (
            "You are a Principal Software Architect writing an LLD. Return ONLY a valid JSON object mapping each exact "
            "function `name` to one crisp 1-2 sentence business & technical purpose grounded strictly in the JSON input. "
            "No markdown fences or extra text."
        )
        fn_text, _ = _tracked_call(
            f"Stage 5b: Functions chunk {fi}/{len(fn_chunks)}",
            fn_sys,
            json.dumps(fn_facts, separators=(",", ":"), sort_keys=True),
            json_schema=fn_schema,
        )
        fn_obj = _extract_json_dict(fn_text) if fn_text else None
        if fn_obj:
            for qname, desc in fn_obj.items():
                if qname in fn_map and isinstance(desc, str) and len(desc.strip()) >= 12 and not _has_placeholder(desc):
                    fn_map[qname].purpose_text = f"{desc.strip()} [LLM-enhanced]"
                    stats["functions_enhanced"] += 1
                    stats["enhanced"] = True
        elif not fn_text:
            stats["fallback_used"] = True

    return stats


def draft_glossary_with_llm(
    cfg: LLMConfig,
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    output_path: Path,
    cache_path: Path | None = None,
) -> bool:
    """Ask the configured LLM to draft a domain_glossary.draft.yaml for human review."""
    cfg = cfg.normalized()
    if cfg.provider == "none":
        return False

    facts = {
        "repo_name": analysis.repo_name,
        "modules": [m.name for m in analysis.modules],
        "entities": sorted(
            {db.name for f in analysis.files for db in f.database_entities if db.kind in ("table", "entity", "view", "procedure")}
        ),
        "use_cases": [u.name for u in use_cases[:20]],
    }
    sys_prompt = (
        "Return ONLY valid YAML with top-level keys `terms`, `actors`, and `capabilities` "
        "using ONLY the exact entity names and module names from the JSON input. "
        "Do NOT copy placeholder names or invent keys. No markdown fences or extra commentary.\n"
        "Schema:\n"
        "terms:\n"
        "  <exact_entity_name>:\n"
        "    business_name: <Human Readable Name>\n"
        "    owner: TBD\n"
        "    sla: TBD\n"
        "actors:\n"
        "  <ACTOR_KEY>: <Short description>\n"
        "capabilities:\n"
        "  <exact_module_name>: <Short business capability>"
    )
    user_prompt = json.dumps(facts, separators=(",", ":"), sort_keys=True)
    text, _ = call_llm(cfg, sys_prompt, user_prompt, cache_path=cache_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    valid_entities = set(facts["entities"])
    valid_modules = set(facts["modules"])
    if text:
        cleaned = text.strip()
        fence_match = re.search(r"```(?:yaml|yml)?\s*\n([\s\S]*?)```", cleaned, re.IGNORECASE)
        if fence_match:
            cleaned = fence_match.group(1).strip()
        try:
            parsed = yaml.safe_load(cleaned)
            if isinstance(parsed, dict) and any(k in parsed for k in ("terms", "actors", "capabilities")):
                raw_terms = parsed.get("terms") if isinstance(parsed.get("terms"), dict) else {}
                raw_caps = parsed.get("capabilities") if isinstance(parsed.get("capabilities"), dict) else {}
                raw_actors = parsed.get("actors") if isinstance(parsed.get("actors"), dict) else {}

                filtered_terms = {k: v for k, v in raw_terms.items() if str(k) in valid_entities}
                filtered_caps = {k: v for k, v in raw_caps.items() if str(k) in valid_modules}
                dropped = sorted(
                    [str(k) for k in raw_terms if str(k) not in valid_entities]
                    + [str(k) for k in raw_caps if str(k) not in valid_modules]
                )
                if dropped:
                    print(
                        f"[llm_enhancer] WARNING: dropped hallucinated/unknown glossary key(s): {', '.join(dropped)}",
                        file=sys.stderr,
                        flush=True,
                    )
                if filtered_terms or (not valid_entities and filtered_caps):
                    sanitized = {
                        "terms": filtered_terms,
                        "actors": raw_actors,
                        "capabilities": filtered_caps,
                    }
                    output_path.write_text(yaml.safe_dump(sanitized, sort_keys=True), encoding="utf-8")
                    return True
                print(
                    "[llm_enhancer] WARNING: glossary contained no valid repository terms after validation; "
                    "writing deterministic draft scaffold.",
                    file=sys.stderr,
                    flush=True,
                )
        except Exception as exc:
            print(
                f"[llm_enhancer] WARNING: glossary YAML parse failed ({exc}); writing deterministic draft scaffold.",
                file=sys.stderr,
                flush=True,
            )

    # Fallback: write a clean, editable deterministic glossary scaffold
    scaffold = {
        "terms": {
            ent: {"business_name": ent.replace("_", " ").title(), "owner": "TBD", "sla": "TBD"}
            for ent in facts["entities"]
        },
        "actors": {
            "AUTHENTICATED_USER": "Authenticated user interacting with protected routes",
            "EXTERNAL_CLIENT": "Unauthenticated or external API caller",
        },
        "capabilities": {
            mod: f"{mod.replace('-', ' ').replace('_', ' ').title()} Module"
            for mod in facts["modules"]
        },
    }
    output_path.write_text(yaml.safe_dump(scaffold, sort_keys=True), encoding="utf-8")
    return True
