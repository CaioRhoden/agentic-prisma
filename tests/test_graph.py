import pytest

try:
    from langgraph.graph import StateGraph  # type: ignore
except ImportError:  # pragma: no cover
    pytest.skip("langgraph is not installed", allow_module_level=True)

from src.graph.dag import build_graph, compile_graph


def test_build_graph():
    graph = build_graph()
    compiled = graph.compile()
    assert compiled is not None


def test_compile_graph_helper():
    compiled = compile_graph()
    assert compiled is not None
