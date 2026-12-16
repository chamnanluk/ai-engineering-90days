# Week 3: Hugging Face Workflows

Time budget: approximately 10 hours. Status: **not started** until completion evidence is reviewed.

## Learning objectives

- Use tokenizers, models, datasets, and pipelines with controlled experiments.
- Explain the important concepts in your own words before relying on abstractions.
- Produce reproducible evidence and diagnose at least one failure mode.

## Prerequisites

Weeks 1–2.

## Core concepts

Auto classes, tokenizer, model outputs, batching, padding, truncation, datasets, Accelerate.

## Recommended resources

Hugging Face course and official Transformers, Datasets, and Accelerate docs. Confirm current APIs in official documentation before implementation.

## Daily learning schedule

| Day | Focus | Evidence | Hours |
|---:|---|---|---:|
| 1 | Load a small tokenizer | Minimal experiment plus notes | 1.5 |
| 2 | Inspect token IDs | Minimal experiment plus notes | 1.5 |
| 3 | Batch and pad inputs | Minimal experiment plus notes | 1.5 |
| 4 | Run CPU inference | Minimal experiment plus notes | 1.5 |
| 5 | Interpret model outputs | Minimal experiment plus notes | 1.5 |
| 6 | Build a tiny dataset transform | Minimal experiment plus notes | 1.5 |
| 7 | Document resource usage | Minimal experiment plus notes | 1.0 |

## Practical exercises

1. **Load a small tokenizer:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
2. **Inspect token IDs:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
3. **Batch and pad inputs:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
4. **Run CPU inference:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
5. **Interpret model outputs:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
6. **Build a tiny dataset transform:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
7. **Document resource usage:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.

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
