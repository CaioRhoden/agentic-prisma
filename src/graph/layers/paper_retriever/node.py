"""Retrieve candidate papers for the input query."""

from src.graph.state import PipelineState


def run_paper_retriever(state: PipelineState) -> PipelineState:
    """Fetch candidate papers and attach them to the state."""
    return {
        "candidate_papers": state.get("candidate_papers", []),
    }
