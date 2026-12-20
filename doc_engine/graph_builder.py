"""Code & Container Knowledge Graph Builder using NetworkX."""

from __future__ import annotations

from pathlib import Path
import re

import networkx as nx

from doc_engine.models import BusinessRule, BusinessUseCase, GraphMetrics, RepositoryAnalysis


def build_knowledge_graph(
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    business_rules: list[BusinessRule] | None = None,
) -> tuple[nx.DiGraph, GraphMetrics]:
    """Build a unified directed property graph of code, containers, use cases, and infra."""
    g = nx.DiGraph()

    repo_id = f"repo:{analysis.repo_name}"
    g.add_node(
        repo_id,
        node_type="Repository",
        label=analysis.repo_name,
        master_sha256=analysis.master_sha256,
        git_head_sha=analysis.git_head_sha,
    )

    # 1. Knowledge Graph Hierarchy & Architectural Layer Root Nodes
    hierarchies = {
        "Business": "hierarchy:Business",
        "Data": "hierarchy:Data",
        "Configuration": "hierarchy:Configuration",
    }
    for h_name, h_id in hierarchies.items():
        g.add_node(h_id, node_type="KnowledgeHierarchy", label=h_name)
        g.add_edge(repo_id, h_id, edge_type="CONTAINS")

    layers = {
        "Frontend": "layer:Frontend",
        "Middle_Tier_API": "layer:Middle_Tier_API",
        "Business_Service": "layer:Business_Service",
        "Data_Persistence": "layer:Data_Persistence",
        "Enterprise_Messaging": "layer:Enterprise_Messaging",
        "Configuration_Infra": "layer:Configuration_Infra",
    }
    for l_name, l_id in layers.items():
        g.add_node(l_id, node_type="ArchitecturalLayer", label=l_name)
        g.add_edge(repo_id, l_id, edge_type="CONTAINS")

    # 2. ServiceModules & Build Manifest ExternalDependencies
    for mod in analysis.modules:
        mod_id = f"module:{mod.name}"
        g.add_node(
            mod_id,
            node_type="ServiceModule",
            label=mod.name,
            merkle_sha256=mod.merkle_sha256,
            languages=mod.languages,
            frameworks=mod.frameworks,
        )
        g.add_edge(repo_id, mod_id, edge_type="CONTAINS")

        for bm in mod.build_manifests:
            for dep in bm.dependencies:
                dep_id = f"ext:{bm.ecosystem}:{dep}"
                if not g.has_node(dep_id):
                    g.add_node(dep_id, node_type="ExternalDependency", label=dep, ecosystem=bm.ecosystem)
                g.add_edge(mod_id, dep_id, edge_type="IMPORTS")
                g.add_edge(dep_id, hierarchies["Configuration"], edge_type="IN_HIERARCHY")

    # 2. Dockerfiles -> DockerContainer & ContainerImage
    for df in analysis.dockerfiles:
        mod_name = Path(df.file_path).parts[0] if len(Path(df.file_path).parts) > 1 else "root"
        mod_id = f"module:{mod_name}"
        ctr_id = f"container:{mod_name}"
        g.add_node(ctr_id, node_type="DockerContainer", label=mod_name, dockerfile=df.file_path, sha256=df.sha256_hash)
        g.add_edge(ctr_id, hierarchies["Configuration"], edge_type="IN_HIERARCHY")
        g.add_edge(ctr_id, layers["Configuration_Infra"], edge_type="BELONGS_TO_LAYER")
        if g.has_node(mod_id):
            g.add_edge(mod_id, ctr_id, edge_type="PACKAGED_IN_CONTAINER")
        for stage in df.stages:
            img_id = f"image:{stage.base_image}"
            g.add_node(
                img_id,
                node_type="ContainerImage",
                label=stage.base_image,
                image_sha256=stage.sha256_digest,
                is_pinned=stage.is_pinned,
            )
            g.add_edge(
                ctr_id,
                img_id,
                edge_type="BUILT_FROM_IMAGE",
                image_sha256=stage.sha256_digest,
                stage=stage.stage_name,
            )

    # 3. Docker Compose topologies
    for dc in analysis.compose_files:
        for svc in dc.services:
            ctr_id = f"container:{svc.name}"
            if not g.has_node(ctr_id):
                g.add_node(ctr_id, node_type="DockerContainer", label=svc.name, ports=svc.ports)
            if svc.image:
                img_id = f"image:{svc.image}"
                g.add_node(
                    img_id,
                    node_type="ContainerImage",
                    label=svc.image,
                    image_sha256=svc.image_sha256,
                    is_pinned=svc.is_image_pinned,
                )
                g.add_edge(ctr_id, img_id, edge_type="BUILT_FROM_IMAGE", image_sha256=svc.image_sha256)
            for dep_svc in svc.depends_on:
                dep_ctr_id = f"container:{dep_svc}"
                if not g.has_node(dep_ctr_id):
                    g.add_node(dep_ctr_id, node_type="DockerContainer", label=dep_svc)
                g.add_edge(ctr_id, dep_ctr_id, edge_type="DEPENDS_ON_CONTAINER")

    # 4. Pre-index internal files, classes, and functions for deterministic edge resolution
    class_index: dict[str, str] = {}
    fn_index: dict[str, str] = {}
    file_stem_index: dict[str, str] = {}
    for pf in analysis.files:
        file_id = f"file:{pf.relative_path}"
        rel_no_ext = pf.relative_path.rsplit(".", 1)[0]
        file_stem_index[rel_no_ext] = file_id
        file_stem_index[rel_no_ext.replace("/", ".")] = file_id
        stem = Path(pf.relative_path).stem
        if stem not in ("index", "main", "__init__"):
            file_stem_index.setdefault(f"{pf.module_name}:{stem}", file_id)
            file_stem_index.setdefault(stem, file_id)
        for cls in pf.classes:
            cls_id = f"class:{pf.relative_path}:{cls.name}"
            class_index[f"{pf.module_name}:{cls.name}"] = cls_id
            class_index.setdefault(cls.name, cls_id)
        for fn in pf.functions:
            fn_id = f"fn:{pf.relative_path}:{fn.name}:{fn.start_line}"
            fn_index[f"{pf.relative_path}:{fn.name}"] = fn_id
            fn_index[f"{pf.module_name}:{fn.name}"] = fn_id
            fn_index[fn.qualified_name] = fn_id
            fn_index.setdefault(fn.name, fn_id)

    def _resolve_import_target(raw_imp: str, current_pf_mod: str) -> str | None:
        m = re.search(r"""(?:from\s+['"]?([A-Za-z0-9_./@-]+)['"]?|import\s+['"]?([A-Za-z0-9_./@-]+)['"]?|using\s+([A-Za-z0-9_.]+))""", raw_imp)
        if not m:
            return None
        spec = (m.group(1) or m.group(2) or m.group(3) or "").strip()
        if not spec:
            return None
        cleaned = spec.lstrip("./").replace("\\", "/")
        if cleaned in file_stem_index:
            return file_stem_index[cleaned]
        tail = cleaned.split("/")[-1].split(".")[-1]
        if f"{current_pf_mod}:{tail}" in file_stem_index:
            return file_stem_index[f"{current_pf_mod}:{tail}"]
        if tail in file_stem_index and "/" not in spec and not spec.startswith(("java.", "javax.", "org.springframework", "System.", "Microsoft.", "typing", "pathlib", "os", "re", "json", "react")):
            return file_stem_index[tail]
        return None

    # 5. Files, Classes, Functions, Statements, Endpoints, Topics, DB Entities, SQL Lineage, Config, Infra
    for pf in analysis.files:
        mod_id = f"module:{pf.module_name}"
        file_id = f"file:{pf.relative_path}"
        g.add_node(
            file_id,
            node_type="File",
            label=pf.relative_path,
            language=pf.language,
            sha256=pf.sha256_hash,
        )
        if g.has_node(mod_id):
            g.add_edge(mod_id, file_id, edge_type="CONTAINS")

        for imp in pf.imports:
            resolved_file = _resolve_import_target(imp, pf.module_name)
            if resolved_file and resolved_file != file_id:
                g.add_edge(file_id, resolved_file, edge_type="IMPORTS", resolved=True, raw=imp[:120])
            else:
                imp_id = f"ext:import:{imp[:80]}"
                if not g.has_node(imp_id):
                    g.add_node(imp_id, node_type="ExternalDependency", label=imp[:80])
                g.add_edge(file_id, imp_id, edge_type="IMPORTS", resolved=False)

        for cls in pf.classes:
            cls_id = f"class:{pf.relative_path}:{cls.name}"
            g.add_node(cls_id, node_type="ClassOrComponent", label=cls.name, kind=cls.kind, stereotypes=cls.stereotypes)
            g.add_edge(file_id, cls_id, edge_type="CONTAINS")
            for base in cls.bases:
                base_short = base.split(".")[-1]
                base_id = (
                    class_index.get(f"{pf.module_name}:{base_short}")
                    or class_index.get(base_short)
                    or f"class:ref:{base}"
                )
                is_resolved = not base_id.startswith("class:ref:")
                if not g.has_node(base_id):
                    g.add_node(base_id, node_type="ClassOrComponent", label=base)
                g.add_edge(cls_id, base_id, edge_type="INHERITS_FROM", resolved=is_resolved)

        for fn in pf.functions:
            fn_id = f"fn:{pf.relative_path}:{fn.name}:{fn.start_line}"
            g.add_node(
                fn_id,
                node_type="FunctionOrMethod",
                label=fn.qualified_name,
                cyclomatic_complexity=fn.cyclomatic_complexity,
            )
            g.add_edge(file_id, fn_id, edge_type="CONTAINS")

            # Add statement-level execution chain nodes
            prev_stmt_id: str | None = None
            for idx, stmt in enumerate(fn.statements[:60], start=1):
                stmt_id = f"stmt:{pf.relative_path}:{fn.name}:{stmt.line}:{idx}"
                g.add_node(
                    stmt_id,
                    node_type="Statement",
                    label=f"L{stmt.line} [{stmt.kind}] {stmt.code[:80]}",
                    kind=stmt.kind,
                    line=stmt.line,
                    summary=stmt.summary,
                )
                g.add_edge(fn_id, stmt_id, edge_type="HAS_STATEMENT", order=idx)
                if prev_stmt_id is not None:
                    g.add_edge(prev_stmt_id, stmt_id, edge_type="NEXT_STATEMENT")
                prev_stmt_id = stmt_id
                for tbl in stmt.sql_tables:
                    db_id = f"db:{tbl}"
                    if not g.has_node(db_id):
                        g.add_node(db_id, node_type="DatabaseEntity", label=tbl, table_name=tbl, kind="table")
                    edge_kind = "WRITES_TABLE" if stmt.kind == "state_mutation" else "READS_TABLE"
                    g.add_edge(stmt_id, db_id, edge_type=edge_kind)

            # Resolve call graph edges in source execution order
            ordered_list = fn.ordered_calls or fn.calls
            for order_idx, call in enumerate(ordered_list, start=1):
                short = call.split(".")[-1]
                callee_id = (
                    fn_index.get(f"{pf.relative_path}:{short}")
                    or fn_index.get(f"{pf.module_name}:{short}")
                    or fn_index.get(short)
                    or f"fn:ref:{call}"
                )
                is_resolved = not callee_id.startswith("fn:ref:")
                if not g.has_node(callee_id):
                    g.add_node(callee_id, node_type="FunctionOrMethod", label=call)
                g.add_edge(fn_id, callee_id, edge_type="CALLS", resolved=is_resolved, order=order_idx)

        for sref in pf.sql_references:
            db_id = f"db:{sref.table_name}"
            if not g.has_node(db_id):
                g.add_node(db_id, node_type="DatabaseEntity", label=sref.table_name, table_name=sref.table_name, kind="table")
            edge_kind = "WRITES_TABLE" if sref.operation in ("INSERT", "UPDATE", "DELETE", "ALTER") else "READS_TABLE"
            g.add_edge(file_id, db_id, edge_type=edge_kind, operation=sref.operation, line=sref.line)

        for ep in pf.endpoints:
            ep_id = f"endpoint:{ep.method}:{ep.path}"
            g.add_node(ep_id, node_type="APIEndpoint", label=f"{ep.method} {ep.path}", framework=ep.framework)
            if g.has_node(mod_id):
                g.add_edge(mod_id, ep_id, edge_type="EXPOSES_ENDPOINT")
            handler_nid = fn_index.get(f"{pf.relative_path}:{ep.handler_name}") or fn_index.get(f"{pf.module_name}:{ep.handler_name}")
            if handler_nid and g.has_node(handler_nid):
                g.add_edge(ep_id, handler_nid, edge_type="HANDLES_ROUTE")
            g.add_edge(ep_id, hierarchies["Business"], edge_type="IN_HIERARCHY")
            g.add_edge(ep_id, layers["Middle_Tier_API"], edge_type="BELONGS_TO_LAYER")

        for topic in pf.message_topics:
            t_id = f"topic:{topic.topic}"
            g.add_node(t_id, node_type="MessageTopic", label=topic.topic, broker=topic.broker_type)
            edge_t = "CONSUMES_EVENT" if topic.direction == "consume" else "PUBLISHES_EVENT"
            if g.has_node(mod_id):
                g.add_edge(mod_id, t_id, edge_type=edge_t)
            g.add_edge(t_id, hierarchies["Data"], edge_type="IN_HIERARCHY")
            g.add_edge(t_id, layers["Enterprise_Messaging"], edge_type="BELONGS_TO_LAYER")

        for db in pf.database_entities:
            db_id = f"db:{db.name}"
            g.add_node(db_id, node_type="DatabaseEntity", label=db.name, table_name=db.table_name, kind=db.kind)
            if g.has_node(mod_id):
                g.add_edge(mod_id, db_id, edge_type="MAPS_TO_TABLE")
            for fk in db.foreign_keys:
                ref_tbl = fk.get("ref_table", "")
                if ref_tbl:
                    ref_id = f"db:{ref_tbl}"
                    if not g.has_node(ref_id):
                        g.add_node(ref_id, node_type="DatabaseEntity", label=ref_tbl, table_name=ref_tbl, kind="table")
                    g.add_edge(
                        db_id,
                        ref_id,
                        edge_type="FOREIGN_KEY_TO",
                        column=fk.get("column", ""),
                        ref_column=fk.get("ref_column", ""),
                    )
            if db.kind in ("table", "entity", "view", "procedure"):
                g.add_edge(db_id, hierarchies["Data"], edge_type="IN_HIERARCHY")
                g.add_edge(db_id, layers["Data_Persistence"], edge_type="BELONGS_TO_LAYER")

        for evar in pf.env_vars_used:
            cfg_id = f"config:{evar}"
            if not g.has_node(cfg_id):
                g.add_node(cfg_id, node_type="ConfigKey", label=evar)
                g.add_edge(cfg_id, hierarchies["Configuration"], edge_type="IN_HIERARCHY")
                g.add_edge(cfg_id, layers["Configuration_Infra"], edge_type="BELONGS_TO_LAYER")
            g.add_edge(file_id, cfg_id, edge_type="USES_CONFIG")

        for inf in pf.infra_resources:
            inf_id = f"infra:{inf.provider}:{inf.resource_type}:{inf.name}"
            g.add_node(inf_id, node_type="InfraResource", label=f"{inf.resource_type}.{inf.name}", provider=inf.provider)
            if g.has_node(mod_id):
                g.add_edge(mod_id, inf_id, edge_type="PROVISIONS_INFRA")
            g.add_edge(inf_id, hierarchies["Configuration"], edge_type="IN_HIERARCHY")
            g.add_edge(inf_id, layers["Configuration_Infra"], edge_type="BELONGS_TO_LAYER")

        if "UI_Component" in pf.stereotypes:
            g.add_edge(file_id, layers["Frontend"], edge_type="BELONGS_TO_LAYER")
            g.add_edge(file_id, hierarchies["Business"], edge_type="IN_HIERARCHY")
        elif "Service_Layer" in pf.stereotypes or "Background_Worker" in pf.stereotypes:
            g.add_edge(file_id, layers["Business_Service"], edge_type="BELONGS_TO_LAYER")
            g.add_edge(file_id, hierarchies["Business"], edge_type="IN_HIERARCHY")
        if "ORM_Entity" in pf.stereotypes or "Database_Object" in pf.stereotypes:
            g.add_edge(file_id, layers["Data_Persistence"], edge_type="BELONGS_TO_LAYER")
            g.add_edge(file_id, hierarchies["Data"], edge_type="IN_HIERARCHY")
        if "Configuration" in pf.stereotypes or pf.config_entries:
            g.add_edge(file_id, layers["Configuration_Infra"], edge_type="BELONGS_TO_LAYER")
            g.add_edge(file_id, hierarchies["Configuration"], edge_type="IN_HIERARCHY")

    # 5b. Cross-layer CALLS_ENDPOINT edges (literal URL references -> backend APIEndpoint)
    endpoint_path_map: dict[str, str] = {}
    for pf in analysis.files:
        for ep in pf.endpoints:
            endpoint_path_map[ep.path] = f"endpoint:{ep.method}:{ep.path}"
    _url_lit_re = re.compile(r"""['"](/[a-zA-Z0-9_./:-]{3,})['"]""")
    for pf in analysis.files:
        file_id = f"file:{pf.relative_path}"
        if not g.has_node(file_id) or not endpoint_path_map:
            continue
        for fn in pf.functions:
            for st in fn.statements:
                if "/" not in st.code:
                    continue
                for um in _url_lit_re.finditer(st.code):
                    lit_url = um.group(1)
                    for ep_path, ep_nid in endpoint_path_map.items():
                        if ep_path != "/" and len(ep_path) > 3 and (ep_path == lit_url or ep_path.endswith(lit_url) or lit_url.endswith(ep_path)):
                            if g.has_node(ep_nid):
                                fn_nid = f"fn:{pf.relative_path}:{fn.name}:{fn.start_line}"
                                if g.has_node(fn_nid):
                                    g.add_edge(fn_nid, ep_nid, edge_type="CALLS_ENDPOINT", line=st.line)
                                else:
                                    g.add_edge(file_id, ep_nid, edge_type="CALLS_ENDPOINT", line=st.line)

    # 6. BusinessUseCase nodes & cross-service edges
    for uc in use_cases:
        uc_id = f"uc:{uc.use_case_id}"
        g.add_node(uc_id, node_type="BusinessUseCase", label=uc.name, trigger=uc.trigger_signature)
        g.add_edge(uc_id, hierarchies["Business"], edge_type="IN_HIERARCHY")
        g.add_edge(uc_id, layers["Business_Service"], edge_type="BELONGS_TO_LAYER")
        mod_id = f"module:{uc.module_name}"
        if g.has_node(mod_id):
            g.add_edge(mod_id, uc_id, edge_type="IMPLEMENTS_USE_CASE")
        for out in uc.outbound_dependencies:
            out_id = f"ext:api:{out}"
            if not g.has_node(out_id):
                g.add_node(out_id, node_type="ExternalDependency", label=out)
            g.add_edge(uc_id, out_id, edge_type="CALLS_API")
        for ev in uc.published_events:
            ev_id = f"topic:{ev}"
            if not g.has_node(ev_id):
                g.add_node(ev_id, node_type="MessageTopic", label=ev)
            g.add_edge(uc_id, ev_id, edge_type="PUBLISHES_EVENT")

    # 7. BusinessRule nodes & ENFORCES_RULE edges (linked to both UseCase and File)
    if business_rules:
        for br in business_rules:
            r_id = f"rule:{br.rule_id}"
            g.add_node(
                r_id,
                node_type="BusinessRule",
                label=f"{br.rule_id}: {br.plain_english[:80]}",
                rule_type=br.rule_type,
                source_file=br.source_file,
                line=br.line,
            )
            g.add_edge(r_id, hierarchies["Business"], edge_type="IN_HIERARCHY")
            if br.use_case_id and g.has_node(f"uc:{br.use_case_id}"):
                g.add_edge(f"uc:{br.use_case_id}", r_id, edge_type="ENFORCES_RULE")
            src_file_id = f"file:{br.source_file}"
            if g.has_node(src_file_id):
                g.add_edge(src_file_id, r_id, edge_type="ENFORCES_RULE")

    # Compute deterministic onboarding metrics (pure-Python PageRank fallback if numpy/scipy absent)
    if g.number_of_nodes() > 0:
        try:
            pr = nx.pagerank(g)
        except ImportError:
            pr = nx.algorithms.link_analysis.pagerank_alg._pagerank_python(g)
    else:
        pr = {}
    top_pr = sorted(((n, round(score, 5)) for n, score in pr.items()), key=lambda x: (-x[1], x[0]))[:15]

    blast_radius: dict[str, int] = {}
    for mod in analysis.modules:
        mod_id = f"module:{mod.name}"
        if g.has_node(mod_id):
            # Reachable nodes from module + reverse dependents of its container
            desc = nx.descendants(g, mod_id)
            ctr_id = f"container:{mod.name}"
            anc = nx.ancestors(g, ctr_id) if g.has_node(ctr_id) else set()
            blast_radius[mod.name] = len(desc | anc)

    module_complexity: dict[str, float] = {}
    for mod in analysis.modules:
        mod_files = [f for f in analysis.files if f.module_name == mod.name]
        ccs = [f.max_cyclomatic_complexity for f in mod_files]
        module_complexity[mod.name] = round(sum(ccs) / len(ccs), 2) if ccs else 1.0

    metrics = GraphMetrics(
        node_count=g.number_of_nodes(),
        edge_count=g.number_of_edges(),
        pagerank_top=top_pr,
        blast_radius=blast_radius,
        module_complexity=module_complexity,
    )
    return g, metrics


