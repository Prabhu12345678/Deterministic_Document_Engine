"""Core data models for the Deterministic Technical Documentation Engine."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class ParameterInfo:
    """Represents a function or method parameter."""

    name: str
    type_annotation: str = ""
    default_value: str = ""


@dataclass
class StatementInfo:
    """Represents a single executable statement captured in source execution order."""

    line: int
    kind: str  # assign, call, conditional, loop, return, throw, try_catch, db_query, http_call, event_publish, state_mutation, validation, expression
    code: str
    summary: str = ""
    callee: str = ""
    sql_tables: list[str] = field(default_factory=list)


@dataclass
class ConfigEntryInfo:
    """Represents a configuration key/value entry (with secret values redacted)."""

    key: str
    value: str
    source_format: str = ""
    is_redacted: bool = False


@dataclass
class SqlReferenceInfo:
    """Represents a SQL table/view read or write reference discovered in code or SQL."""

    table_name: str
    operation: str  # SELECT, INSERT, UPDATE, DELETE, CREATE, ALTER, REFERENCES, EXECUTE
    file_path: str
    line: int
    function_name: str = ""


@dataclass
class CallTraceStep:
    """Represents a single node in a resolved call trace down to leaf statements."""

    depth: int
    function_name: str
    qualified_name: str
    file_path: str
    module_name: str
    start_line: int
    end_line: int
    business_role: str = ""
    statements: list[StatementInfo] = field(default_factory=list)
    called_from: str = ""
    is_leaf: bool = False


@dataclass
class FunctionInfo:
    """Represents a parsed function, method, or procedure."""

    name: str
    qualified_name: str
    file_path: str
    start_line: int
    end_line: int
    parameters: list[ParameterInfo] = field(default_factory=list)
    return_type: str = ""
    decorators: list[str] = field(default_factory=list)
    docstring: str = ""
    comments: list[str] = field(default_factory=list)
    calls: list[str] = field(default_factory=list)
    ordered_calls: list[str] = field(default_factory=list)
    statements: list[StatementInfo] = field(default_factory=list)
    conditionals: list[str] = field(default_factory=list)
    exception_handlers: list[str] = field(default_factory=list)
    guard_clauses: list[str] = field(default_factory=list)
    state_mutations: list[str] = field(default_factory=list)
    outbound_calls: list[str] = field(default_factory=list)
    published_events: list[str] = field(default_factory=list)
    dynamic_constructs: list[str] = field(default_factory=list)
    cyclomatic_complexity: int = 1
    is_async: bool = False
    visibility: str = "public"


@dataclass
class ClassInfo:
    """Represents a parsed class, interface, struct, or component."""

    name: str
    qualified_name: str
    file_path: str
    start_line: int
    end_line: int
    kind: str = "class"  # class, interface, struct, enum, component, module
    bases: list[str] = field(default_factory=list)
    decorators: list[str] = field(default_factory=list)
    docstring: str = ""
    fields: list[ParameterInfo] = field(default_factory=list)
    methods: list[FunctionInfo] = field(default_factory=list)
    stereotypes: list[str] = field(default_factory=list)
    frameworks: list[str] = field(default_factory=list)


@dataclass
class EndpointInfo:
    """Represents an exposed HTTP/gRPC/WebSocket endpoint."""

    method: str
    path: str
    handler_name: str
    qualified_handler: str
    file_path: str
    line: int
    framework: str = ""
    auth_roles: list[str] = field(default_factory=list)
    validation_rules: list[str] = field(default_factory=list)


@dataclass
class MessageTopicInfo:
    """Represents a Kafka/RabbitMQ/messaging topic binding."""

    topic: str
    direction: str  # consume | publish
    broker_type: str  # kafka | rabbitmq | generic
    handler_name: str
    file_path: str
    line: int


@dataclass
class DatabaseEntityInfo:
    """Represents an ORM entity or SQL table/procedure."""

    name: str
    table_name: str
    kind: str  # table, entity, view, procedure, index, trigger
    file_path: str
    columns: list[ParameterInfo] = field(default_factory=list)
    foreign_keys: list[dict[str, str]] = field(default_factory=list)
    framework: str = ""


@dataclass
class InfraResourceInfo:
    """Represents a Terraform, Kubernetes, or CI/CD resource."""

    resource_type: str
    name: str
    provider: str  # terraform, kubernetes, github_actions, bash, powershell
    file_path: str
    attributes: dict[str, Any] = field(default_factory=dict)


@dataclass
class DockerStageInfo:
    """Represents a single FROM stage in a Dockerfile."""

    stage_index: int
    stage_name: str
    base_image: str
    image_name: str
    tag: str
    sha256_digest: str
    is_pinned: bool
    instructions: list[dict[str, str]] = field(default_factory=list)
    exposed_ports: list[str] = field(default_factory=list)
    healthcheck: str = ""
    entrypoint: str = ""
    cmd: str = ""
    env_vars: dict[str, str] = field(default_factory=dict)
    args: dict[str, str] = field(default_factory=dict)


@dataclass
class DockerfileInfo:
    """Represents a parsed Dockerfile."""

    file_path: str
    sha256_hash: str
    stages: list[DockerStageInfo] = field(default_factory=list)
    risk_findings: list[str] = field(default_factory=list)


@dataclass
class ComposeServiceInfo:
    """Represents a service in docker-compose.yml."""

    name: str
    image: str = ""
    image_sha256: str = ""
    is_image_pinned: bool = False
    build_context: str = ""
    dockerfile: str = ""
    ports: list[str] = field(default_factory=list)
    environment: dict[str, str] = field(default_factory=dict)
    networks: list[str] = field(default_factory=list)
    volumes: list[str] = field(default_factory=list)
    depends_on: list[str] = field(default_factory=list)
    healthcheck: str = ""


@dataclass
class DockerComposeInfo:
    """Represents a parsed docker-compose.yml file."""

    file_path: str
    sha256_hash: str
    services: list[ComposeServiceInfo] = field(default_factory=list)
    networks: list[str] = field(default_factory=list)
    volumes: list[str] = field(default_factory=list)
    risk_findings: list[str] = field(default_factory=list)


@dataclass
class OciImageManifestInfo:
    """Represents an inspected local OCI/Docker tarball or manifest.json."""

    source_path: str
    repo_tags: list[str] = field(default_factory=list)
    config_digest: str = ""
    layer_digests: list[str] = field(default_factory=list)


@dataclass
class BuildManifestInfo:
    """Represents a parsed dependency/build manifest."""

    file_path: str
    ecosystem: str  # maven, npm, pip, dotnet, go, composer, bundler, cargo
    project_name: str = ""
    version: str = ""
    dependencies: list[str] = field(default_factory=list)


@dataclass
class ParsedFile:
    """Complete deterministic parse output for a single file."""

    file_path: str
    relative_path: str
    module_name: str
    language: str
    sha256_hash: str
    line_count: int
    imports: list[str] = field(default_factory=list)
    classes: list[ClassInfo] = field(default_factory=list)
    functions: list[FunctionInfo] = field(default_factory=list)
    endpoints: list[EndpointInfo] = field(default_factory=list)
    message_topics: list[MessageTopicInfo] = field(default_factory=list)
    database_entities: list[DatabaseEntityInfo] = field(default_factory=list)
    infra_resources: list[InfraResourceInfo] = field(default_factory=list)
    config_entries: list[ConfigEntryInfo] = field(default_factory=list)
    sql_references: list[SqlReferenceInfo] = field(default_factory=list)
    env_vars_used: list[str] = field(default_factory=list)
    stereotypes: list[str] = field(default_factory=list)
    frameworks: list[str] = field(default_factory=list)
    comments: list[str] = field(default_factory=list)
    dynamic_constructs: list[str] = field(default_factory=list)
    max_cyclomatic_complexity: int = 1
    avg_cyclomatic_complexity: float = 1.0


@dataclass
class ModuleSummary:
    """Aggregated metadata and Merkle SHA-256 hash for a logical module/service."""

    name: str
    root_path: str
    merkle_sha256: str
    languages: list[str] = field(default_factory=list)
    frameworks: list[str] = field(default_factory=list)
    file_count: int = 0
    files: list[str] = field(default_factory=list)
    build_manifests: list[BuildManifestInfo] = field(default_factory=list)
    dockerfiles: list[DockerfileInfo] = field(default_factory=list)


@dataclass
class RepositoryAnalysis:
    """Top-level output of the Polyglot AST, Docker & SHA-256 Integrity Parser."""

    repo_path: str
    repo_name: str
    git_head_sha: str
    master_sha256: str
    project_description: str = ""
    files: list[ParsedFile] = field(default_factory=list)
    modules: list[ModuleSummary] = field(default_factory=list)
    dockerfiles: list[DockerfileInfo] = field(default_factory=list)
    compose_files: list[DockerComposeInfo] = field(default_factory=list)
    oci_manifests: list[OciImageManifestInfo] = field(default_factory=list)
    build_manifests: list[BuildManifestInfo] = field(default_factory=list)
    risk_findings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class BusinessRule:
    """A lifted deterministic business rule extracted from guard clauses or validations."""

    rule_id: str
    use_case_id: str
    module_name: str
    source_file: str
    line: int
    condition: str
    outcome_message: str
    plain_english: str
    rule_type: str = "validation"  # validation | threshold | authorization | invariant


@dataclass
class StateTransition:
    """A deterministic entity lifecycle state transition."""

    entity_name: str
    from_state: str
    to_state: str
    trigger: str
    source_file: str


@dataclass
class BusinessUseCase:
    """A deterministic business use case extracted from code triggers and flows."""

    use_case_id: str
    name: str
    module_name: str
    trigger_type: str  # HTTP_API, UI_Action, Message_Consumer, Scheduled_Job, CLI_Entry
    trigger_signature: str
    entry_point: str
    file_path: str
    actors: list[str] = field(default_factory=list)
    pre_conditions: list[str] = field(default_factory=list)
    main_flow: list[str] = field(default_factory=list)
    alternate_flows: list[str] = field(default_factory=list)
    post_conditions: list[str] = field(default_factory=list)
    involved_components: list[str] = field(default_factory=list)
    data_entities: list[str] = field(default_factory=list)
    outbound_dependencies: list[str] = field(default_factory=list)
    published_events: list[str] = field(default_factory=list)
    business_rules: list[BusinessRule] = field(default_factory=list)
    journey_steps: list[str] = field(default_factory=list)
    call_trace: list[CallTraceStep] = field(default_factory=list)
    leaf_statements: list[str] = field(default_factory=list)
    trace_complete: bool = False
    dynamic_construct_count: int = 0
    max_complexity: int = 1


@dataclass
class ConfidenceBreakdown:
    """Detailed deterministic confidence score breakdown."""

    target_id: str
    target_name: str
    level: str  # use_case | module | repository
    overall_score: float
    traceability_score: float
    naming_clarity_score: float
    documentation_digest_score: float
    determinism_score: float
    evidence_counts: dict[str, Any] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)


@dataclass
class GraphMetrics:
    """Managed Service onboarding metrics derived from the Knowledge Graph."""

    node_count: int
    edge_count: int
    pagerank_top: list[tuple[str, float]] = field(default_factory=list)
    blast_radius: dict[str, int] = field(default_factory=dict)
    module_complexity: dict[str, float] = field(default_factory=dict)


@dataclass
class UmlDiagramSet:
    """Generated UML diagrams in PlantUML, Mermaid, and rendered PNG paths."""

    component_puml: str
    component_mermaid: str
    deployment_puml: str
    deployment_mermaid: str
    usecase_puml: str = ""
    usecase_mermaid: str = ""
    er_puml: str = ""
    er_mermaid: str = ""
    state_puml: str = ""
    state_mermaid: str = ""
    class_puml_by_module: dict[str, str] = field(default_factory=dict)
    class_mermaid_by_module: dict[str, str] = field(default_factory=dict)
    sequence_puml_by_usecase: dict[str, str] = field(default_factory=dict)
    sequence_mermaid_by_usecase: dict[str, str] = field(default_factory=dict)
    journey_sequence_mermaid: dict[str, str] = field(default_factory=dict)
    rendered_images: dict[str, str] = field(default_factory=dict)
