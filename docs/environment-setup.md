# Environment setup

## Verified baseline

Initial inspection found Python 3.12.3, uv 0.13.15, PyTorch 2.15.0+cu132, CUDA runtime 13.2, Transformers 5.27.0, Accelerate 1.16.0, Datasets 5.2.0, JupyterLab 4.7.0, NumPy 2.5.5, pandas 3.1.2, and Matplotlib 3.11.2 in the existing `.venv`.

The learner previously verified GPU computation. Restricted shells and hosted CI may not expose the NVIDIA device even when the WSL2 host does, so `torch.cuda.is_available()` must be interpreted in execution context.

## Safe setup

```bash
uv sync --dry-run
```

Inspect the proposal. The local build identifier `+cu132` is not expressed by the standard `torch==2.15.0` dependency, so a sync may propose replacing the CUDA build. Do not proceed if it changes the working GPU stack.

Run checks directly in the preserved environment:

```bash
.venv/bin/python scripts/check_environment.py
.venv/bin/python scripts/check_gpu.py
.venv/bin/pytest
```

## GPU troubleshooting

1. Run `nvidia-smi` in WSL2 and confirm the RTX 4060 appears.
2. Run the GPU script from the same `.venv` used to install PyTorch.
3. Compare `torch.__version__`, `torch.version.cuda`, and the driver-supported CUDA version.
4. If CUDA is unavailable only inside a sandbox or CI runner, use the CPU fallback; do not reinstall PyTorch.
5. If CUDA is unavailable in the normal WSL2 terminal, preserve the current package list before changing anything.

## Large models

Before downloading a model, review its parameter count, weight precision, download size, expected VRAM, license, and cache location. An 8 GB GPU generally requires a small model or quantization; measure rather than assume.
