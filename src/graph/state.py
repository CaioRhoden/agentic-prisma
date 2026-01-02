"""Shared pipeline state shape for the LangGraph DAG."""

from typing import List, TypedDict


class PipelineState(TypedDict, total=False):
    """State shape for the PRISMA literature review pipeline."""
    research_statement: str
    query: str
    candidate_papers: List[dict]
    deduped_papers: List[dict]
    abstract_reviews: List[dict]
    full_reviews: List[dict]
    related_work_section: str
