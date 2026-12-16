"""Print a compact report for the core learning environment."""

from importlib import import_module
from importlib.metadata import PackageNotFoundError, version
from platform import platform, python_version

CORE_PACKAGES = ("torch", "transformers", "accelerate", "datasets", "numpy", "pandas", "matplotlib")


def package_version(package: str) -> str:
    """Return an installed package version or a readable missing marker."""
    try:
        return version(package)
    except PackageNotFoundError:
        return "NOT INSTALLED"


def main() -> None:
    """Print Python, platform, package, and PyTorch device information."""
    print(f"Python: {python_version()}")
    print(f"Platform: {platform()}")
    for package in CORE_PACKAGES:
        print(f"{package}: {package_version(package)}")

    torch = import_module("torch")
    print(f"CUDA runtime: {torch.version.cuda}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        properties = torch.cuda.get_device_properties(0)
        print(f"GPU: {properties.name}")
        print(f"VRAM: {properties.total_memory / 1024**3:.2f} GB")
    else:
        print("Device: CPU fallback")


if __name__ == "__main__":
    main()
