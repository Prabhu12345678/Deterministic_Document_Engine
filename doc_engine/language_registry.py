"""Language & Container Grammar Registry for deterministic AST and manifest parsing."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict

from tree_sitter import Language, Parser
import tree_sitter_language_pack as tslp


@dataclass(frozen=True)
class LanguageSpec:
    """Specification for a supported language or container format."""

    name: str
    ts_grammar: str | None
    category: str  # backend, frontend, systems, database, container, devops, iac
    extensions: tuple[str, ...] = ()
    filenames: tuple[str, ...] = ()
    class_node_types: tuple[str, ...] = ()
    function_node_types: tuple[str, ...] = ()
    import_node_types: tuple[str, ...] = ()
    call_node_types: tuple[str, ...] = ()
    conditional_node_types: tuple[str, ...] = ()
    exception_node_types: tuple[str, ...] = ()
    comment_node_types: tuple[str, ...] = ("comment", "line_comment", "block_comment")
    lizard_supported: bool = False


LANGUAGE_SPECS: Dict[str, LanguageSpec] = {
    "python": LanguageSpec(
        name="python",
        ts_grammar="python",
        category="backend",
        extensions=(".py", ".pyw"),
        class_node_types=("class_definition",),
        function_node_types=("function_definition",),
        import_node_types=("import_statement", "import_from_statement"),
        call_node_types=("call",),
        conditional_node_types=("if_statement", "elif_clause"),
        exception_node_types=("try_statement", "except_clause", "raise_statement"),
        comment_node_types=("comment",),
        lizard_supported=True,
    ),
    "java": LanguageSpec(
        name="java",
        ts_grammar="java",
        category="backend",
        extensions=(".java",),
        class_node_types=("class_declaration", "interface_declaration", "enum_declaration", "record_declaration"),
        function_node_types=("method_declaration", "constructor_declaration"),
        import_node_types=("import_declaration",),
        call_node_types=("method_invocation",),
        conditional_node_types=("if_statement", "switch_expression"),
        exception_node_types=("try_statement", "catch_clause", "throw_statement"),
        comment_node_types=("line_comment", "block_comment"),
        lizard_supported=True,
    ),
    "csharp": LanguageSpec(
        name="csharp",
        ts_grammar="csharp",
        category="backend",
        extensions=(".cs",),
        class_node_types=("class_declaration", "interface_declaration", "struct_declaration", "record_declaration", "enum_declaration"),
        function_node_types=("method_declaration", "constructor_declaration"),
        import_node_types=("using_directive",),
        call_node_types=("invocation_expression",),
        conditional_node_types=("if_statement", "switch_statement"),
        exception_node_types=("try_statement", "catch_clause", "throw_statement"),
        comment_node_types=("comment",),
        lizard_supported=True,
    ),
    "go": LanguageSpec(
        name="go",
        ts_grammar="go",
        category="backend",
        extensions=(".go",),
        class_node_types=("type_declaration", "type_spec"),
        function_node_types=("function_declaration", "method_declaration"),
        import_node_types=("import_declaration", "import_spec"),
        call_node_types=("call_expression",),
        conditional_node_types=("if_statement", "expression_switch_statement"),
        exception_node_types=("defer_statement",),
        comment_node_types=("comment",),
        lizard_supported=True,
    ),
    "php": LanguageSpec(
        name="php",
        ts_grammar="php",
        category="backend",
        extensions=(".php",),
        class_node_types=("class_declaration", "interface_declaration", "trait_declaration"),
        function_node_types=("method_declaration", "function_definition"),
        import_node_types=("namespace_use_declaration",),
        call_node_types=("function_call_expression", "member_call_expression"),
        conditional_node_types=("if_statement", "switch_statement"),
        exception_node_types=("try_statement", "catch_clause", "throw_expression"),
        comment_node_types=("comment",),
        lizard_supported=True,
    ),
    "ruby": LanguageSpec(
        name="ruby",
        ts_grammar="ruby",
        category="backend",
        extensions=(".rb",),
        class_node_types=("class", "module"),
        function_node_types=("method", "singleton_method"),
        import_node_types=("call",),
        call_node_types=("call",),
        conditional_node_types=("if", "unless", "case"),
        exception_node_types=("begin", "rescue"),
        comment_node_types=("comment",),
        lizard_supported=True,
    ),
    "kotlin": LanguageSpec(
        name="kotlin",
        ts_grammar="kotlin",
        category="backend",
        extensions=(".kt", ".kts"),
        class_node_types=("class_declaration", "object_declaration", "interface_declaration"),
        function_node_types=("function_declaration",),
        import_node_types=("import_header",),
        call_node_types=("call_expression",),
        conditional_node_types=("if_expression", "when_expression"),
        exception_node_types=("try_expression", "catch_block"),
        comment_node_types=("line_comment", "multiline_comment"),
        lizard_supported=True,
    ),
    "scala": LanguageSpec(
        name="scala",
        ts_grammar="scala",
        category="backend",
        extensions=(".scala",),
        class_node_types=("class_definition", "object_definition", "trait_definition"),
        function_node_types=("function_definition",),
        import_node_types=("import_declaration",),
        call_node_types=("call_expression",),
        conditional_node_types=("if_expression", "match_expression"),
        exception_node_types=("try_expression", "catch_clause"),
        comment_node_types=("comment", "block_comment"),
        lizard_supported=True,
    ),
    "javascript": LanguageSpec(
        name="javascript",
        ts_grammar="javascript",
        category="frontend",
        extensions=(".js", ".mjs", ".cjs", ".jsx"),
        class_node_types=("class_declaration",),
        function_node_types=("function_declaration", "method_definition", "arrow_function"),
        import_node_types=("import_statement",),
        call_node_types=("call_expression",),
        conditional_node_types=("if_statement", "switch_statement"),
        exception_node_types=("try_statement", "catch_clause", "throw_statement"),
        comment_node_types=("comment",),
        lizard_supported=True,
    ),
    "typescript": LanguageSpec(
        name="typescript",
        ts_grammar="typescript",
        category="frontend",
        extensions=(".ts",),
        class_node_types=("class_declaration", "interface_declaration"),
        function_node_types=("function_declaration", "method_definition", "arrow_function"),
        import_node_types=("import_statement",),
        call_node_types=("call_expression",),
        conditional_node_types=("if_statement", "switch_statement"),
        exception_node_types=("try_statement", "catch_clause", "throw_statement"),
        comment_node_types=("comment",),
        lizard_supported=True,
    ),
    "tsx": LanguageSpec(
        name="tsx",
        ts_grammar="tsx",
        category="frontend",
        extensions=(".tsx", ".astro", ".vue", ".svelte"),
        class_node_types=("class_declaration", "interface_declaration"),
        function_node_types=("function_declaration", "method_definition", "arrow_function"),
        import_node_types=("import_statement",),
        call_node_types=("call_expression",),
        conditional_node_types=("if_statement", "switch_statement"),
        exception_node_types=("try_statement", "catch_clause", "throw_statement"),
        comment_node_types=("comment",),
        lizard_supported=True,
    ),
    "c": LanguageSpec(
        name="c",
        ts_grammar="c",
        category="systems",
        extensions=(".c", ".h"),
        class_node_types=("struct_specifier", "enum_specifier"),
        function_node_types=("function_definition",),
        import_node_types=("preproc_include",),
        call_node_types=("call_expression",),
        conditional_node_types=("if_statement", "switch_statement"),
        comment_node_types=("comment",),
        lizard_supported=True,
    ),
    "cpp": LanguageSpec(
        name="cpp",
        ts_grammar="cpp",
        category="systems",
        extensions=(".cpp", ".cc", ".cxx", ".hpp", ".hh"),
        class_node_types=("class_specifier", "struct_specifier"),
        function_node_types=("function_definition",),
        import_node_types=("preproc_include",),
        call_node_types=("call_expression",),
        conditional_node_types=("if_statement", "switch_statement"),
        exception_node_types=("try_statement", "catch_clause", "throw_statement"),
        comment_node_types=("comment",),
        lizard_supported=True,
    ),
    "rust": LanguageSpec(
        name="rust",
        ts_grammar="rust",
        category="systems",
        extensions=(".rs",),
        class_node_types=("struct_item", "enum_item", "trait_item", "impl_item"),
        function_node_types=("function_item",),
        import_node_types=("use_declaration",),
        call_node_types=("call_expression",),
        conditional_node_types=("if_expression", "match_expression"),
        comment_node_types=("line_comment", "block_comment"),
        lizard_supported=True,
    ),
    "sql": LanguageSpec(
        name="sql",
        ts_grammar="sql",
        category="database",
        extensions=(".sql",),
        class_node_types=("create_table", "create_view"),
        function_node_types=("create_function",),
        comment_node_types=("comment", "marginalia"),
    ),
    "dockerfile": LanguageSpec(
        name="dockerfile",
        ts_grammar="dockerfile",
        category="container",
        extensions=(".dockerfile",),
        filenames=("Dockerfile", ".dockerignore"),
        comment_node_types=("comment",),
    ),
    "docker_compose": LanguageSpec(
        name="docker_compose",
        ts_grammar="yaml",
        category="container",
        filenames=("docker-compose.yml", "docker-compose.yaml"),
        comment_node_types=("comment",),
    ),
    "docker_bake": LanguageSpec(
        name="docker_bake",
        ts_grammar="hcl",
        category="container",
        filenames=("docker-bake.hcl",),
        comment_node_types=("comment",),
    ),
    "bash": LanguageSpec(
        name="bash",
        ts_grammar="bash",
        category="devops",
        extensions=(".sh", ".bash"),
        function_node_types=("function_definition",),
        call_node_types=("command",),
        conditional_node_types=("if_statement", "case_statement"),
        comment_node_types=("comment",),
    ),
    "powershell": LanguageSpec(
        name="powershell",
        ts_grammar="powershell",
        category="devops",
        extensions=(".ps1", ".psm1"),
        function_node_types=("function_statement",),
        conditional_node_types=("if_statement", "switch_statement"),
        comment_node_types=("comment",),
    ),
    "hcl": LanguageSpec(
        name="hcl",
        ts_grammar="hcl",
        category="iac",
        extensions=(".tf", ".tfvars", ".hcl"),
        comment_node_types=("comment",),
    ),
    "yaml": LanguageSpec(
        name="yaml",
        ts_grammar="yaml",
        category="iac",
        extensions=(".yml", ".yaml"),
        comment_node_types=("comment",),
    ),
    "json": LanguageSpec(
        name="json",
        ts_grammar="json",
        category="config",
        extensions=(".json",),
        comment_node_types=(),
    ),
    "toml": LanguageSpec(
        name="toml",
        ts_grammar=None,
        category="config",
        extensions=(".toml",),
        comment_node_types=(),
    ),
    "ini": LanguageSpec(
        name="ini",
        ts_grammar=None,
        category="config",
        extensions=(".ini", ".cfg", ".conf", ".properties"),
        comment_node_types=(),
    ),
    "xml": LanguageSpec(
        name="xml",
        ts_grammar=None,
        category="config",
        extensions=(".xml", ".csproj"),
        comment_node_types=(),
    ),
    "env": LanguageSpec(
        name="env",
        ts_grammar=None,
        category="config",
        extensions=(".env",),
        filenames=(".env.example", ".env.template", ".env.sample"),
        comment_node_types=(),
    ),
}

_EXT_MAP: Dict[str, str] = {}
for _lang, _spec in LANGUAGE_SPECS.items():
    for _ext in _spec.extensions:
        _EXT_MAP[_ext.lower()] = _lang


def detect_language(path: Path) -> str | None:
    """Deterministically detect language or container spec from filename or extension."""
    name = path.name
    lower_name = name.lower()

    if lower_name == "dockerfile" or lower_name.startswith("dockerfile.") or lower_name.endswith(".dockerfile"):
        return "dockerfile"
    if lower_name == ".dockerignore":
        return "dockerfile"
    if lower_name == "docker-bake.hcl":
        return "docker_bake"
    if lower_name.startswith("docker-compose") and (lower_name.endswith(".yml") or lower_name.endswith(".yaml")):
        return "docker_compose"
    if lower_name in (".env", ".env.example", ".env.template", ".env.sample") or lower_name.startswith(".env."):
        return "env"

    ext = path.suffix.lower()
    return _EXT_MAP.get(ext)


_PARSER_CACHE: Dict[str, Parser] = {}
_LANGUAGE_CACHE: Dict[str, Language] = {}


def get_ts_language(grammar_name: str) -> Language | None:
    """Load and cache a tree-sitter Language object offline from local cache."""
    if grammar_name in _LANGUAGE_CACHE:
        return _LANGUAGE_CACHE[grammar_name]
    try:
        lang = tslp.get_language(grammar_name)  # type: ignore[arg-type]
        _LANGUAGE_CACHE[grammar_name] = lang
        return lang
    except Exception as exc:
        import sys
        print(f"[language_registry] WARNING: failed to load tree-sitter grammar '{grammar_name}': {exc}", file=sys.stderr, flush=True)
        return None


def get_ts_parser(language_name: str) -> Parser | None:
    """Return a cached tree-sitter Parser for a registered language."""
    spec = LANGUAGE_SPECS.get(language_name)
    if not spec or not spec.ts_grammar:
        return None
    if language_name in _PARSER_CACHE:
        return _PARSER_CACHE[language_name]
    lang = get_ts_language(spec.ts_grammar)
    if lang is None:
        return None
    parser = Parser(lang)
    _PARSER_CACHE[language_name] = parser
    return parser
