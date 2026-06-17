"""
Evaluation metrics and plots for photon energy regression.

Metrics computed:
  - MSE, MAE, RMSE
  - Relative energy error: ΔE/E = (E_pred - E_true) / E_true
  - Energy resolution: σ(ΔE/E), RMS(ΔE/E), p68(|ΔE/E|)  [in percent]
  - Bias: mean(ΔE/E) [in percent]

Plots generated:
  1. Predicted vs True energy scatter
  2. Histogram of ΔE/E with Gaussian fit
  3. Training & validation loss curves
  4. Energy resolution σ(ΔE/E) vs E_true (binned) with a/√E ⊕ b fit
  5. (Transformer only) Attention map visualisation
  6. Model comparison bar chart (when called with all_results dict)

Usage:
    python src/evaluate.py --model mlp
    python src/evaluate.py --model linear
    python src/evaluate.py --model cnn
    python src/evaluate.py --model transformer
"""

import argparse
import json
import os
import sys

import matplotlib.pyplot as plt
import numpy as np
import torch
from scipy.optimize import curve_fit
from scipy.stats import norm

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.data import load_data
from src.model import LinearRegression, MLP, CNN, CaloTransformer

plt.rcParams.update({
    "figure.dpi": 150,
    "axes.labelsize": 12,
    "axes.titlesize": 13,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 10,
})


# ── Model factory ─────────────────────────────────────────────────────────────

def get_model(model_name: str, n_features: int) -> torch.nn.Module:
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


# ── Metric helpers ────────────────────────────────────────────────────────────

def compute_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    """Return regression metrics. All float values."""
    residuals = y_pred - y_true
    rel_err = residuals / y_true        # ΔE/E

    mse = float(np.mean(residuals ** 2))
    mae = float(np.mean(np.abs(residuals)))
    rmse = float(np.sqrt(mse))
    bias = float(np.mean(rel_err) * 100)       # percent
    sigma = float(np.std(rel_err) * 100)        # percent
    rms = float(np.sqrt(np.mean(rel_err ** 2)) * 100)  # percent
    p68 = float(np.percentile(np.abs(rel_err), 68) * 100)  # percent

    return {
        "MSE": mse,
        "MAE": mae,
        "RMSE": rmse,
        "bias_pct": bias,
        "sigma_pct": sigma,
        "rms_pct": rms,
        "p68_pct": p68,
    }


def bootstrap_metrics(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    n_resamples: int = 1000,
    seed: int = 42,
) -> dict:
    """Return bootstrapped std-dev for each metric."""
    rng = np.random.default_rng(seed)
    n = len(y_true)
    keys = ["MSE", "MAE", "RMSE", "bias_pct", "sigma_pct", "rms_pct", "p68_pct"]
    samples = {k: [] for k in keys}
    for _ in range(n_resamples):
        idx = rng.integers(0, n, size=n)
        m = compute_metrics(y_true[idx], y_pred[idx])
        for k in keys:
            samples[k].append(m[k])
    return {f"{k}_err": float(np.std(samples[k])) for k in keys}


# ── Inference helper ──────────────────────────────────────────────────────────

@torch.no_grad()
def get_predictions(
    model: torch.nn.Module,
    loader,
    device: torch.device,
) -> tuple[np.ndarray, np.ndarray]:
    model.eval()
    y_true_list, y_pred_list = [], []
    for X_batch, y_batch in loader:
        X_batch = X_batch.to(device)
        pred = model(X_batch).cpu().numpy()
        y_pred_list.append(pred)
        y_true_list.append(y_batch.numpy())
    return np.concatenate(y_true_list), np.concatenate(y_pred_list)


# ── Plots ─────────────────────────────────────────────────────────────────────

def plot_pred_vs_true(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    model_name: str,
    save_path: str | None = None,
):
    fig, ax = plt.subplots(figsize=(6, 5))
    # Hexbin for density on 160k+ points
    hb = ax.hexbin(y_true, y_pred, gridsize=80, cmap="viridis", mincnt=1)
    fig.colorbar(hb, ax=ax, label="counts")
    lo, hi = y_true.min(), y_true.max()
    ax.plot([lo, hi], [lo, hi], "r--", lw=1.5, label="ideal (y=x)")
    ax.set_xlabel("True Energy [GeV]")
    ax.set_ylabel("Predicted Energy [GeV]")
    ax.set_title(f"{model_name}: Predicted vs True Energy")
    ax.legend()
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path)
        print(f"Saved: {save_path}")
    return fig


