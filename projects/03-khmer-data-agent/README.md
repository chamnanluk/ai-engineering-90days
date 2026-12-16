# Project 3: Khmer Data Agent

Status: **future learning assignment — specification only**.

## Problem statement

Design a bilingual analytical agent that answers questions over synthetic economic data through constrained, read-only PostgreSQL tools.

## Business value

A safe interface can shorten the path from a business question to a traceable analysis while retaining database permissions, query review, and evaluation controls.

## Architecture

```mermaid
flowchart LR
    U[Khmer or English question] --> API[FastAPI]
    API --> G[LangGraph state machine]
    G --> T[Validated read-only SQL tool]
    T --> DB[(PostgreSQL synthetic data)]
    DB --> G
    G --> E[Answer and trace evaluator]
    E --> API
    API --> U
    subgraph Docker Compose
      API
      G
      DB
    end
```

## Technology stack

Python, FastAPI, LangGraph, PostgreSQL, Pydantic, Docker Compose, pytest; model/tool provider selected during implementation.

Dependencies are introduced only during the relevant learning week. Model selection must include download size, license, latency, and 8 GB VRAM feasibility.

## Implementation milestones

1. Define user stories, threats, and a synthetic economic schema.
2. Load deterministic synthetic datasets.
3. Implement a parameterized read-only analytical tool.
4. Build explicit LangGraph states and bounded failure paths.
5. Expose validated FastAPI endpoints.
6. Package services with Docker Compose.
7. Evaluate tool choice, SQL safety, answer correctness, and latency.

## Evaluation metrics

- Tool-selection and argument-validity accuracy.
- SQL execution correctness against expected results.
- Unsafe/write query rejection rate (target 100%).
- End-to-end answer accuracy in English and Khmer.
- Median/p95 latency and recoverable failure rate.

## Acceptance criteria

- Database credentials have read-only permissions and are never committed.
- Only allowlisted analytical operations can execute.
- Synthetic data generation and expected answers are reproducible.
- Every response retains a trace of tool inputs, outputs, and errors without secrets.
- Dockerized tests cover success, malformed input, injection attempts, timeout, and empty results.

## Safety and reproducibility

Use synthetic or public data only, keep credentials in `.env`, version configuration and evaluation cases, provide CPU fallback where practical, and never claim completion without recorded results.
