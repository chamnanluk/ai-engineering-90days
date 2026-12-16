"""Shared experiment configuration."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ExperimentConfig:
    """Configuration shared by small, reproducible learning experiments."""

    seed: int = 42
    prefer_gpu: bool = True
    deterministic: bool = True
