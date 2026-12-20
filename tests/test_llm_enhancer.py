"""Unit tests for optional pluggable LLM enhancer (Ollama, OpenAI, Claude)."""

from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import MagicMock, patch
import urllib.error

import yaml

from doc_engine.business_usecase_extractor import extract_business_use_cases
from doc_engine.llm_enhancer import (
    LLMConfig,
    _build_request,
    _extract_response_text,
    call_llm,
    draft_glossary_with_llm,
    enhance_narratives_with_llm,
    resolve_llm_config,
)
from doc_engine.graph_builder import build_knowledge_graph
from doc_engine.narrative_synthesizer import synthesize_narratives
from doc_engine.parser_engine import analyze_repository


def test_default_provider_none_makes_no_calls():
    cfg = LLMConfig(provider="none")
    with patch("urllib.request.urlopen") as mock_open:
        text, hit = call_llm(cfg, "sys", "usr")
        assert text is None
        assert hit is False
        mock_open.assert_not_called()


def test_resolve_llm_config_from_yaml_and_cli_override(tmp_path: Path):
    cfg_file = tmp_path / "llm.yaml"
    cfg_file.write_text(
        "provider: ollama\nmodel: llama3.2\nbase_url: http://localhost:11434\ntimeout_seconds: 45\n",
        encoding="utf-8",
    )
    resolved = resolve_llm_config(config_file=cfg_file)
    assert resolved.provider == "ollama"
    assert resolved.model == "llama3.2"
    assert resolved.timeout_seconds == 45

    overridden = resolve_llm_config(provider="anthropic", model="claude-3-5-sonnet-latest", api_key="sk-test", config_file=cfg_file)
    assert overridden.provider == "claude"
    assert overridden.model == "claude-3-5-sonnet-latest"
    assert overridden.api_key == "sk-test"


def test_build_request_and_extract_for_all_providers():
    # Ollama
    ol = LLMConfig(provider="ollama", model="llama3.2").normalized()
    url, headers, body = _build_request(ol, "sys", "usr")
    assert url.endswith("/api/chat")
    assert body["model"] == "llama3.2"
    assert _extract_response_text(ol, {"message": {"content": "Hello from Ollama"}}) == "Hello from Ollama"

    # OpenAI-compatible
    oa = LLMConfig(provider="openai", model="gpt-4o-mini", api_key="sk-oa").normalized()
    url, headers, body = _build_request(oa, "sys", "usr")
    assert url.endswith("/v1/chat/completions")
    assert headers["Authorization"] == "Bearer sk-oa"
    assert _extract_response_text(oa, {"choices": [{"message": {"content": "Hello from OpenAI"}}]}) == "Hello from OpenAI"

    # Claude / Anthropic
    cl = LLMConfig(provider="claude", model="claude-3-5-haiku-latest", api_key="sk-ant").normalized()
    url, headers, body = _build_request(cl, "sys", "usr")
    assert url.endswith("/v1/messages")
    assert headers["x-api-key"] == "sk-ant"
    assert headers["anthropic-version"] == "2023-06-01"
    assert _extract_response_text(cl, {"content": [{"type": "text", "text": "Hello from Claude"}]}) == "Hello from Claude"


def test_caching_and_graceful_fallback(tmp_path: Path):
    cache_path = tmp_path / ".llm_cache.json"
    cfg = LLMConfig(provider="ollama", model="llama3.2").normalized()

    mock_resp = MagicMock()
    mock_resp.read.return_value = json.dumps({"message": {"content": "Polished overview."}}).encode("utf-8")
    mock_resp.__enter__.return_value = mock_resp

    with patch("urllib.request.urlopen", return_value=mock_resp) as mock_open:
        t1, h1 = call_llm(cfg, "sys", "prompt1", cache_path=cache_path)
        t2, h2 = call_llm(cfg, "sys", "prompt1", cache_path=cache_path)
        assert t1 == "Polished overview." and h1 is False
        assert t2 == "Polished overview." and h2 is True
        assert mock_open.call_count == 1

    # Unreachable endpoint falls back cleanly
    with patch("urllib.request.urlopen", side_effect=urllib.error.URLError("connection refused")):
        t3, h3 = call_llm(cfg, "sys", "prompt_uncached", cache_path=cache_path)
        assert t3 is None and h3 is False