def extract_graph_hierarchy(graph: nx.DiGraph) -> dict[str, dict[str, list[str]]]:
    """Query the captured Knowledge Graph for Business/Data/Configuration & 6-Layer hierarchies."""
    hierarchy_map: dict[str, list[str]] = {"Business": [], "Data": [], "Configuration": []}
    layer_map: dict[str, list[str]] = {
        "Frontend": [],
        "Middle_Tier_API": [],
        "Business_Service": [],
        "Data_Persistence": [],
        "Enterprise_Messaging": [],
        "Configuration_Infra": [],
    }

    for u, v, data in graph.edges(data=True):
        etype = data.get("edge_type")
        u_label = f"{graph.nodes[u].get('node_type', '')}: {graph.nodes[u].get('label', u)}"
        if etype == "IN_HIERARCHY":
            h_lbl = graph.nodes[v].get("label", "")
            if h_lbl in hierarchy_map:
                hierarchy_map[h_lbl].append(u_label)
        elif etype == "BELONGS_TO_LAYER":
            l_lbl = graph.nodes[v].get("label", "")
            if l_lbl in layer_map:
                layer_map[l_lbl].append(u_label)

    return {
        "hierarchies": {k: sorted(set(v)) for k, v in hierarchy_map.items()},
        "layers": {k: sorted(set(v)) for k, v in layer_map.items()},
    }


