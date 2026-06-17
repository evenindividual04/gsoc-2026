# Submission Checklist — SYMBA Test Task
**Date:** 2026-02-22

Ref: `ref/checklist.md`

## Notebooks
- [x] Notebook 1: Data Preprocessing & Tokenization (30 cells, syntax clean)
- [x] Notebook 2: Standard Transformer Baseline (38 cells, syntax clean, outputs embedded)
- [x] Notebook 3: Titans MAL (41 cells, syntax clean, outputs embedded)

## Results
- [x] QED trained + evaluated (Transformer: 88.89%, Titans: 99.31%)
- [x] QCD trained + evaluated (Transformer: 29.17%, Titans: 94.79%)
- [x] Physics-awareness checks (NB2 complete; NB3 outputs embedded)
- [x] Error analysis (NB2 complete; NB3 outputs embedded)
- [x] Bootstrap CI (NB2 complete; NB3 outputs embedded)
- [x] Extended decode eval (NB2: max_decode_len=3000, Δ=0pp confirmed)
- [ ] SymPy algebraic equivalence (NB3 §10 — function defined, run pending)
- [x] Comparison table (NB3 §8c, filled with actual numbers)

## Code Quality
- [x] Seeds at top of every notebook (SEED=42)
- [x] All paths relative / environment-adaptive
- [x] No absolute paths (/Users/anmolsen, /content/drive in code cells)
- [x] No debug cells (removed from Colab versions)
- [ ] Kernel restart → Run All → 0 errors (not verified)
- [ ] requirements.txt

## Weights
- [x] transformer_qed.pt + transformer_qcd.pt
- [x] titans_mac_qed.pt + titans_mac_qcd.pt
- [x] transformer_results.json + titans_results.json (n values correct)
- [x] Training logs (CSV) for all 4 models
- [x] Best checkpoints (_best_ckpt.pt) for all 4 models

## Repository
- [ ] README.md (not written)
- [ ] GitHub repo initialized and pushed
- [ ] Email to ml4-sci@cern.ch

## Status: PRE-SUBMISSION (core complete, finishing touches pending)
