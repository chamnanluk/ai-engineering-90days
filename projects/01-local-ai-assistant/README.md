# Project 1: Local AI Assistant

Status: **future learning assignment — specification only**.

## Problem statement

Design a private local assistant that compares English and Khmer prompt behavior without sending text to a remote inference API.

## Business value

A local assistant supports privacy-sensitive experimentation, predictable marginal cost, and measurable performance on available hardware.

## Architecture

```mermaid
flowchart LR
    U[User] --> UI[Streamlit UI]
    UI --> P[Prompt builder]
    P --> M[Local Hugging Face model]
    M --> R[Response]
    M --> O[Latency and VRAM metrics]
    R --> UI
    O --> E[Experiment report]
```

## Technology stack

Python, PyTorch, Hugging Face Transformers, a deliberately selected local model, Streamlit, pytest.

Dependencies are introduced only during the relevant learning week. Model selection must include download size, license, latency, and 8 GB VRAM feasibility.

## Implementation milestones

1. Define bilingual use cases and safety boundaries.
2. Compare model cards and estimate storage/VRAM before download.
3. Build a minimal generation pipeline with CPU fallback.
4. Design English/Khmer prompt experiments.
5. Add the Streamlit interface.
6. Measure latency and peak GPU memory.
7. Publish a reproducible evaluation report.

## Evaluation metrics

- English and Khmer task-success rate on a fixed prompt set.
- Median and p95 time-to-first/complete response.
- Peak allocated VRAM and model load time.
- Failure rate and qualitative error categories.

## Acceptance criteria

- Runs locally with documented setup and CPU fallback.
- No large model is downloaded without a resource note.
- At least 20 fixed bilingual evaluation prompts are versioned.
- Latency and memory measurements include hardware and generation settings.
- Limitations and unsafe uses are explicit.

## Safety and reproducibility

Use synthetic or public data only, keep credentials in `.env`, version configuration and evaluation cases, provide CPU fallback where practical, and never claim completion without recorded results.