def plot_relative_error(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    model_name: str,
    save_path: str | None = None,
):
    rel_err = (y_pred - y_true) / y_true
    # Clip extreme outliers for display
    rel_err_clipped = np.clip(rel_err, -0.5, 0.5)

    fig, ax = plt.subplots(figsize=(7, 5))
    counts, bins, _ = ax.hist(
        rel_err_clipped, bins=100, density=True, alpha=0.7,
        color="steelblue", label="ΔE/E"
    )
    # Gaussian fit
    mu, std = norm.fit(rel_err)
    x_fit = np.linspace(-0.5, 0.5, 300)
    ax.plot(x_fit, norm.pdf(x_fit, mu, std), "r-", lw=2,
            label=f"Gaussian fit\nμ={mu*100:.2f}%, σ={std*100:.2f}%")
    ax.set_xlabel("ΔE/E = (E_pred − E_true) / E_true")
    ax.set_ylabel("Density")
    ax.set_title(f"{model_name}: Relative Energy Error")
    ax.legend()
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path)
        print(f"Saved: {save_path}")
    return fig


def plot_loss_curves(
    history: dict,
    model_name: str,
    save_path: str | None = None,
):
    fig, ax = plt.subplots(figsize=(7, 4))
    epochs = range(1, len(history["train_loss"]) + 1)
    ax.plot(epochs, history["train_loss"], label="Train loss")
    ax.plot(epochs, history["val_loss"], label="Val loss")
    best_ep = history.get("best_epoch", 0)
    if best_ep:
        ax.axvline(best_ep, color="gray", linestyle="--", lw=1,
                   label=f"Best epoch ({best_ep})")
    ax.set_xlabel("Epoch")
    ax.set_ylabel("MSE Loss")
    ax.set_title(f"{model_name}: Training Curves")
    ax.legend()
    ax.set_yscale("log")
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path)
        print(f"Saved: {save_path}")
    return fig


def _quadrature(E, a, b):
    """Resolution model: a/sqrt(E) ⊕ b  (quadrature sum)."""
    return np.sqrt((a / np.sqrt(E)) ** 2 + b ** 2)


def plot_resolution_vs_energy(
    y_true: np.ndarray,
    y_pred: np.ndarray,
    model_name: str,
    n_bins: int = 20,
    save_path: str | None = None,
):
    """
    Plot σ(ΔE/E) per energy bin and fit a/√E ⊕ b.
    The real LHCb ECAL achieves a≈9.0%, b≈0.8% (arXiv:2008.11556).
    """
    rel_err = (y_pred - y_true) / y_true

    # Quantile-based bins so each bin has equal statistics
    edges = np.percentile(y_true, np.linspace(0, 100, n_bins + 1))
    bin_centers, sigmas, sigma_errs = [], [], []

    for lo, hi in zip(edges[:-1], edges[1:]):
        mask = (y_true >= lo) & (y_true < hi)
        if mask.sum() < 10:
            continue
        vals = rel_err[mask]
        bin_centers.append(np.median(y_true[mask]))
        sigmas.append(np.std(vals) * 100)
        # Standard error of std estimate
        sigma_errs.append(np.std(vals) * 100 / np.sqrt(2 * mask.sum()))

    bin_centers = np.array(bin_centers)
    sigmas = np.array(sigmas)
    sigma_errs = np.array(sigma_errs)

    # Fit
    try:
        popt, _ = curve_fit(
            _quadrature, bin_centers, sigmas, p0=[10.0, 1.0],
            sigma=sigma_errs, absolute_sigma=True, maxfev=5000,
        )
        fit_label = f"Fit: {popt[0]:.1f}%/√E ⊕ {popt[1]:.1f}%"
    except RuntimeError:
        popt = None
        fit_label = "Fit failed"

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.errorbar(bin_centers, sigmas, yerr=sigma_errs, fmt="o",
                color="steelblue", label="σ(ΔE/E) per bin")
    if popt is not None:
        E_range = np.linspace(bin_centers.min(), bin_centers.max(), 200)
        ax.plot(E_range, _quadrature(E_range, *popt), "r-", lw=2, label=fit_label)
    # Reference: real LHCb ECAL (arXiv:2008.11556)
    E_range = np.linspace(bin_centers.min(), bin_centers.max(), 200)
    ax.plot(E_range, _quadrature(E_range, 9.0, 0.8), "k--", lw=1,
            label="LHCb ECAL: 9.0%/√E ⊕ 0.8%")
    ax.set_xlabel("True Energy [GeV]")
    ax.set_ylabel("σ(ΔE/E) [%]")
    ax.set_title(f"{model_name}: Energy Resolution vs Energy")
    ax.legend()
    ax.set_ylim(bottom=0)
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path)
        print(f"Saved: {save_path}")
    return fig


