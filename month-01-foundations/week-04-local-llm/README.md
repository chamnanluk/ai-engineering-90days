# Week 4: Local LLM Inference

Time budget: approximately 10 hours. Status: **not started** until completion evidence is reviewed.

## Learning objectives

- Select and evaluate a small local model within memory and latency constraints.
- Explain the important concepts in your own words before relying on abstractions.
- Produce reproducible evidence and diagnose at least one failure mode.

## Prerequisites

Weeks 1–3.

## Core concepts

model cards, precision, quantization, generation controls, prompt design, latency, VRAM.

## Recommended resources

Hugging Face model cards and generation docs; vendor GPU memory guides. Confirm current APIs in official documentation before implementation.

## Daily learning schedule

| Day | Focus | Evidence | Hours |
|---:|---|---|---:|
| 1 | Compare candidate model cards | Minimal experiment plus notes | 1.5 |
| 2 | Estimate memory | Minimal experiment plus notes | 1.5 |
| 3 | Design prompt variants | Minimal experiment plus notes | 1.5 |
| 4 | Run a small generation | Minimal experiment plus notes | 1.5 |
| 5 | Measure latency | Minimal experiment plus notes | 1.5 |
| 6 | Test English and Khmer | Minimal experiment plus notes | 1.5 |
| 7 | Write a model-selection memo | Minimal experiment plus notes | 1.0 |

## Practical exercises

1. **Compare candidate model cards:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
2. **Estimate memory:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
3. **Design prompt variants:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
4. **Run a small generation:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
5. **Measure latency:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
6. **Test English and Khmer:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
7. **Write a model-selection memo:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.

Independent exercises intentionally omit complete solutions. Ask for hints after documenting what you tried and the exact error or unexpected result.

## Expected deliverables

- Executed minimal examples or tests with deterministic inputs.
- Notes explaining the main idea, mathematical intuition, and a data-engineering analogy.
- One independent implementation and one short error analysis.
- Answers to the review questions in the learner's own words.

## Technical interview questions

1. What contract does each input and output have, and how would you validate it?
2. What is the main time or memory bottleneck, and how would you measure it?
3. Which behavior is deterministic, and what information is required to reproduce it?
4. What failure could produce a plausible but incorrect result?
5. How would you test this component without a GPU or external service?

## Self-assessment checklist

- [ ] I can explain the concepts without reading the example.
- [ ] I ran the minimal example and predicted its output first.
- [ ] I completed an independent exercise without copying a solution.
- [ ] I can explain one error's root cause and fix.
- [ ] I recorded actual hours and linked concrete evidence in `docs/progress.md`.

## Completion criteria

The week is complete only after all expected deliverables run successfully, the independent work is reviewed, interview answers show understanding, quality checks pass where applicable, and verified evidence is recorded. Merely reading or executing provided code is not completion.
