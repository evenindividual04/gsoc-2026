"""
Model definitions for calorimeter photon energy regression.

Four models are provided for comparison:
  - LinearRegression:  single linear layer (true baseline, ~glorified energy sum)
  - MLP:               3-layer fully-connected network
  - CNN:               2-layer convolutional network treating input as 15×15 image
  - CaloTransformer:   ViT-style Transformer with 2D positional embeddings
                       and extractable attention weights
"""

import torch
import torch.nn as nn


def count_parameters(model: nn.Module) -> int:
    return sum(p.numel() for p in model.parameters() if p.requires_grad)


class LinearRegression(nn.Module):
    """
    Single linear layer: 225 → 1.
    Serves as the simplest possible baseline.
    """

    def __init__(self, in_features: int = 225):
        super().__init__()
        self.linear = nn.Linear(in_features, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.linear(x).squeeze(-1)

    def count_parameters(self) -> int:
        return count_parameters(self)


class MLP(nn.Module):
    """
    3-layer fully-connected network: 225 → 128 → 64 → 1.

    Architecture choices:
      - BatchNorm1d: stabilizes training, reduces sensitivity to lr
      - ReLU: simple, well-understood activation for regression
      - Dropout(0.1): light regularisation to prevent overfitting
    """

    def __init__(self, in_features: int = 225, dropout: float = 0.1):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(in_features, 128),
            nn.BatchNorm1d(128),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(128, 64),
            nn.BatchNorm1d(64),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(64, 1),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x).squeeze(-1)

    def count_parameters(self) -> int:
        return count_parameters(self)


