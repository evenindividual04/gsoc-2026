# ATLAS TileCal — Linear Energy Reconstruction

> CERN-HSF GSoC 2026 evaluation task: linear reconstruction methods (OLS Wiener filter, WLS, matched-filter timing) benchmarked against the classic Optimal Filter baseline for the ATLAS Tile Calorimeter at the HL-LHC.

## Problem

The ATLAS Tile Calorimeter (TileCal) must reconstruct the deposited energy from 7 digitised ADC samples per cell per bunch crossing (25 ns window, samples n−3 to n+3). At the High-Luminosity LHC (HL-LHC), unprecedented pile-up rates make this harder: multiple in-time and out-of-time interactions superimpose additional signals on the target pulse. The existing Optimal Filter (OF) baseline performs poorly in this regime. Any replacement must also satisfy strict latency constraints (sub-microsecond, trigger-compatible) and fit within FPGA resource budgets.

## Approach

The evaluation task implements and analyses three linear reconstruction methods on the provided lo-gain and hi-gain datasets (114,502 test samples each):

- **OLS Wiener filter** — ordinary least squares on 7 ADC samples; proven equivalent to the Wiener-Hopf solution (weights agree to < 10⁻¹⁰). Eight parameters total (7 weights + bias). Theoretically optimal under the homoscedastic TileCal noise model (Fullana 2005).
- **WLS (1/E²)** — weighted least squares targeting relative-error minimisation; shown empirically to collapse in the high-energy regime because near-zero events (≈94% of data) dominate, making OLS the correct choice for this noise model.
- **Timing reconstruction** — time weights derived from the pulse shape derivative following Fullana (2005); phase offset σ ≈ 3.8 ns on the test set.
- **MLP bonus** — shallow network (7→64→32→1, 2,625 parameters, hybrid L1+RMSE loss) to motivate the full GSoC deep-learning goal.

The notebook also recovers OF weights by linear regression on OF predictions (R² = 0.9998) and compares weight profiles between OLS and OF.

## Results

All numbers are from the notebook's pre-executed outputs on the held-out test set.

**Primary figure of merit: RMS relative error, lo-gain, |E| ≥ 10 ADC (N = 7,271 / 114,502)**

| Method | Mean rel. err | RMS rel. err | Abs. std (ADC) | Parameters |
|---|---|---|---|---|
| OLS Wiener (lo-gain) | −0.010 | 0.455 | 7.86 ADC | 8 |
| MLP bonus (lo-gain) | −0.069 | 0.211 | 4.07 ADC | 2,625 |
| OF baseline (lo-gain) | −1.235 | 8.961 | 117.8 ADC | N/A |

OLS Wiener achieves **+94.9% RMS improvement** over the OF baseline on the primary metric. The MLP achieves **+97.6%** over OF and **+53.6%** over OLS, at the cost of 328× more parameters.

Timing reconstruction (Fullana 2005 formalism): mean phase offset −0.044 samples, std 0.153 samples (≈ **3.8 ns** at 25 ns/sample).

These results should be interpreted carefully: the improvement over the OF baseline reflects the specific dataset and evaluation threshold, not a general claim about HL-LHC performance. The OF used here may not be the production-tuned variant.

## Contents

```
atlas_linear_reconstruction.ipynb   # Full evaluation task notebook (pre-executed)
report.pdf                          # Written report of the evaluation task
plots/
    pulse_shape.png                 # Estimated TileCal pulse shape (7 samples)
    weights_ols.png                 # OLS Wiener filter weights
    weights_ols_vs_of.png           # OLS vs recovered OF weight comparison
    weights_ols_vs_wls.png          # OLS vs WLS weight comparison
    abs_residuals.png               # Absolute residuals — OLS (all test samples)
    abs_residuals_compare.png       # Absolute residuals — OLS vs OF
    pred_vs_true.png                # Predicted vs true energy — OLS
    pred_vs_true_compare.png        # Predicted vs true energy — OLS vs OF
    rel_error_hist.png              # Relative error distribution — OLS
    rel_error_hist_compare.png      # Relative error distribution — OLS vs OF
    rel_error_hist_mlp.png          # Relative error distribution — MLP
    rel_error_2d.png                # 2-D relative error map — OLS
    rel_error_2d_compare.png        # 2-D relative error map — OLS vs OF
    energy_distribution.png         # True energy distribution (lo-gain)
    timing_of.png                   # Timing reconstruction phase distribution
    timing_proxy.png                # Timing proxy diagnostic
    mlp_training_curve.png          # MLP training / validation loss curve
    weights.png                     # Weight overview
proposal/
    TileCal_Proposal.pdf            # Full GSoC 2026 proposal (submitted)
    gsoc_atlas_proposal.tex         # LaTeX source for proposal
    proposal.tex                    # Draft LaTeX source
    figures/                        # Figures used in proposal
REFERENCES.md                       # Background papers (not included in repo)
```

## Reproduce

Requirements: Python with `numpy`, `scipy`, `torch`, `matplotlib`, `jupyter`.

```bash
pip install numpy scipy torch matplotlib jupyter
jupyter notebook atlas_linear_reconstruction.ipynb
```

The notebook loads data from `task-dataset/` relative to the notebook. The dataset was provided with the evaluation task and is not included in this repo. All cells are pre-executed — outputs, plots, and numerical results are fully visible without re-running.

The full written report is in `report.pdf`.

## Status

CERN-HSF GSoC 2026 evaluation task — completed. The evaluation submission was reviewed by mentors Luca Fiorini and Fernando Carriò (IFIC/CERN) and rated "very good." Not selected for the GSoC 2026 programme. Work is complete and fully reproducible.
