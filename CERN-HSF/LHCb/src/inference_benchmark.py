"""
Inference performance benchmark for photon energy regression models.

Measures:
  - Average time per batch and per sample
  - On CPU (always) and CUDA GPU (if available)
  - For all four models: Linear, MLP, CNN, CaloTransformer

Protocol:
  - Warm-up: 10 batches (not measured)
  - Timed:  100 batches

Key insight: for tiny models like these, CPU may be faster than GPU due to
data-transfer overhead from host→device memory. This becomes relevant when
deciding whether to use GPU acceleration for calorimeter reconstruction at LHCb.

Usage:
    python src/inference_benchmark.py
    python src/inference_benchmark.py --batch-sizes 64 256 1024
"""

import argparse
import os
import sys
import time

import numpy as np
import torch

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.model import LinearRegression, MLP, CNN, CaloTransformer


def load_model(model_name: str, checkpoint_dir: str, device: torch.device):
    ckpt_path = os.path.join(checkpoint_dir, f"best_{model_name}.pt")
    n_features = 225

    if not os.path.exists(ckpt_path):
        print(f"  [WARNING] Checkpoint not found: {ckpt_path}. Using randomly initialised weights.")
        model = _make_model(model_name, n_features)
    else:
        ckpt = torch.load(ckpt_path, map_location=device)
        n_features = ckpt.get("n_features", 225)
        model = _make_model(model_name, n_features)
        model.load_state_dict(ckpt["model_state_dict"])
    return model.to(device).eval()


def _make_model(model_name: str, n_features: int) -> torch.nn.Module:
    if model_name == "linear":
        return LinearRegression(n_features)
    elif model_name == "mlp":
        return MLP(n_features)
    elif model_name == "cnn":
        return CNN(n_features)
    elif model_name == "transformer":
        return CaloTransformer(n_features)
    else:
        raise ValueError(f"Unknown model: {model_name!r}")


def benchmark_device(
    model: torch.nn.Module,
    device: torch.device,
    batch_size: int,
    n_features: int = 225,
    n_warmup: int = 10,
    n_timed: int = 100,
) -> dict:
    """Run inference benchmark and return timing stats."""
    dummy = torch.randn(batch_size, n_features, device=device)

    # Warm-up
    with torch.no_grad():
        for _ in range(n_warmup):
            _ = model(dummy)
        if device.type == "cuda":
            torch.cuda.synchronize()

    # Timed runs
    if device.type == "cuda":
        torch.cuda.synchronize()
    t_start = time.perf_counter()
    with torch.no_grad():
        for _ in range(n_timed):
            _ = model(dummy)
    if device.type == "cuda":
        torch.cuda.synchronize()
    t_end = time.perf_counter()

    total_s = t_end - t_start
    avg_batch_ms = total_s / n_timed * 1000
    avg_sample_us = total_s / (n_timed * batch_size) * 1e6

    return {
        "device": str(device),
        "batch_size": batch_size,
        "n_params": sum(p.numel() for p in model.parameters()),
        "avg_batch_ms": avg_batch_ms,
        "avg_sample_us": avg_sample_us,
        "total_batches": n_timed,
    }


def print_table(results: list[dict]):
    header = f"{'Model':<14} {'Device':<8} {'Batch':<8} {'Params':>10}  {'ms/batch':>10}  {'µs/sample':>10}"
    print("\n" + "=" * len(header))
    print(header)
    print("-" * len(header))
    for r in results:
        print(
            f"{r['model']:<14} {r['device']:<8} {r['batch_size']:<8} "
            f"{r['n_params']:>10,}  {r['avg_batch_ms']:>10.3f}  {r['avg_sample_us']:>10.3f}"
        )
    print("=" * len(header))


def run_benchmark(
    checkpoint_dir: str = "checkpoints",
    batch_sizes: list[int] | None = None,
):
    if batch_sizes is None:
        batch_sizes = [64, 256, 1024]

    devices = [torch.device("cpu")]
    if torch.cuda.is_available():
        devices.append(torch.device("cuda"))
        gpu_name = torch.cuda.get_device_name(0)
    else:
        gpu_name = "N/A"

    print(f"\nHardware info:")
    cpu_cmd = 'sysctl -n machdep.cpu.brand_string 2>/dev/null || cat /proc/cpuinfo | grep "model name" | head -1'
    cpu_info = os.popen(cpu_cmd).read().strip()
    print(f"  CPU: {cpu_info}")
    print(f"  GPU: {gpu_name}")
    print(f"  PyTorch: {torch.__version__}")

    model_names = ["linear", "mlp", "cnn", "transformer"]
    results = []

    for device in devices:
        for model_name in model_names:
            model = load_model(model_name, checkpoint_dir, device)
            for bs in batch_sizes:
                stats = benchmark_device(model, device, batch_size=bs)
                stats["model"] = model_name
                results.append(stats)
                print(
                    f"  {model_name:12s} | {str(device):<6} | bs={bs:<5} | "
                    f"{stats['avg_batch_ms']:.3f} ms/batch | "
                    f"{stats['avg_sample_us']:.3f} µs/sample"
                )

    print_table(results)

    if len(devices) > 1:
        print("\nInsight: For small models on tiny inputs, CPU inference can be")
        print("faster than GPU due to host→device data-transfer overhead.")
        print("GPU advantage emerges at larger batch sizes or with larger models.")

    return results


def main():
    parser = argparse.ArgumentParser(description="Inference benchmark")
    parser.add_argument("--checkpoint-dir", default="checkpoints")
    parser.add_argument(
        "--batch-sizes", nargs="+", type=int, default=[64, 256, 1024]
    )
    args = parser.parse_args()
    run_benchmark(
        checkpoint_dir=args.checkpoint_dir,
        batch_sizes=args.batch_sizes,
    )


if __name__ == "__main__":
    main()
