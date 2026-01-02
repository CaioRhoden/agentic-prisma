"""Produce abstract-level reviews for each deduplicated paper."""

from src.graph.state import PipelineState


def run_abstract_review(state: PipelineState) -> PipelineState:
    """Generate short abstract reviews to filter papers."""
    return {
        "abstract_reviews": state.get("abstract_reviews", []),
    }
