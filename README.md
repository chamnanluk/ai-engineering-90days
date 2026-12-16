# AI Engineering — 90 Days

A practical 90-day learning workspace for Luk Chamnan's transition from Data Engineer to Applied AI Engineer. The curriculum connects PyTorch, Transformers, retrieval-augmented generation (RAG), agents, evaluation, and deployment to production data-engineering problems.

## About the author

Luk Chamnan is a Data Engineer with a master's degree in Data Science and experience with Python, SQL, PostgreSQL, Airflow, Trino, TensorFlow, and Keras. This repository documents a hands-on path toward building reliable applied AI systems.

## Learning objectives

- Build and debug tensor, autograd, neural-network, and training-loop code in PyTorch.
- Use Hugging Face models responsibly with reproducible CPU/GPU experiments.
- Design, evaluate, and improve retrieval pipelines for multilingual documents.
- Build tool-using AI agents with safe data access and measurable behavior.
- Ship three portfolio specifications through incremental, tested milestones.

## Technology stack

Python 3.12 · uv · PyTorch · Hugging Face Transformers/Datasets/Accelerate · NumPy · pandas · Matplotlib · pytest · Ruff · JupyterLab

Later project specifications introduce ChromaDB, FastAPI, LangGraph, Docker Compose, PostgreSQL, and Streamlit only when the curriculum reaches them.

## Development environment

The initial environment is WSL2 Ubuntu on Windows 11 with an NVIDIA RTX 4060 Laptop GPU (8 GB VRAM) and 32 GB RAM. The existing CUDA-enabled `.venv` is intentionally preserved. See [environment setup](docs/environment-setup.md) for verified versions and troubleshooting.

## 90-day roadmap

| Phase | Weeks | Focus | Portfolio connection |
|---|---:|---|---|
| Foundations | 1–4 | PyTorch, Transformers, Hugging Face, local LLMs | Local AI Assistant |
| RAG | 5–8 | Embeddings, vector search, RAG pipelines, evaluation | Khmer Document RAG |
| Agents | 9–12 | Tool calling, LangGraph, APIs, containers, capstone | Khmer Data Agent |
| Review | Days 85–90 | Evaluation, documentation, interview practice, portfolio | All projects |

Full details are in [docs/roadmap.md](docs/roadmap.md).

## Weekly progress

- [ ] Week 1 — PyTorch foundations
- [ ] Week 2 — Transformer concepts
- [ ] Week 3 — Hugging Face workflows
- [ ] Week 4 — Local LLM inference
- [ ] Week 5 — Embeddings
- [ ] Week 6 — Vector databases
- [ ] Week 7 — RAG pipeline
- [ ] Week 8 — RAG evaluation
- [ ] Week 9 — Tool calling
- [ ] Week 10 — LangGraph
- [ ] Week 11 — FastAPI and Docker
- [ ] Week 12 — Capstone integration
- [ ] Days 85–90 — Review and portfolio preparation

No learning week is marked complete until its evidence and completion criteria are reviewed. Day-level evidence belongs in [docs/progress.md](docs/progress.md).

## Repository structure

```text
docs/                 Roadmap, progress, resources, glossary, setup
scripts/              Environment and GPU verification
src/ai_engineering/   Reusable configuration and utilities
tests/                Lightweight CPU-safe automated tests
month-01-foundations/ Weeks 1–4
month-02-rag/         Weeks 5–8
month-03-agents/      Weeks 9–12
projects/             Portfolio project specifications
data/                 Ignored raw/processed data; trackable samples
models/               Local model artifacts (ignored except placeholders)
outputs/              Generated experiment outputs (ignored)
```

## Installation with uv

The current CUDA environment is known to work outside restricted sessions. Do not replace it casually.

```bash
uv sync --dry-run
uv sync
```

Always inspect the dry run first. If it proposes replacing `torch==2.15.0+cu132` or CUDA 13.2 packages, stop and keep the existing `.venv`. To run tools without synchronizing:

```bash
.venv/bin/python scripts/check_environment.py
.venv/bin/pytest
.venv/bin/ruff check .
```

## GPU verification

```bash
make gpu-check
```

This reports PyTorch, CUDA runtime, device name, VRAM, and a small matrix multiplication. A CPU fallback is valid in CI, containers, and restricted execution sessions.

## Portfolio projects

1. [Local AI Assistant](projects/01-local-ai-assistant/README.md) — local inference, bilingual prompting, UI, and latency/memory measurement.
2. [Khmer Document RAG](projects/02-khmer-document-rag/README.md) — Khmer document extraction, multilingual retrieval, citations, and evaluation.
3. [Khmer Data Agent](projects/03-khmer-data-agent/README.md) — safe analytical tools, PostgreSQL, orchestration, evaluation, and deployment.

These are specifications, not completed implementations.

## Common commands

```bash
make help       # List commands
make check      # Ruff checks plus pytest
make notebook   # Start JupyterLab
make gpu-check  # Verify CPU/CUDA execution
```

## Learning resources

Start with [docs/resources.md](docs/resources.md). Prefer official documentation, small synthetic datasets, reproducible experiments, and measured conclusions over copying large examples.

## Security

Never commit credentials, private datasets, confidential documents, downloaded model weights, or vector-database contents. Copy `.env.example` to `.env` and use local placeholder replacements only.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for quality checks, lesson completion rules, and conventional commit guidance.
