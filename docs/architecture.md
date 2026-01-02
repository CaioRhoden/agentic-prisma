# LangGraph DAG overview

This project organizes the PRISMA-inspired pipeline as a LangGraph DAG with one functional layer per stage:

1. paper_retriever – find candidate papers for the query.
2. deduplication – drop near-duplicates.
3. abstract_review – triage papers with abstract-level judgments.
4. full_paper_review – deeper reads for selected items.
5. related_works_writing – assemble a related works section from reviews.

## Shared pipeline state

- query: user or system research question.
- candidate_papers: raw retrieval output.
- deduped_papers: de-duplicated paper list.
- abstract_reviews: short structured reviews per paper.
- full_reviews: longer reviews for the accepted subset.
- related_work_section: synthesized narrative from reviews.

## Running the graph (outline)

- Define one or more agents per layer and call them inside each `run_*` function in `src/graph/layers/*/node.py`.
- Wire external services (retrieval, storage, embeddings) through small service helpers under `src/` as you implement them.
- Build/compile the graph with `compile_graph()` from `src/graph/dag.py` and stream results through LangGraph runners.
