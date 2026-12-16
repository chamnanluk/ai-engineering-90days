# Contributing

## Learning-first workflow

1. Read `docs/progress.md` and choose the first unfinished objective.
2. Create a small branch or focused working change.
3. Implement the smallest reproducible example before expanding it.
4. Keep independent exercise answers out of the exercise prompt.
5. Run `make check` and execute relevant notebook cells.
6. Record actual hours and link concrete evidence only after review.

## Code standards

- Target Python 3.12 and add type hints to reusable functions.
- Write docstrings for public functions and deterministic tests for reusable behavior.
- Use `ai_engineering.seed.set_seed` and explicit device selection in experiments.
- Keep tests CPU-safe; CUDA-specific behavior should be conditionally skipped or have a CPU fallback.
- Do not add large models, datasets, secrets, generated outputs, or vector stores to Git.

## Dependency changes

Use `uv add` or `uv add --dev` for deliberate changes. Inspect `uv sync --dry-run` before syncing because this repository may use a CUDA-specific PyTorch build not represented by a standard package index.

## Commits

Use conventional commits with one clear purpose, for example:

```text
feat: implement tensor operations
docs: record autograd experiment
test: verify deterministic seed behavior
fix: resolve tensor device mismatch
chore: configure development environment
```

Do not mark a lesson complete until the learner's implementation and evidence satisfy its completion criteria.