def _compute_metrics(g: nx.DiGraph, analysis: RepositoryAnalysis) -> GraphMetrics:
    """Compute PageRank, blast radius, and module complexity for a Knowledge Graph."""
    if g.number_of_nodes() > 0:
        try:
            pr = nx.pagerank(g)
        except ImportError:
            pr = nx.algorithms.link_analysis.pagerank_alg._pagerank_python(g)
    else:
        pr = {}
    top_pr = sorted(((n, round(score, 5)) for n, score in pr.items()), key=lambda x: (-x[1], x[0]))[:15]

    blast_radius: dict[str, int] = {}
    for mod in analysis.modules:
        mod_id = f"module:{mod.name}"
        if g.has_node(mod_id):
            desc = nx.descendants(g, mod_id)
            ctr_id = f"container:{mod.name}"
            anc = nx.ancestors(g, ctr_id) if g.has_node(ctr_id) else set()
            blast_radius[mod.name] = len(desc | anc)

    module_complexity: dict[str, float] = {}
    for mod in analysis.modules:
        mod_files = [f for f in analysis.files if f.module_name == mod.name]
        ccs = [f.max_cyclomatic_complexity for f in mod_files]
        module_complexity[mod.name] = round(sum(ccs) / len(ccs), 2) if ccs else 1.0

    return GraphMetrics(
        node_count=g.number_of_nodes(),
        edge_count=g.number_of_edges(),
        pagerank_top=top_pr,
        blast_radius=blast_radius,
        module_complexity=module_complexity,
    )