class CNN(nn.Module):
    """
    2-layer convolutional network treating the 225-cell input as a 15×15 image.

    Spatial weight-sharing makes sense for calorimeter data: shower shapes are
    approximately translation-invariant (a photon hitting cell (i,j) produces
    the same local pattern regardless of where in the grid it hits).

    Architecture: 1×15×15 → Conv(32,3) → BN → ReLU
                           → Conv(64,3) → BN → ReLU
                           → AdaptiveAvgPool → Linear(64, 1)

    Note: translation invariance is physically motivated in general (a shower
    looks similar locally wherever it lands in the ECAL), but on this toy
    dataset — where showers are always centred in the 15×15 grid — the MLP's
    position-specific weights can be equally or more effective than shared
    convolutional filters. Results should be interpreted accordingly.
    """

    def __init__(self, in_features: int = 225):
        super().__init__()
        grid = int(in_features ** 0.5)   # 15
        self.grid = grid
        self.features = nn.Sequential(
            nn.Conv2d(1, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d(1),   # → (batch, 64, 1, 1)
        )
        self.head = nn.Linear(64, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x: (batch, 225)
        x = x.view(x.size(0), 1, self.grid, self.grid)
        x = self.features(x)
        x = x.view(x.size(0), -1)   # flatten (batch, 64)
        return self.head(x).squeeze(-1)

    def count_parameters(self) -> int:
        return count_parameters(self)


class TransformerBlock(nn.Module):
    """
    Pre-LayerNorm Transformer block with optional attention weight extraction.

    Using pre-norm (norm before attention) instead of post-norm because it
    trains more stably without a warm-up schedule for small datasets.

    The custom implementation (rather than nn.TransformerEncoderLayer) lets us
    capture the attention weight matrix for visualization.
    """

    def __init__(
        self,
        d_model: int,
        nhead: int,
        dim_ffn: int,
        dropout: float = 0.1,
    ):
        super().__init__()
        self.norm1 = nn.LayerNorm(d_model)
        self.norm2 = nn.LayerNorm(d_model)
        self.attn = nn.MultiheadAttention(
            d_model, nhead, dropout=dropout, batch_first=True
        )
        self.ffn = nn.Sequential(
            nn.Linear(d_model, dim_ffn),
            nn.GELU(),
            nn.Dropout(dropout),
            nn.Linear(dim_ffn, d_model),
            nn.Dropout(dropout),
        )

    def forward(
        self, x: torch.Tensor, return_attention: bool = False
    ) -> torch.Tensor | tuple[torch.Tensor, torch.Tensor]:
        # Pre-norm residual attention
        normed = self.norm1(x)
        attn_out, attn_weights = self.attn(
            normed, normed, normed, need_weights=return_attention, average_attn_weights=True
        )
        x = x + attn_out
        x = x + self.ffn(self.norm2(x))
        if return_attention:
            return x, attn_weights
        return x


class CaloTransformer(nn.Module):
    """
    ViT-style Transformer for calorimeter photon energy regression.

    Each of the 225 calorimeter cells is treated as one token. The scalar
    energy deposit is projected to d_model dimensions, then enriched with
    2D learned positional embeddings (separate row + column embeddings,
    concatenated) so the model knows *where* each cell is in the 15×15 grid.

    Architecture:
        input_proj  : Linear(1, d_model=64)
        pos_embed   : Embedding(15, 32) × 2  [row + col, concat → 64]
        blocks      : 2 × TransformerBlock(64, nhead=4, ffn=128)
        norm + pool : LayerNorm → mean over tokens → Linear(64, 1)

    The dual forward mode (return_attention=False/True) enables normal
    inference and attention map extraction for visualization.

    ~68k parameters.
    """

    def __init__(
        self,
        in_features: int = 225,
        d_model: int = 64,
        nhead: int = 4,
        dim_ffn: int = 128,
        n_layers: int = 2,
        dropout: float = 0.1,
    ):
        super().__init__()
        self.n_tokens = in_features          # 225
        self.grid = int(in_features ** 0.5)  # 15
        self.d_model = d_model

        # Project scalar cell energy to d_model
        self.input_proj = nn.Linear(1, d_model)

        # 2D positional embeddings: row and column each contribute d_model//2
        half = d_model // 2
        self.row_embed = nn.Embedding(self.grid, half)
        self.col_embed = nn.Embedding(self.grid, half)

        # Transformer layers
        self.blocks = nn.ModuleList([
            TransformerBlock(d_model, nhead, dim_ffn, dropout)
            for _ in range(n_layers)
        ])
        self.norm = nn.LayerNorm(d_model)
        self.head = nn.Linear(d_model, 1)

        # Pre-compute row/col indices for all 225 tokens
        rows = torch.arange(self.grid).repeat_interleave(self.grid)  # (225,)
        cols = torch.arange(self.grid).repeat(self.grid)             # (225,)
        self.register_buffer("rows", rows)
        self.register_buffer("cols", cols)

    def _pos_embed(self) -> torch.Tensor:
        """Return (n_tokens, d_model) positional embedding tensor."""
        return torch.cat([
            self.row_embed(self.rows),
            self.col_embed(self.cols),
        ], dim=-1)

    def forward(
        self,
        x: torch.Tensor,
        return_attention: bool = False,
    ) -> torch.Tensor | tuple[torch.Tensor, list[torch.Tensor]]:
        """
        Args:
            x: (batch, 225) flattened calorimeter grid
            return_attention: if True, also return list of attention matrices
                              one per TransformerBlock

        Returns:
            pred: (batch,) predicted energies
            attn_list (optional): list of (batch, n_tokens, n_tokens) tensors
        """
        # (batch, 225) → (batch, 225, 1) → project → (batch, 225, d_model)
        tokens = self.input_proj(x.unsqueeze(-1))
        tokens = tokens + self._pos_embed().unsqueeze(0)  # broadcast over batch

        attn_list = []
        for block in self.blocks:
            if return_attention:
                tokens, attn_w = block(tokens, return_attention=True)
                attn_list.append(attn_w)
            else:
                tokens = block(tokens, return_attention=False)

        tokens = self.norm(tokens)
        pooled = tokens.mean(dim=1)   # global average over tokens
        pred = self.head(pooled).squeeze(-1)

        if return_attention:
            return pred, attn_list
        return pred

    def count_parameters(self) -> int:
        return count_parameters(self)
