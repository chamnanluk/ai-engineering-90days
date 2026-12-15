import torch
import transformers


def check_environment():
    print("=" * 50)
    print("AI ENGINEERING ENVIRONMENT CHECK")
    print("=" * 50)

    print("PyTorch:", torch.__version__)
    print("Transformers:", transformers.__version__)
    print("CUDA runtime:", torch.version.cuda)
    print("CUDA available:", torch.cuda.is_available())

    if torch.cuda.is_available():
        device = torch.device("cuda")

        properties = torch.cuda.get_device_properties(0)

        print("GPU:", properties.name)
        print("VRAM:", round(properties.total_memory / 1024**3, 2), "GB")

        # Test GPU matrix multiplication
        x = torch.rand(1000, 1000, device=device)
        y = torch.rand(1000, 1000, device=device)

        result = x @ y

        torch.cuda.synchronize()

        print("Result shape:", result.shape)
        print("Tensor device:", result.device)
        print("GPU computation successful!")

    else:
        print("GPU unavailable. Check PyTorch and CUDA configuration.")


if __name__ == "__main__":
    check_environment()