def test_enhance_narratives_and_draft_glossary(tmp_path: Path):
    analysis = analyze_repository("sample_repo")
    ucs = extract_business_use_cases(analysis)
    graph, metrics = build_knowledge_graph(analysis, ucs)
    narr = synthesize_narratives(analysis, ucs, graph, metrics)

    cfg = LLMConfig(provider="ollama", model="llama3.2").normalized()
    with patch("doc_engine.llm_enhancer.call_llm", return_value=("Executive fintech summary.", False)):
        stats = enhance_narratives_with_llm(cfg, analysis, ucs, [], narr)
        assert stats["enhanced"] is True
        assert stats["provider"] == "ollama" and stats["model"] == "llama3.2"
        assert narr.hld.project_business_purpose == "Executive fintech summary."
        assert stats["modules_enhanced"] >= 1
        assert any(mn.executive_summary == "Executive fintech summary." for mn in narr.modules.values())

    glossary_yaml = "terms:\n  orders:\n    business_name: Order\nactors: {}\ncapabilities: {}\n"
    draft_path = tmp_path / "domain_glossary.draft.yaml"
    with patch("doc_engine.llm_enhancer.call_llm", return_value=(glossary_yaml, False)):
        ok = draft_glossary_with_llm(cfg, analysis, ucs, draft_path)
        assert ok is True
        loaded = yaml.safe_load(draft_path.read_text(encoding="utf-8"))
        assert "orders" in loaded["terms"]

    # Hallucinated term (not in repo entities) must be rejected and replaced by deterministic scaffold
    bad_yaml = "terms:\n  hallucinated_widget:\n    business_name: Fake Widget\nactors: {}\ncapabilities: {}\n"
    bad_draft = tmp_path / "bad_glossary.draft.yaml"
    with patch("doc_engine.llm_enhancer.call_llm", return_value=(bad_yaml, False)):
        ok = draft_glossary_with_llm(cfg, analysis, ucs, bad_draft)
        assert ok is True
        loaded_bad = yaml.safe_load(bad_draft.read_text(encoding="utf-8"))
        assert "hallucinated_widget" not in loaded_bad["terms"]


def test_antigravity_provider_caching_and_fallback(tmp_path: Path, monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-gem-key")
    cfg = resolve_llm_config(provider="antigravity")
    assert cfg.provider == "antigravity"
    assert cfg.api_key == "test-gem-key"
    assert cfg.model == "antigravity-default"

    cache_path = tmp_path / ".llm_cache.json"
    with patch("doc_engine.llm_enhancer._call_antigravity_sdk", return_value="AGY summary.") as mock_sdk:
        t1, h1 = call_llm(cfg, "sys", "usr", cache_path=cache_path)
        t2, h2 = call_llm(cfg, "sys", "usr", cache_path=cache_path)
        assert t1 == "AGY summary." and h1 is False
        assert t2 == "AGY summary." and h2 is True
        assert mock_sdk.call_count == 1

    # Graceful fallback when SDK is absent / returns None
    with patch("doc_engine.llm_enhancer._call_antigravity_sdk", return_value=None):
        t3, h3 = call_llm(cfg, "sys", "other-prompt", cache_path=cache_path)
        assert t3 is None and h3 is False


def test_deepseek_think_tags_are_stripped():
    ol = LLMConfig(provider="ollama", model="deepseek-r1:7b").normalized()
    raw = {"message": {"content": "<think>\nLet me analyze the modules...\n</think>\nClean executive summary."}}
    assert _extract_response_text(ol, raw) == "Clean executive summary."


def test_ollama_host_without_scheme_gets_http_prefix(monkeypatch):
    monkeypatch.setenv("OLLAMA_HOST", "127.0.0.1:11434")
    cfg = resolve_llm_config(provider="ollama", model="deepseek-coder:1.3b")
    assert cfg.base_url == "http://127.0.0.1:11434"
