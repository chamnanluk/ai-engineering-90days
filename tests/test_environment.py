"""CPU-safe tests for device and reproducibility utilities."""

import torch

from ai_engineering.config import ExperimentConfig
from ai_engineering.utils.device import get_device
from ai_engineering.utils.seed import set_seed


def test_config_defaults_are_reproducible() -> None:
    config = ExperimentConfig()
    assert config.seed == 42
    assert config.deterministic is True


def test_cpu_can_be_selected_explicitly() -> None:
    assert get_device(prefer_gpu=False).type == "cpu"


def test_torch_seed_repeats_values() -> None:
    set_seed(7)
    first = torch.rand(4)
    set_seed(7)
    second = torch.rand(4)
    assert torch.equal(first, second)
