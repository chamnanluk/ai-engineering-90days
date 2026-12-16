# Week 9: Tool Calling

Time budget: approximately 10 hours. Status: **not started** until completion evidence is reviewed.

## Learning objectives

- Design typed, constrained tools and validate model-generated arguments safely.
- Explain the important concepts in your own words before relying on abstractions.
- Produce reproducible evidence and diagnose at least one failure mode.

## Prerequisites

Python typing, JSON, APIs.

## Core concepts

tool schema, validation, deterministic execution, retries, permissions, prompt injection.

## Recommended resources

Structured-output/tool-calling docs; Pydantic docs; OWASP LLM guidance. Confirm current APIs in official documentation before implementation.

## Daily learning schedule

| Day | Focus | Evidence | Hours |
|---:|---|---|---:|
| 1 | Define a tool contract | Minimal experiment plus notes | 1.5 |
| 2 | Validate arguments | Minimal experiment plus notes | 1.5 |
| 3 | Mock tool selection | Minimal experiment plus notes | 1.5 |
| 4 | Handle failures | Minimal experiment plus notes | 1.5 |
| 5 | Add read-only policy | Minimal experiment plus notes | 1.5 |
| 6 | Test malicious input | Minimal experiment plus notes | 1.5 |
| 7 | Evaluate tool accuracy | Minimal experiment plus notes | 1.0 |

## Practical exercises

1. **Define a tool contract:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
2. **Validate arguments:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
3. **Mock tool selection:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
4. **Handle failures:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
5. **Add read-only policy:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
6. **Test malicious input:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
7. **Evaluate tool accuracy:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.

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
