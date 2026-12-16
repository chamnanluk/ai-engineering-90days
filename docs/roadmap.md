# 90-day roadmap

The plan uses twelve 7-day weeks (84 days) plus six review and portfolio days. Each week targets roughly ten hours. Future weeks are outlines so their implementation can respond to verified learning rather than assuming progress.

| Week | Focus | Outcome | Portfolio link |
|---:|---|---|---|
| 1 | PyTorch Foundations | Build tensors, gradients, neural networks, and training loops from first principles. | Local AI Assistant |
| 2 | Transformer Concepts | Explain tokenization, embeddings, attention, and the Transformer data flow. | Local AI Assistant |
| 3 | Hugging Face Workflows | Use tokenizers, models, datasets, and pipelines with controlled experiments. | Local AI Assistant |
| 4 | Local LLM Inference | Select and evaluate a small local model within memory and latency constraints. | Local AI Assistant |
| 5 | Embeddings | Represent multilingual text as vectors and measure semantic similarity. | Khmer Document RAG |
| 6 | Vector Databases | Index embeddings and reason about exact and approximate nearest-neighbor search. | Khmer Document RAG |
| 7 | RAG Pipeline | Build a traceable ingestion-to-answer pipeline with grounded citations. | Khmer Document RAG |
| 8 | RAG Evaluation | Evaluate retrieval and answer quality with explicit datasets and metrics. | Khmer Document RAG |
| 9 | Tool Calling | Design typed, constrained tools and validate model-generated arguments safely. | Khmer Data Agent |
| 10 | LangGraph | Model agent workflows as explicit state transitions with observable control flow. | Khmer Data Agent |
| 11 | FastAPI and Docker | Expose an AI workflow through a tested API and reproducible container boundary. | Khmer Data Agent |
| 12 | Capstone Integration | Integrate a safe Khmer data agent prototype plan and evaluate it end to end. | Khmer Data Agent |
| 85–90 | Review and portfolio | Re-run evidence, close documentation gaps, practice interviews, and plan the next iteration. | All projects |

## Learning gates

- **Foundations gate (Day 28):** explain tensor/Transformer data flow and measure a local inference experiment.
- **RAG gate (Day 56):** trace a cited answer from source through retrieval and report retrieval metrics.
- **Agent gate (Day 84):** demonstrate constrained tool use, explicit state, failure handling, and an evaluation set.
- **Portfolio gate (Day 90):** every claim has reproducible evidence; unfinished work is labeled honestly.

## Review policy

At each gate, review code, tests, written explanations, and actual results. Move weak objectives forward rather than marking them complete. Record changes in `docs/progress.md`.