def plot_attention_maps(
    model: torch.nn.Module,
    X_val: np.ndarray,
    y_val: np.ndarray,
    grid_size: int = 15,
    save_path: str | None = None,
):
    """
    Visualise CaloTransformer attention maps for three representative events:
      low-energy, mid-energy, high-energy photons.

    For each event we show:
      - Left panel: actual 15×15 calorimeter deposit (input)
      - Right panel: attention map averaged over both Transformer blocks,
        showing how much each cell attends to every other cell on average
        (column-averaged = "which cells are most attended to overall")

    Args:
        model:     trained CaloTransformer (must support return_attention=True)
        X_val:     validation inputs, shape (N, 225), numpy float32
        y_val:     true energies, shape (N,), numpy float32
        grid_size: side length of the calorimeter grid (15)
        save_path: if provided, save figure to this path
    """
    model.eval()
    device = next(model.parameters()).device

    # Select one event each from bottom 10%, middle, top 10% by true energy
    q10 = np.percentile(y_val, 10)
    q90 = np.percentile(y_val, 90)
    q50 = np.percentile(y_val, 50)

    low_idx  = np.where(y_val <= q10)[0][0]
    mid_idx  = np.argmin(np.abs(y_val - q50))
    high_idx = np.where(y_val >= q90)[0][0]
    indices  = [low_idx, mid_idx, high_idx]
    labels   = [
        f"Low E ({y_val[low_idx]:.1f} GeV)",
        f"Mid E ({y_val[mid_idx]:.1f} GeV)",
        f"High E ({y_val[high_idx]:.1f} GeV)",
    ]

    fig, axes = plt.subplots(3, 2, figsize=(10, 12))

    with torch.no_grad():
        for row, (idx, label) in enumerate(zip(indices, labels)):
            x = torch.tensor(X_val[idx : idx + 1], dtype=torch.float32, device=device)
            _, attn_list = model(x, return_attention=True)

            # Average attention over all layers: (1, n_tokens, n_tokens) → (n_tokens, n_tokens)
            avg_attn = torch.stack(attn_list, dim=0).mean(dim=0).squeeze(0).cpu().numpy()

            # Calorimeter deposit
            deposit = X_val[idx].reshape(grid_size, grid_size)

            # Column-averaged attention: for each key token, how much attention does it receive?
            # avg over query dim → shape (n_tokens,) → reshape to (grid, grid)
            attn_received = avg_attn.mean(axis=0).reshape(grid_size, grid_size)

            # Deposit panel
            ax_dep = axes[row, 0]
            im0 = ax_dep.imshow(deposit, cmap="YlOrRd", interpolation="nearest")
            ax_dep.set_title(f"{label}\nCalorimeter Deposit")
            ax_dep.set_xlabel("Column")
            ax_dep.set_ylabel("Row")
            plt.colorbar(im0, ax=ax_dep, label="E [GeV]")

            # Attention panel
            ax_att = axes[row, 1]
            im1 = ax_att.imshow(attn_received, cmap="Blues", interpolation="nearest")
            ax_att.set_title(f"{label}\nAttention (avg over heads & layers)")
            ax_att.set_xlabel("Column")
            ax_att.set_ylabel("Row")
            plt.colorbar(im1, ax=ax_att, label="Attention weight")

    fig.suptitle("CaloTransformer: Attention Maps vs Calorimeter Deposits", fontsize=14, y=1.01)
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, bbox_inches="tight")
        print(f"Saved: {save_path}")
    return fig


def plot_model_comparison(
    all_results: dict,
    save_path: str | None = None,
):
    """
    Bar chart comparing MSE and σ(ΔE/E) across all evaluated models.

    Args:
        all_results: dict mapping model_name → metrics dict
                     (as returned by evaluate())
        save_path:   if provided, save figure to this path
    """
    model_names = list(all_results.keys())
    mse_vals    = [all_results[m]["MSE"]       for m in model_names]
    sigma_vals  = [all_results[m]["sigma_pct"] for m in model_names]
    mse_errs    = [all_results[m].get("MSE_err", 0)       for m in model_names]
    sigma_errs  = [all_results[m].get("sigma_pct_err", 0) for m in model_names]

    x = np.arange(len(model_names))
    width = 0.35

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    bars1 = ax1.bar(x, mse_vals, width, yerr=mse_errs, capsize=4,
                    color=["#4878d0", "#ee854a", "#6acc65", "#d65f5f"],
                    alpha=0.85)
    ax1.set_xlabel("Model")
    ax1.set_ylabel("MSE [GeV²]")
    ax1.set_title("MSE Comparison")
    ax1.set_xticks(x)
    ax1.set_xticklabels([m.upper() for m in model_names])
    for bar, val in zip(bars1, mse_vals):
        ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                 f"{val:.1f}", ha="center", va="bottom", fontsize=10)

    bars2 = ax2.bar(x, sigma_vals, width, yerr=sigma_errs, capsize=4,
                    color=["#4878d0", "#ee854a", "#6acc65", "#d65f5f"],
                    alpha=0.85)
    ax2.set_xlabel("Model")
    ax2.set_ylabel("σ(ΔE/E) [%]")
    ax2.set_title("Energy Resolution Comparison")
    ax2.set_xticks(x)
    ax2.set_xticklabels([m.upper() for m in model_names])
    for bar, val in zip(bars2, sigma_vals):
        ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.05,
                 f"{val:.2f}%", ha="center", va="bottom", fontsize=10)

    fig.suptitle("Model Comparison: Energy Regression Performance", fontsize=14)
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path)
        print(f"Saved: {save_path}")
    return fig


