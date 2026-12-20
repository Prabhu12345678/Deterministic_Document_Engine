"""Pluggable SCIP (Source Code Intelligence Protocol) Knowledge Graph Enricher.

Automatically discovers compiler-grade SCIP index files (`*.scip` protobuf or
`scip_index.json`) emitted by Roslyn (`scip-dotnet`), `scip-typescript`,
`scip-python`, `scip-java`, `scip-go`, `scip-clang`, `scip-php`, or `scip-ruby`,
and enriches the NetworkX Knowledge Graph with exact cross-file definition,
reference, and implementation/inheritance edges.

Includes a minimal zero-dependency protobuf wire decoder so `*.scip` files work
offline without requiring generated `scip_pb2.py` stubs.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import networkx as nx


# --- Minimal protobuf wire decoder (varint + length-delimited fields) ---

def _read_varint(buf: bytes, pos: int) -> tuple[int, int]:
    result = 0
    shift = 0
    n = len(buf)
    while pos < n:
        b = buf[pos]
        pos += 1
        result |= (b & 0x7F) << shift
        if not (b & 0x80):
            return result, pos
        shift += 7
    raise ValueError("Truncated varint in SCIP protobuf")


def _iter_fields(buf: bytes):
    """Yield (field_number, wire_type, value) tuples from raw protobuf bytes."""
    pos = 0
    n = len(buf)
    while pos < n:
        tag, pos = _read_varint(buf, pos)
        field_num = tag >> 3
        wire_type = tag & 0x07
        if wire_type == 0:  # varint
            val, pos = _read_varint(buf, pos)
            yield field_num, wire_type, val
        elif wire_type == 2:  # length-delimited
            length, pos = _read_varint(buf, pos)
            val = buf[pos : pos + length]
            pos += length
            yield field_num, wire_type, val
        elif wire_type == 1:  # 64-bit
            yield field_num, wire_type, buf[pos : pos + 8]
            pos += 8
        elif wire_type == 5:  # 32-bit
            yield field_num, wire_type, buf[pos : pos + 4]
            pos += 4
        else:
            break


def _decode_scip_relationship(buf: bytes) -> dict[str, Any]:
    rel: dict[str, Any] = {"symbol": "", "is_reference": False, "is_implementation": False, "is_type_definition": False}
    for fn, wt, val in _iter_fields(buf):
        if fn == 1 and wt == 2:
            rel["symbol"] = val.decode("utf-8", errors="replace")
        elif fn == 2 and wt == 0:
            rel["is_reference"] = bool(val)
        elif fn == 3 and wt == 0:
            rel["is_implementation"] = bool(val)
        elif fn == 4 and wt == 0:
            rel["is_type_definition"] = bool(val)
    return rel


def _decode_scip_symbol_info(buf: bytes) -> dict[str, Any]:
    info: dict[str, Any] = {"symbol": "", "documentation": [], "relationships": []}
    for fn, wt, val in _iter_fields(buf):
        if fn == 1 and wt == 2:
            info["symbol"] = val.decode("utf-8", errors="replace")
        elif fn == 3 and wt == 2:
            info["documentation"].append(val.decode("utf-8", errors="replace"))
        elif fn == 4 and wt == 2:
            info["relationships"].append(_decode_scip_relationship(val))
    return info


def _decode_scip_occurrence(buf: bytes) -> dict[str, Any]:
    # In scip.proto: 1=range (repeated int32), 2=symbol (string), 3=symbol_roles (int32)
    occ: dict[str, Any] = {"range": [], "symbol": "", "symbol_roles": 0}
    for fn, wt, val in _iter_fields(buf):
        if fn == 1 and wt == 2:
            # packed repeated int32
            p = 0
            while p < len(val):
                v, p = _read_varint(val, p)
                occ["range"].append(v)
        elif fn == 2 and wt == 2:
            occ["symbol"] = val.decode("utf-8", errors="replace")
        elif fn == 3 and wt == 0:
            occ["symbol_roles"] = int(val)
    return occ


def _decode_scip_document(buf: bytes) -> dict[str, Any]:
    # In scip.proto: 1=relative_path, 2=occurrences, 3=symbols, 4=language
    doc: dict[str, Any] = {"relative_path": "", "language": "", "occurrences": [], "symbols": []}
    for fn, wt, val in _iter_fields(buf):
        if fn == 1 and wt == 2:
            doc["relative_path"] = val.decode("utf-8", errors="replace")
        elif fn == 2 and wt == 2:
            doc["occurrences"].append(_decode_scip_occurrence(val))
        elif fn == 3 and wt == 2:
            doc["symbols"].append(_decode_scip_symbol_info(val))
        elif fn == 4 and wt == 2:
            doc["language"] = val.decode("utf-8", errors="replace")
    return doc


def parse_scip_file(path: Path) -> list[dict[str, Any]]:
    """Parse a SCIP protobuf (`*.scip`) or JSON (`scip_index.json`) file into normalized documents."""
    if path.suffix.lower() == ".json":
        try:
            data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
            docs = data.get("documents") if isinstance(data, dict) else []
            return [d for d in docs if isinstance(d, dict) and d.get("relative_path")]
        except Exception:
            return []

    try:
        raw = path.read_bytes()
        docs: list[dict[str, Any]] = []
        # In scip.proto: Index.documents is field 2 (repeated Document)
        for fn, wt, val in _iter_fields(raw):
            if fn == 2 and wt == 2:
                doc = _decode_scip_document(val)
                if doc["relative_path"]:
                    docs.append(doc)
        return docs
    except Exception:
        return []


def discover_scip_indexes(repo_path: str | Path) -> list[Path]:
    """Find any `*.scip` or `scip_index.json` files inside a repository."""
    root = Path(repo_path)
    found: list[Path] = []
    if not root.is_dir():
        return found
    for p in sorted(root.rglob("*.scip")):
        if p.is_file() and ".git" not in p.parts:
            found.append(p)
    for p in sorted(root.rglob("scip_index.json")):
        if p.is_file() and ".git" not in p.parts:
            found.append(p)
    return found


def enrich_graph_with_scip(graph: nx.DiGraph, repo_path: str | Path) -> dict[str, int]:
    """Enrich a Knowledge Graph with compiler-resolved edges from discovered SCIP indexes."""
    indexes = discover_scip_indexes(repo_path)
    stats = {
        "indexes_found": len(indexes),
        "documents": 0,
        "definitions": 0,
        "references": 0,
        "relationships": 0,
        "cross_file_edges": 0,
    }
    if not indexes:
        return stats

    def_owner: dict[str, str] = {}  # scip symbol -> file:<rel_path>
    all_docs: list[dict[str, Any]] = []
    for idx_path in indexes:
        docs = parse_scip_file(idx_path)
        all_docs.extend(docs)

    stats["documents"] = len(all_docs)

    # Pass 1: register definitions & symbol nodes
    for doc in all_docs:
        rel = doc["relative_path"].replace("\\", "/")
        file_id = f"file:{rel}"
        if not graph.has_node(file_id):
            graph.add_node(file_id, node_type="File", label=rel, language=doc.get("language", ""), source="scip")
        for sym_info in doc.get("symbols") or []:
            sym = sym_info.get("symbol", "")
            if not sym:
                continue
            sym_id = f"scip:{sym}"
            doc_txt = " ".join(sym_info.get("documentation") or [])[:240]
            if not graph.has_node(sym_id):
                graph.add_node(sym_id, node_type="SemanticSymbol", label=sym.split("/")[-1][:80], symbol=sym, docstring=doc_txt, source="scip")
            def_owner[sym] = file_id
            graph.add_edge(file_id, sym_id, edge_type="SCIP_DEFINES", resolved=True, source="scip")
            stats["definitions"] += 1

        # SCIP Occurrence bit 0 (0x1) marks a Definition
        for occ in doc.get("occurrences") or []:
            sym = occ.get("symbol", "")
            roles = int(occ.get("symbol_roles", 0))
            if sym and (roles & 1):
                sym_id = f"scip:{sym}"
                if not graph.has_node(sym_id):
                    graph.add_node(sym_id, node_type="SemanticSymbol", label=sym.split("/")[-1][:80], symbol=sym, source="scip")
                def_owner.setdefault(sym, file_id)
                graph.add_edge(file_id, sym_id, edge_type="SCIP_DEFINES", resolved=True, source="scip")
                stats["definitions"] += 1

    # Pass 2: link exact references & implementation/inheritance relationships
    for doc in all_docs:
        rel = doc["relative_path"].replace("\\", "/")
        file_id = f"file:{rel}"
        for sym_info in doc.get("symbols") or []:
            src_sym = sym_info.get("symbol", "")
            if not src_sym:
                continue
            src_id = f"scip:{src_sym}"
            for rel_info in sym_info.get("relationships") or []:
                tgt_sym = rel_info.get("symbol", "")
                if not tgt_sym:
                    continue
                tgt_id = f"scip:{tgt_sym}"
                if not graph.has_node(tgt_id):
                    graph.add_node(tgt_id, node_type="SemanticSymbol", label=tgt_sym.split("/")[-1][:80], symbol=tgt_sym, source="scip")
                if rel_info.get("is_implementation") or rel_info.get("is_type_definition"):
                    graph.add_edge(src_id, tgt_id, edge_type="INHERITS_FROM", resolved=True, source="scip")
                else:
                    graph.add_edge(src_id, tgt_id, edge_type="SCIP_REFERENCES", resolved=True, source="scip")
                stats["relationships"] += 1

        for occ in doc.get("occurrences") or []:
            sym = occ.get("symbol", "")
            roles = int(occ.get("symbol_roles", 0))
            if not sym or (roles & 1):
                continue
            sym_id = f"scip:{sym}"
            if not graph.has_node(sym_id):
                graph.add_node(sym_id, node_type="SemanticSymbol", label=sym.split("/")[-1][:80], symbol=sym, source="scip")
            graph.add_edge(file_id, sym_id, edge_type="SCIP_REFERENCES", resolved=True, source="scip")
            stats["references"] += 1
            owner_file = def_owner.get(sym)
            if owner_file and owner_file != file_id:
                graph.add_edge(file_id, owner_file, edge_type="IMPORTS", resolved=True, source="scip")
                stats["cross_file_edges"] += 1

    return stats
