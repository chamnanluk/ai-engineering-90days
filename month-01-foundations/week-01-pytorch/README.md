# Week 1: PyTorch Foundations

Time budget: approximately 10 hours. Status: **not started** until completion evidence is reviewed.

## Learning objectives

- Build tensors, gradients, neural networks, and training loops from first principles.
- Explain the important concepts in your own words before relying on abstractions.
- Produce reproducible evidence and diagnose at least one failure mode.

## Prerequisites

Python, NumPy, vectors, matrices, derivatives.

## Core concepts

PyTorch tensor, autograd, nn.Module, optimizer, loss, device, reproducibility.

## Concept guide

A tensor is a multidimensional numerical array with a shape, data type, and device. Shape is the structural contract: many PyTorch errors are failed contracts between dimensions. Vectorized operations apply compiled kernels to whole blocks of data, much as a database engine executes a set operation more efficiently than a Python row loop.

Autograd records differentiable tensor operations as a dynamic graph. During backpropagation, the chain rule multiplies local derivatives along paths from the scalar loss to each trainable parameter. If `y = wx + b` and `L = (y - target)^2`, then `dL/dw = 2(y-target)x`. PyTorch calculates this relationship for large graphs.

An `nn.Module` groups parameters and computation. A loss function defines what "wrong" means; an optimizer uses gradients to update parameters. A correct training loop repeats: forward pass, loss, clear old gradients, backward pass, update parameters. Evaluation disables gradient tracking and parameter updates.

Device placement is explicit. Operands must share a device. CUDA work is asynchronous, so benchmarks must synchronize before stopping the timer. Reproducibility requires seeds plus recorded software, hardware, data, and configuration; a seed alone is not a guarantee across every platform.

## Data-engineering connection

Treat tensor shape/dtype/device like a data contract, the computation graph like lineage, a `DataLoader` like a batching pipeline, a checkpoint like a versioned artifact, and training metrics like monitored pipeline outputs. Silent data leakage and schema errors can invalidate an experiment just as they invalidate an analytical pipeline.

## Recommended resources

PyTorch tutorials and API docs; Dive into Deep Learning, chapters 2–5. Confirm current APIs in official documentation before implementation.

## Daily learning schedule

| Day | Focus | Evidence | Hours |
|---:|---|---|---:|
| 1 | Inspect tensor shape, dtype, and device | Minimal experiment plus notes | 1.5 |
| 2 | Implement vectorized tensor operations | Minimal experiment plus notes | 1.5 |
| 3 | Benchmark CPU and CUDA safely | Minimal experiment plus notes | 1.5 |
| 4 | Explain and use autograd | Minimal experiment plus notes | 1.5 |
| 5 | Build an nn.Module | Minimal experiment plus notes | 1.5 |
| 6 | Write a training loop | Minimal experiment plus notes | 1.5 |
| 7 | Complete a synthetic regression mini-project | Minimal experiment plus notes | 1.0 |

## Practical exercises

1. **Inspect tensor shape, dtype, and device:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
2. **Implement vectorized tensor operations:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
3. **Benchmark CPU and CUDA safely:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
4. **Explain and use autograd:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
5. **Build an nn.Module:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
6. **Write a training loop:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.
7. **Complete a synthetic regression mini-project:** implement or investigate this in a small reproducible experiment; record shape, device, result, and one observation.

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