def restore_graph_from_state(prior_state: dict) -> nx.DiGraph:
    """Reconstruct a NetworkX DiGraph from a persisted commit state snapshot."""
    g = nx.DiGraph()
    for node in prior_state.get("graph_nodes", []):
        nid = node["id"]
        attrs = {k: v for k, v in node.items() if k != "id"}
        g.add_node(nid, **attrs)
    for edge in prior_state.get("graph_edges", []):
        src = edge["source"]
        dst = edge["target"]
        attrs = {k: v for k, v in edge.items() if k not in ("source", "target")}
        g.add_edge(src, dst, **attrs)
    return g


def update_knowledge_graph_incremental(
    prior_state: dict,
    analysis: RepositoryAnalysis,
    use_cases: list[BusinessUseCase],
    changed_files: list[str],
    deleted_files: list[str],
    affected_modules: list[str],
    commit_sha: str,
    commit_time_iso: str,
) -> tuple[nx.DiGraph, GraphMetrics]:
    """Update only Knowledge Graph subgraphs for changed/deleted files and modules."""
    g = restore_graph_from_state(prior_state)

    # Update repository root metadata
    repo_id = f"repo:{analysis.repo_name}"
    if g.has_node(repo_id):
        g.nodes[repo_id]["master_sha256"] = analysis.master_sha256
        g.nodes[repo_id]["git_head_sha"] = commit_sha
        g.nodes[repo_id]["commit_time_iso"] = commit_time_iso

    # Prune nodes owned by changed or deleted files and affected modules
    stale_files = set(changed_files) | set(deleted_files)
    nodes_to_remove: list[str] = []
    for nid in list(g.nodes()):
        for rel in stale_files:
            if (
                nid.startswith(f"file:{rel}")
                or nid.startswith(f"class:{rel}:")
                or nid.startswith(f"fn:{rel}:")
                or nid.startswith(f"stmt:{rel}:")
            ):
                nodes_to_remove.append(nid)
        for mod in affected_modules:
            if nid == f"module:{mod}" or nid == f"container:{mod}":
                nodes_to_remove.append(nid)
            if g.nodes[nid].get("node_type") == "BusinessUseCase":
                # Re-evaluate use cases in affected modules
                nodes_to_remove.append(nid)
    g.remove_nodes_from(set(nodes_to_remove))

    # Build fresh subgraph for affected modules/files and merge into g
    affected_set = set(affected_modules)
    sub_analysis = RepositoryAnalysis(
        repo_path=analysis.repo_path,
        repo_name=analysis.repo_name,
        git_head_sha=analysis.git_head_sha,
        master_sha256=analysis.master_sha256,
        files=[f for f in analysis.files if f.module_name in affected_set or f.relative_path in stale_files],
        modules=[m for m in analysis.modules if m.name in affected_set],
        dockerfiles=[d for d in analysis.dockerfiles if (Path(d.file_path).parts[0] if len(Path(d.file_path).parts) > 1 else "root") in affected_set],
        compose_files=analysis.compose_files if "root" in affected_set else [],
        oci_manifests=[],
        build_manifests=[],
        risk_findings=[],
    )
    sub_ucs = [u for u in use_cases if u.module_name in affected_set]
    sub_g, _ = build_knowledge_graph(sub_analysis, sub_ucs)

    for nid, attrs in sub_g.nodes(data=True):
        stamped = dict(attrs)
        if nid.startswith("module:") or nid.startswith("file:") or nid.startswith("uc:") or nid.startswith("container:"):
            stamped["last_updated_commit"] = commit_sha
            stamped["last_updated_time"] = commit_time_iso
        g.add_node(nid, **stamped)
    for u, v, attrs in sub_g.edges(data=True):
        g.add_edge(u, v, **attrs)

    return g, _compute_metrics(g, analysis)
