"""Run deeper reviews on selected papers."""

from src.graph.state import PipelineState


def run_full_paper_review(state: PipelineState) -> PipelineState:
    """Create full-paper reviews based on abstract decisions."""
    return {
        "full_reviews": state.get("full_reviews", []),
    }
