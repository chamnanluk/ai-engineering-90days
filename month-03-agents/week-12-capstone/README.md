# Week 12: Capstone Integration

Time budget: approximately 10 hours. Status: **not started** until completion evidence is reviewed.

## Learning objectives

- Integrate a safe Khmer data agent prototype plan and evaluate it end to end.
- Explain the important concepts in your own words before relying on abstractions.
- Produce reproducible evidence and diagnose at least one failure mode.

## Prerequisites

Weeks 1–11.

## Core concepts

system design, read-only SQL, orchestration, evaluation, monitoring, documentation, demo.

## Recommended resources

Prior weekly references; PostgreSQL read-only security docs; system design checklists. Confirm current APIs in official documentation before implementation.

## Daily learning schedule

| Day | Focus | Evidence | Hours |
|---:|---|---|---:|
| 1 | Freeze scope | Minimal experiment plus notes | 1.5 |
| 2 | Connect components | Minimal experiment plus notes | 1.5 |
| 3 | Create synthetic questions | Minimal experiment plus notes | 1.5 |
| 4 | Test safe SQL | Minimal experiment plus notes | 1.5 |
| 5 | Evaluate agent behavior | Minimal experiment plus notes | 1.5 |
| 6 | Prepare architecture docs | Minimal experiment plus notes | 1.5 |
| 7 | Rehearse portfolio demo | Minimal experiment plus notes | 1.0 |

## Practical exercises

1. **Freeze scope:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
2. **Connect components:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
3. **Create synthetic questions:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
4. **Test safe SQL:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
5. **Evaluate agent behavior:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
6. **Prepare architecture docs:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
7. **Rehearse portfolio demo:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.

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
