# Evaluation Summary — SYMBA Test Task
**Date:** 2026-02-22
**Project:** 3.4 — Titans for Squared Amplitude Calculation

---

## Final Results

### Transformer Baseline (Notebook 2)
| Split | QED Exact | QED Tok Acc | QCD Exact | QCD Tok Acc | N |
|---|---|---|---|---|---|
| Val | 91.67% | 99.90% | 56.52% | 30.83% | 36/23 |
| Test | **88.89%** | 97.54% | **29.17%** | 43.84% | 36/24 |

**Bootstrap CI (test):** QED 77.8–97.2% · QCD 12.5–50.0%

### Titans MAL (Notebook 3)
| Split | QED Exact | QED Tok Acc | QCD Exact | QCD Tok Acc | N |
|---|---|---|---|---|---|
| Val | 99.31% | 99.99% | 94.79% | 96.79% | 36/24 |
| Test | **99.31%** | 99.99% | **94.79%** | 96.79% | 36/24 |

### Delta (Titans vs Transformer)
| Metric | QED | QCD |
|---|---|---|
| Exact match gain | **+10.42pp** | **+65.62pp** |
| Token acc gain | +0.09pp | +52.95pp |

---

## Key Findings

### Physics-Awareness (Transformer baseline)
- QED: 100% valid across all checks (Mandelstam, coupling, balanced parens)
- QCD: Mandelstam/coupling 100%, balanced parens 41.7%

### Error Analysis (Transformer QCD)
- 62.5% length mis-generation errors (NOT decode truncation — confirmed by extended eval)
- Extended eval (max_decode_len=3000): QCD accuracy unchanged at 29.17% (Δ=0pp)
- The Transformer genuinely cannot learn QCD amplitude structure with ~187 training samples

### Model Architecture
- Transformer: d_model=128, 3L/4H, ~2.1M params, PE max_len=2200
- Titans MAL: d_model=128, 3L/4H, mem_dim=64, mem_lr=0.01, mom=0.9, ~2.7M params

### Training
- QED: 2.3 min (T4), 150 epochs | QCD: 7.5 min (T4), 150 epochs (still improving at end)
- QED Transformer: early stop epoch 148 | QCD Transformer: full 150 epochs

---

## Pending

- [ ] SymPy algebraic equivalence (NB3 §10) — function defined, not yet executed
- [ ] Train-val gap plot + scatter (NB2 §2d)
- [ ] Multi-seed evaluation (3 seeds)
- [ ] requirements.txt
- [ ] README.md