# ── Main ──────────────────────────────────────────────────────────────────────

def evaluate(
    model_name: str = "mlp",
    data_path: str = "task-dataset/toy_photon_dataset.npz",
    checkpoint_dir: str = "checkpoints",
    plots_dir: str = "plots",
    history: dict | None = None,
    batch_size: int = 512,
) -> dict:
    """
    Load best checkpoint, compute metrics, generate all plots.
    Returns metrics dict.
    """
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    _, val_loader, stats = load_data(data_path, batch_size=batch_size)

    ckpt_path = os.path.join(checkpoint_dir, f"best_{model_name}.pt")
    if not os.path.exists(ckpt_path):
        raise FileNotFoundError(f"Checkpoint not found: {ckpt_path}. Run train.py first.")

    ckpt = torch.load(ckpt_path, map_location=device)
    model = get_model(model_name, stats["n_features"])
    model.load_state_dict(ckpt["model_state_dict"])
    model = model.to(device)

    y_true, y_pred = get_predictions(model, val_loader, device)
    metrics = compute_metrics(y_true, y_pred)
    boot_errs = bootstrap_metrics(y_true, y_pred)
    metrics.update(boot_errs)

    print(f"\n── {model_name.upper()} Metrics ──────────────────────────────")
    print(f"  MSE:       {metrics['MSE']:.4f}  ± {metrics['MSE_err']:.4f}")
    print(f"  MAE:       {metrics['MAE']:.4f}  ± {metrics['MAE_err']:.4f}")
    print(f"  RMSE:      {metrics['RMSE']:.4f} ± {metrics['RMSE_err']:.4f}")
    print(f"  Bias:      {metrics['bias_pct']:.3f}% ± {metrics['bias_pct_err']:.3f}%")
    print(f"  σ(ΔE/E):   {metrics['sigma_pct']:.3f}% ± {metrics['sigma_pct_err']:.3f}%")
    print(f"  RMS(ΔE/E): {metrics['rms_pct']:.3f}% ± {metrics['rms_pct_err']:.3f}%")
    print(f"  p68(|ΔE/E|):{metrics['p68_pct']:.3f}% ± {metrics['p68_pct_err']:.3f}%")

    os.makedirs(plots_dir, exist_ok=True)
    plot_pred_vs_true(
        y_true, y_pred, model_name,
        save_path=os.path.join(plots_dir, f"{model_name}_pred_vs_true.png"),
    )
    plot_relative_error(
        y_true, y_pred, model_name,
        save_path=os.path.join(plots_dir, f"{model_name}_relative_error.png"),
    )
    plot_resolution_vs_energy(
        y_true, y_pred, model_name,
        save_path=os.path.join(plots_dir, f"{model_name}_resolution_vs_energy.png"),
    )

    # Load history from JSON if not provided directly
    if history is None:
        history_path = os.path.join(checkpoint_dir, f"history_{model_name}.json")
        if os.path.exists(history_path):
            with open(history_path) as f:
                history = json.load(f)

    if history is not None:
        plot_loss_curves(
            history, model_name,
            save_path=os.path.join(plots_dir, f"{model_name}_loss_curves.png"),
        )

    # Attention maps for Transformer
    if model_name == "transformer":
        # Collect all validation data for sample selection
        X_val_list, y_val_list = [], []
        for X_batch, y_batch in val_loader:
            X_val_list.append(X_batch.numpy())
            y_val_list.append(y_batch.numpy())
        X_val_np = np.concatenate(X_val_list)
        y_val_np = np.concatenate(y_val_list)
        plot_attention_maps(
            model, X_val_np, y_val_np,
            save_path=os.path.join(plots_dir, "transformer_attention_maps.png"),
        )

    return metrics


def main():
    parser = argparse.ArgumentParser(description="Evaluate photon energy regression model")
    parser.add_argument(
        "--model",
        choices=["linear", "mlp", "cnn", "transformer"],
        default="mlp",
    )
    parser.add_argument("--data", default="task-dataset/toy_photon_dataset.npz")
    parser.add_argument("--checkpoint-dir", default="checkpoints")
    parser.add_argument("--plots-dir", default="plots")
    args = parser.parse_args()
    evaluate(
        model_name=args.model,
        data_path=args.data,
        checkpoint_dir=args.checkpoint_dir,
        plots_dir=args.plots_dir,
    )


if __name__ == "__main__":
    main()
