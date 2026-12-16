.PHONY: help check test lint format notebook gpu-check

PYTHON := .venv/bin/python
RUFF := .venv/bin/ruff
PYTEST := .venv/bin/pytest
JUPYTER := .venv/bin/jupyter

help:
	@echo "Available commands:"
	@echo "  make check      Run lint, format check, and tests"
	@echo "  make test       Run pytest"
	@echo "  make lint       Run Ruff linting"
	@echo "  make format     Format Python files with Ruff"
	@echo "  make notebook   Start JupyterLab"
	@echo "  make gpu-check  Check PyTorch and CUDA availability"

check: lint
	$(RUFF) format --check .
	$(PYTEST)

test:
	$(PYTEST)

lint:
	$(RUFF) check .

format:
	$(RUFF) format .

notebook:
	$(JUPYTER) lab

gpu-check:
	$(PYTHON) scripts/check_gpu.py
