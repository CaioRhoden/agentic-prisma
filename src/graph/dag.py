"""DAG assembly for the PRISMA literature review pipeline."""

from langgraph.graph import END, StateGraph

from .state import PipelineState
from .layers.abstract_review import run_abstract_review
from .layers.deduplication import run_deduplication
from .layers.full_paper_review import run_full_paper_review
from .layers.paper_retriever import run_paper_retriever
from .layers.related_works_writing import run_related_works_writing

PIPELINE_LAYERS = (
    "paper_retriever",
    "deduplication",
    "abstract_review",
    "full_paper_review",
    "related_works_writing",
)


def build_graph() -> StateGraph:
    """Create the DAG with one node per functional layer."""
    graph = StateGraph(PipelineState)
    graph.add_node("paper_retriever", run_paper_retriever)
    graph.add_node("deduplication", run_deduplication)
    graph.add_node("abstract_review", run_abstract_review)
    graph.add_node("full_paper_review", run_full_paper_review)
    graph.add_node("related_works_writing", run_related_works_writing)

    graph.add_edge("paper_retriever", "deduplication")
    graph.add_edge("deduplication", "abstract_review")
    graph.add_edge("abstract_review", "full_paper_review")
    graph.add_edge("full_paper_review", "related_works_writing")
    graph.add_edge("related_works_writing", END)

    return graph


def compile_graph():
    """Build and compile the graph for execution."""
    return build_graph().compile()
