# LHCb Calorimeter Energy Reconstruction

> CERN-HSF GSoC 2026 evaluation task: photon energy regression on a toy LHCb calorimeter dataset using four ML architectures, from a linear baseline to a ViT-style transformer.

## Problem

Electromagnetic calorimeters measure photon energy by sampling the shower deposited across a grid of cells. The LHCb ECAL must reconstruct photon energies precisely and at high throughput (30 MHz in Run 3). This task uses a 15x15 toy calorimeter grid (225 cells) and a labelled dataset of 200k photon events to study how model architecture affects reconstruction quality and inference speed.

The dataset has ~71% sparse cells on average; showers occupy roughly 65 active cells. True photon energies range across several decades, making resolution (σ(ΔE/E)) the primary figure of merit rather than raw MSE.

## Approach

Four models are implemented and compared end-to-end:

| Model | Architecture | Params | Spatial Bias |
|---|---|---|---|
| Linear | 225 → 1 | 226 | None (calibrated sum) |
| MLP | 225 → 128 → 64 → 1 (BN, ReLU, Dropout) | 37,633 | None |
| CNN | 1×15×15 → Conv(32) → Conv(64) → AvgPool → 1 | 19,073 | Local (shared filters) |
| CaloTransformer | 225 tokens, d=64, 2 layers, 4 heads | 68,225 | Global (self-attention) |

Training uses Adam with ReduceLROnPlateau and early stopping. The dataset is split 80/20 (160k train, 40k val). CNN and Transformer were trained on a Kaggle Tesla P100.

## Results

All metrics are from a clean run with 1000-bootstrap 1σ uncertainties. Trained on 160k events, evaluated on 40k.

| Model | MSE (GeV²) | MAE (GeV) | RMSE (GeV) | Bias (%) | σ(ΔE/E) (%) | p68(\|ΔE/E\|) (%) |
|---|---|---|---|---|---|---|
| Naive sum | 59.6 | — | 7.72 | — | 8.99 | — |
| Linear | 59.34 ± 0.66 | 5.32 ± 0.03 | 7.70 ± 0.04 | 2.06 ± 0.04 | 8.85 ± 0.04 | 8.00 ± 0.04 |
| MLP | 51.01 ± 0.53 | 4.99 ± 0.03 | 7.14 ± 0.04 | −0.20 ± 0.04 | 7.68 ± 0.03 | 7.40 ± 0.04 |
| CNN | 53.28 ± 0.56 | 5.08 ± 0.03 | 7.30 ± 0.04 | 0.89 ± 0.04 | 7.76 ± 0.03 | 7.41 ± 0.04 |
| **Transformer** | **48.86 ± 0.51** | **4.87 ± 0.03** | **6.99 ± 0.04** | **0.26 ± 0.04** | **7.32 ± 0.03** | **7.10 ± 0.04** |

The linear model is experimentally equivalent to a naive calibrated sum (MSE 59.34 vs 59.6) — it learns only a single calibration constant, as expected from calorimeter physics. The MLP improves MSE by ~14% by learning nonlinear shower-shape corrections and nearly eliminates the 2% systematic bias. The CNN underperforms the MLP because translation invariance is wrong for centred showers, and its training had not fully converged at 100 epochs. The CaloTransformer achieves the best resolution (σ(ΔE/E) = 7.32%) via input-dependent global attention, though it carries ~2x the MLP's parameter count.

**Inference timing (Intel Xeon CPU + Tesla P100, PyTorch 2.9.0, batch size 256):**

| Model | CPU µs/sample | GPU µs/sample |
|---|---|---|
| Linear | 0.10 | 0.15 |
| MLP | 1.40 | 1.13 |
| CNN | 90.6 | 3.04 |
| Transformer | 1969 | 42.1 |

The Transformer's 47x GPU speedup relative to CPU is the largest of any model; the Linear and MLP models see negligible GPU benefit (transfer overhead dominates at this scale).

## Contents

```
LHCb/
├── requirements.txt
├── src/
│   ├── data.py                 # Dataset class, DataLoader, 80/20 split
│   ├── model.py                # LinearRegression, MLP, CNN, CaloTransformer
│   ├── train.py                # Training loop (Adam, ReduceLROnPlateau, early stopping)
│   ├── evaluate.py             # Metrics, plots, attention maps, model comparison
│   └── inference_benchmark.py  # CPU/GPU timing across models and batch sizes
├── notebooks/
│   └── evaluation-task.ipynb   # End-to-end notebook (all 4 parts)
├── checkpoints/
│   ├── history_linear.json
│   ├── history_mlp.json
│   ├── history_cnn.json
│   └── history_transformer.json
└── plots/
    ├── data_exploration.png
    ├── model_comparison.png
    ├── {model}_loss_curves.png
    ├── {model}_pred_vs_true.png
    ├── {model}_relative_error.png
    ├── {model}_resolution_vs_energy.png
    └── transformer_attention_maps.png
```

Trained `.pt` weight files are gitignored (they are large and fully reproducible).

## Reproduce

Requires Python 3.11+ and the toy photon dataset (`toy_photon_dataset.npz`) placed in `task-dataset/` (not included per task instructions).

```bash
pip install -r requirements.txt

# Train all models
python src/train.py --model linear --epochs 50
python src/train.py --model mlp    --epochs 100
python src/train.py --model cnn    --epochs 100
python src/train.py --model transformer --epochs 100 --lr 5e-4 --patience 15

# Evaluate and generate plots
python src/evaluate.py --model linear
python src/evaluate.py --model mlp
python src/evaluate.py --model cnn
python src/evaluate.py --model transformer

# Inference benchmark
python src/inference_benchmark.py

# Or run everything end-to-end
jupyter notebook notebooks/evaluation-task.ipynb
```

CNN and Transformer training is practical on GPU; the Linear and MLP models train quickly on CPU.

## Status

CERN-HSF GSoC 2026 evaluation task — completed. Not selected for the program. All code, training histories, and plots are committed; work is complete and reproducible.
