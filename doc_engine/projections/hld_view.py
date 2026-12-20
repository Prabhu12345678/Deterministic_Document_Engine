"""HLD View Projection: Business Domains, Inferred ADRs, NFRs & Executive Scope."""

from __future__ import annotations

from dataclasses import dataclass, field

from doc_engine.models import BusinessRule, BusinessUseCase, RepositoryAnalysis


@dataclass
class AdrSummary:
    """An Architecture Decision Record deterministically inferred from repository evidence."""

    adr_id: str
    title: str
    status: str
    decision: str
    evidence: str


@dataclass
class HldProjection:
    """Structured executive view model keeping raw code dumps out of the HLD."""

    domain_capabilities: list[dict[str, str]] = field(default_factory=list)
    adrs: list[AdrSummary] = field(default_factory=list)
    nfrs: list[dict[str, str]] = field(default_factory=list)
    in_scope_modules: list[str] = field(default_factory=list)


def _infer_adrs(analysis: RepositoryAnalysis) -> list[AdrSummary]:
    adrs: list[AdrSummary] = []
    idx = 1
    all_fws = {fw for m in analysis.modules for fw in m.frameworks}
    all_langs = {l for m in analysis.modules for l in m.languages}

    if "SQLite (better-sqlite3)" in all_fws:
        adrs.append(AdrSummary(f"ADR-{idx:03d}", "Embedded Relational Persistence (SQLite)", "Accepted", "Use SQLite via better-sqlite3 for low-latency embedded storage.", "Framework detected: SQLite (better-sqlite3)"))
        idx += 1
    if "Spring Boot" in all_fws:
        adrs.append(AdrSummary(f"ADR-{idx:03d}", "JVM Service Runtime (Spring Boot)", "Accepted", "Build backend services using Spring Boot layered MVC/JPA conventions.", "Framework detected: Spring Boot"))
        idx += 1
    if "FastAPI" in all_fws:
        adrs.append(AdrSummary(f"ADR-{idx:03d}", "Async Python API Framework (FastAPI)", "Accepted", "Expose REST APIs with FastAPI and schema validation.", "Framework detected: FastAPI"))
        idx += 1
    if "ASP.NET Core" in all_fws:
        adrs.append(AdrSummary(f"ADR-{idx:03d}", ".NET Web API Runtime (ASP.NET Core)", "Accepted", "Implement HTTP APIs using ASP.NET Core controllers and EF Core.", "Framework detected: ASP.NET Core"))
        idx += 1
    if "Astro" in all_fws:
        adrs.append(AdrSummary(f"ADR-{idx:03d}", "SSR/Island Web Architecture (Astro)", "Accepted", "Deliver web UI and API routes through Astro server-side rendering.", "Framework detected: Astro"))
        idx += 1
    if "Docker" in all_fws or analysis.dockerfiles:
        adrs.append(AdrSummary(f"ADR-{idx:03d}", "Containerized Packaging (Docker)", "Accepted", "Package runtime services as reproducible Docker images.", f"{len(analysis.dockerfiles)} Dockerfile(s) analyzed"))
        idx += 1
    if "Apache Kafka" in all_fws or "Celery" in all_fws:
        adrs.append(AdrSummary(f"ADR-{idx:03d}", "Asynchronous Event-Driven Messaging", "Accepted", "Decouple background workflows via message queues/brokers.", "Broker integration detected in code"))
        idx += 1
    if len(all_langs) >= 4:
        adrs.append(AdrSummary(f"ADR-{idx:03d}", "Polyglot Multi-Runtime Architecture", "Accepted", "Select best-fit language/runtime per service module.", f"Languages: {', '.join(sorted(all_langs)[:8])}"))
    return adrs


def build_hld_projection(
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    business_rules: list[BusinessRule],
) -> HldProjection:
    """Build a crisp executive HLD view model from deterministic repository analysis."""
    domains: list[dict[str, str]] = []
    for mod in analysis.modules:
        mod_ucs = [u for u in use_cases if u.module_name == mod.name]
        mod_eps = sum(len(f.endpoints) for f in analysis.files if f.module_name == mod.name)
        mod_dbs = len({db.name for f in analysis.files if f.module_name == mod.name for db in f.database_entities if db.kind in ("table", "entity", "view")})
        domains.append(
            {
                "module": mod.name,
                "stack": ", ".join((mod.frameworks or mod.languages)[:3]) or "Core",
                "files": str(mod.file_count),
                "endpoints": str(mod_eps),
                "entities": str(mod_dbs),
                "use_cases": str(len(mod_ucs)),
            }
        )

    env_count = len({v for f in analysis.files for v in f.env_vars_used})
    redacted_count = sum(1 for f in analysis.files for ce in f.config_entries if ce.is_redacted)
    nfrs = [
        {"category": "Security & Secrets", "status": "Monitored", "detail": f"{redacted_count} sensitive config key(s) automatically redacted; {env_count} env var name(s) inventoried."},
        {"category": "Supply-Chain Integrity", "status": "Action Needed" if analysis.risk_findings else "Verified", "detail": f"{len(analysis.risk_findings)} unpinned container image risk(s) detected."},
        {"category": "Validation & Rules", "status": "Enforced", "detail": f"{len(business_rules)} deterministic validation/guard rule(s) extracted across endpoints and services."},
        {"category": "Observability & Health", "status": "Check", "detail": f"{sum(1 for f in analysis.files for ep in f.endpoints if 'health' in ep.path.lower())} explicit health endpoint(s) exposed."},
    ]

    return HldProjection(
        domain_capabilities=domains,
        adrs=_infer_adrs(analysis),
        nfrs=nfrs,
        in_scope_modules=[m.name for m in analysis.modules],
    )
