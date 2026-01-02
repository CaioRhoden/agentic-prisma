"""Assemble the related works section from prior reviews."""

from src.graph.state import PipelineState


def run_related_works_writing(state: PipelineState) -> PipelineState:
    """Draft the related works section using prior reviews."""
    return {
        "related_work_section": state.get("related_work_section", ""),
    }
