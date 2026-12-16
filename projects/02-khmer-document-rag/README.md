# Project 2: Khmer Document RAG

Status: **future learning assignment — specification only**.

## Problem statement

Design a system that retrieves evidence from Khmer and bilingual documents and produces answers with inspectable source citations.

## Business value

Grounded retrieval can make document discovery faster while preserving a path back to authoritative text; evaluation exposes gaps before deployment.

## Architecture

```mermaid
flowchart LR
    D[Public or synthetic PDFs] --> X[Extraction and OCR experiment]
    X --> C[Clean and chunk Khmer text]
    C --> B[Multilingual embeddings]
    B --> V[(ChromaDB)]
    Q[Question] --> BQ[Query embedding]
    BQ --> V
    V --> P[Grounded prompt]
    P --> L[Local LLM]
    L --> A[Answer plus citations]
    A --> E[Retrieval and faithfulness evaluation]
```

## Technology stack

Python, PDF extraction/OCR experiments, multilingual embeddings, ChromaDB, PyTorch/Transformers, pytest.

Dependencies are introduced only during the relevant learning week. Model selection must include download size, license, latency, and 8 GB VRAM feasibility.

## Implementation milestones

1. Define a public/synthetic corpus and provenance schema.
2. Compare extraction and OCR quality on Khmer samples.
3. Implement cleaning and chunking experiments.
4. Select multilingual embeddings with measured retrieval quality.
5. Build indexed semantic search with metadata.
6. Generate answers constrained to retrieved context and citations.
7. Evaluate retrieval, faithfulness, and failure cases.

## Evaluation metrics

- Extraction character/word error rate on a labeled sample.
- Recall@k, precision@k, MRR, and nDCG.
- Citation validity and answer faithfulness rate.
- Latency by extraction, embedding, retrieval, and generation stage.

## Acceptance criteria

- Only public or synthetic documents are used.
- Every indexed chunk retains source and location metadata.
- A versioned gold set contains Khmer and bilingual queries.
- Answers explicitly decline when evidence is insufficient.
- Evaluation results and known OCR/retrieval limitations are documented.

## Safety and reproducibility

Use synthetic or public data only, keep credentials in `.env`, version configuration and evaluation cases, provide CPU fallback where practical, and never claim completion without recorded results.
