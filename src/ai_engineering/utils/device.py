"""Compute-device selection helpers."""

import torch


def get_device(prefer_gpu: bool = True) -> torch.device:
    """Return a CUDA device when requested and available, otherwise return CPU."""
    if prefer_gpu and torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("cpu")
