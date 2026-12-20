"""Audience-specific Knowledge Graph projections (HLD, LLD, Traceability)."""

from doc_engine.projections.hld_view import HldProjection, build_hld_projection
from doc_engine.projections.lld_view import LldProjection, build_lld_projection

__all__ = [
    "HldProjection",
    "LldProjection",
    "build_hld_projection",
    "build_lld_projection",
]
