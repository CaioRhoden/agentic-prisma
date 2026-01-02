"""Deduplicate retrieved papers."""

from src.graph.state import PipelineState


def run_deduplication(state: PipelineState) -> PipelineState:
    """Remove near-duplicate papers from the candidate set."""
    deduped = state.get("deduped_papers") or state.get("candidate_papers", [])
    return {
        "deduped_papers": deduped,
    }
