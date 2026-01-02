# agentic-prisma
Local pipeline to run the PRISMA literature review methodology using an agentic LangGraph DAG.

## LangGraph DAG layers
- paper_retriever: fetch candidate papers for a query.
- deduplication: drop near-duplicate items.
- abstract_review: triage papers via abstract-level judgments, indicating the ones strongly relevant and weakly relevant.
- full_paper_review: deeper reads for selected paper, indicating the ones strongly relevant and weakly relevant.
- related_works_writing: synthesize the related works section.

## Repository layout
- src/graph/dag.py — assembles the DAG and edges.
- src/graph/state.py — shared pipeline state shape.
- src/graph/layers/* — one module per functional layer (agents live here).
- docs/architecture.md — short overview of the DAG and state.
- tests/test_graph.py — smoke checks for graph construction.
- src/models/* — custom LangChain model wrappers.


