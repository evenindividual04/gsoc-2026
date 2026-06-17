"""
Training loop for photon energy regression models.

Usage:
    python src/train.py                                      # trains MLP (default)
    python src/train.py --model linear                       # trains LinearRegression
    python src/train.py --model cnn --epochs 100
    python src/train.py --model transformer --epochs 100 --lr 5e-4 --patience 15
"""

import argparse
import json
import os
import random
import time

import numpy as np
import torch
import torch.nn as nn
from torch.optim import Adam
from torch.optim.lr_scheduler import ReduceLROnPlateau

# ── reproducibility ─────────────────────────────────────────────────────────
SEED = 42
torch.manual_seed(SEED)
np.random.seed(SEED)
random.seed(SEED)
torch.cuda.manual_seed(SEED)
torch.backends.cudnn.deterministic = True
torch.backends.cudnn.benchmark = False
# ─────────────────────────────────────────────────────────────────────────────

import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.data import load_data
from src.model import LinearRegression, MLP, CNN, CaloTransformer


def get_model(model_name: str, n_features: int) -> nn.Module:
    """Factory function — returns the correct model for the given name."""
    if model_name == "linear":
        return LinearRegression(in_features=n_features)
    elif model_name == "mlp":
        return MLP(in_features=n_features)
    elif model_name == "cnn":
        return CNN(in_features=n_features)
    elif model_name == "transformer":
        return CaloTransformer(in_features=n_features)
    else:
        raise ValueError(f"Unknown model: {model_name!r}")


def train_one_epoch(model, loader, optimizer, criterion, device):
    model.train()
    total_loss = 0.0
    for X_batch, y_batch in loader:
        X_batch, y_batch = X_batch.to(device), y_batch.to(device)
        optimizer.zero_grad()
        pred = model(X_batch)
        loss = criterion(pred, y_batch)
        loss.backward()
        optimizer.step()
        total_loss += loss.item() * len(y_batch)
    return total_loss / len(loader.dataset)


@torch.no_grad()
def evaluate(model, loader, criterion, device):
    model.eval()
    total_loss = 0.0
    for X_batch, y_batch in loader:
        X_batch, y_batch = X_batch.to(device), y_batch.to(device)
        pred = model(X_batch)
        total_loss += criterion(pred, y_batch).item() * len(y_batch)
    return total_loss / len(loader.dataset)


def train(
    model_name: str = "mlp",
    data_path: str = "task-dataset/toy_photon_dataset.npz",
    epochs: int = 100,
    batch_size: int = 256,
    lr: float = 1e-3,
    patience: int = 10,
    checkpoint_dir: str = "checkpoints",
) -> dict:
    """
    Train a model and return the history dict.

    Returns:
        history: {
            'train_loss': [...],
            'val_loss':   [...],
            'best_val_loss': float,
            'best_epoch':    int,
        }
    """
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")

    train_loader, val_loader, stats = load_data(
        data_path, batch_size=batch_size
    )
    print(
        f"Dataset: {stats['n_train']} train / {stats['n_val']} val  "
        f"| features: {stats['n_features']}"
    )

    model = get_model(model_name, stats["n_features"])
    model = model.to(device)
    print(
        f"Model: {model.__class__.__name__}  "
        f"| parameters: {model.count_parameters():,}"
    )

    criterion = nn.MSELoss()
    optimizer = Adam(model.parameters(), lr=lr)
    scheduler = ReduceLROnPlateau(
        optimizer, mode="min", factor=0.5, patience=5
    )

    os.makedirs(checkpoint_dir, exist_ok=True)
    ckpt_path = os.path.join(checkpoint_dir, f"best_{model_name}.pt")

    history = {"train_loss": [], "val_loss": [], "best_val_loss": float("inf"), "best_epoch": 0}
    no_improve = 0
    t0 = time.time()

    for epoch in range(1, epochs + 1):
        train_loss = train_one_epoch(model, train_loader, optimizer, criterion, device)
        val_loss = evaluate(model, val_loader, criterion, device)
        scheduler.step(val_loss)

        history["train_loss"].append(train_loss)
        history["val_loss"].append(val_loss)

        if val_loss < history["best_val_loss"]:
            history["best_val_loss"] = val_loss
            history["best_epoch"] = epoch
            torch.save(
                {
                    "epoch": epoch,
                    "model_state_dict": model.state_dict(),
                    "optimizer_state_dict": optimizer.state_dict(),
                    "val_loss": val_loss,
                    "model_name": model_name,
                    "n_features": stats["n_features"],
                },
                ckpt_path,
            )
            no_improve = 0
        else:
            no_improve += 1

        if epoch % 5 == 0 or epoch == 1:
            elapsed = time.time() - t0
            lr_now = optimizer.param_groups[0]["lr"]
            print(
                f"Epoch {epoch:3d}/{epochs}  "
                f"train_loss={train_loss:.4f}  val_loss={val_loss:.4f}  "
                f"lr={lr_now:.2e}  [{elapsed:.1f}s]"
            )

        if no_improve >= patience:
            print(f"Early stopping at epoch {epoch} (no improvement for {patience} epochs)")
            break

    print(
        f"\nBest val_loss={history['best_val_loss']:.4f} at epoch {history['best_epoch']}"
    )
    print(f"Checkpoint saved to: {ckpt_path}")

    # Save training history alongside the checkpoint
    history_path = os.path.join(checkpoint_dir, f"history_{model_name}.json")
    with open(history_path, "w") as f:
        json.dump(history, f)

    return history


def main():
    parser = argparse.ArgumentParser(description="Train photon energy regression model")
    parser.add_argument(
        "--model",
        choices=["linear", "mlp", "cnn", "transformer"],
        default="mlp",
    )
    parser.add_argument("--data", default="task-dataset/toy_photon_dataset.npz")
    parser.add_argument("--epochs", type=int, default=100)
    parser.add_argument("--batch-size", type=int, default=256)
    parser.add_argument("--lr", type=float, default=1e-3)
    parser.add_argument("--patience", type=int, default=10)
    parser.add_argument("--checkpoint-dir", default="checkpoints")
    args = parser.parse_args()

    train(
        model_name=args.model,
        data_path=args.data,
        epochs=args.epochs,
        batch_size=args.batch_size,
        lr=args.lr,
        patience=args.patience,
        checkpoint_dir=args.checkpoint_dir,
    )


if __name__ == "__main__":
    main()
