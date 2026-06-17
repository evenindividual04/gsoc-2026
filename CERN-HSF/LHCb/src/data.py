"""
Data loading for the toy photon calorimeter dataset.

Dataset: toy_photon_dataset.npz
  X: float32, shape (N, 225) — 15×15 calorimeter grid, flattened row-major
  y: float32, shape (N,)     — true photon energy [GeV]

Data is returned raw (no normalisation applied). Models that require
normalisation (e.g. BatchNorm in MLP/CNN, LayerNorm in Transformer) handle
it internally.
"""

import numpy as np
import torch
from torch.utils.data import Dataset, DataLoader, random_split


class PhotonDataset(Dataset):
    """PyTorch Dataset wrapping the toy photon calorimeter data."""

    def __init__(self, X: np.ndarray, y: np.ndarray):
        self.X = torch.from_numpy(X).float()
        self.y = torch.from_numpy(y).float()

    def __len__(self) -> int:
        return len(self.y)

    def __getitem__(self, idx: int):
        return self.X[idx], self.y[idx]


def load_data(
    path: str,
    val_fraction: float = 0.2,
    batch_size: int = 256,
    num_workers: int = 0,
    seed: int = 42,
) -> tuple[DataLoader, DataLoader, dict]:
    """
    Load the .npz dataset and return train/val DataLoaders plus normalization stats.

    Args:
        path:         Path to .npz file.
        val_fraction: Fraction of data for validation (default 0.2).
        batch_size:   Batch size for both loaders.
        num_workers:  DataLoader workers.
        seed:         Random seed for the split.

    Returns:
        train_loader, val_loader, stats
        stats keys: 'n_train', 'n_val', 'n_features'
    """
    data = np.load(path)
    X = data["X"]  # (N, 225)
    y = data["y"]  # (N,)

    dataset = PhotonDataset(X, y)
    n_total = len(dataset)
    n_val = int(n_total * val_fraction)
    n_train = n_total - n_val

    generator = torch.Generator().manual_seed(seed)
    train_ds, val_ds = random_split(dataset, [n_train, n_val], generator=generator)

    stats = {
        "n_train": n_train,
        "n_val": n_val,
        "n_features": X.shape[1],
    }

    train_loader = DataLoader(
        train_ds,
        batch_size=batch_size,
        shuffle=True,
        num_workers=num_workers,
        pin_memory=torch.cuda.is_available(),
    )
    val_loader = DataLoader(
        val_ds,
        batch_size=batch_size,
        shuffle=False,
        num_workers=num_workers,
        pin_memory=torch.cuda.is_available(),
    )

    return train_loader, val_loader, stats
