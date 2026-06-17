# Task Analysis — SYMBA Test Task
**Date:** 2026-02-20
**Project:** 3.4 — Titans for Squared Amplitude Calculation

---

## Task Requirements

### Common Task 1.2 — Data Preprocessing
- Dataset: 17 files (10 QED + 7 QCD), 4-field rows delimited by ` : `
  - Fields: event type | Feynman diagram | amplitude | squared amplitude
- Amplitudes = inputs, squared amplitudes = targets
- Indices like `_123456` grow across dataset → must be normalized per amplitude
- 80-10-10 train-val-test split across all files
- Document tokenization rationale

### Common Task 2 — Transformer Baseline
- Train separately for QED 2-to-2 and QCD 2-to-2
- Generic next-token-prediction Transformer
- Evaluate: sequence accuracy on test set

### Specific Task 3.4 — Titans
- "One of the core architectures from Google's paper introducing Titans concept"
- Train separately for QED and QCD
- Evaluate: sequence accuracy (+ deeper analysis as differentiator)

---

## Dataset Profile
| | QED | QCD |
|---|---|---|
| Files | 10 | 7 |
| Total samples | 360 | 234 |
| Train (80%) | ~288 | ~187 |
| Val (10%) | ~36 | ~23 |
| Test (10%) | ~36 | ~24 |

File counts per TreeLevel: QED 54→18 (decreasing), QCD 46→18 (decreasing).

---

## Key Design Decisions

### Index Normalization
- **Amplitude inputs only** — squared amplitudes contain ONLY Mandelstam indices (s_12–s_34), no arbitrary indices
- Physics-fixed (never normalize): `p_1`–`p_4`, `s_12`–`s_34`, `m_e`, `m_mu`, etc.
- Arbitrary (must normalize): particle labels (`k_43`, `l_43`, `i_45`, `j_45`) and spinor/Lorentz indices (`%gam_165`, `%del_166`, `%sigma_249`, `%tau_428`, `%eps_110`, `%eta_331`, `%beta_159`, `%rho_*`)
- Algorithm: scan left-to-right, assign first unique arbitrary index → `IDX_0`, second → `IDX_1`, etc.
- Verification: assert 0% of squared amplitudes contain arbitrary indices (programmatic check)

### Tokenization
- Custom physics-aware tokenizer (not BPE) — vocabulary is finite and semantically meaningful
- Each physics quantity = one token

### Architecture
- Encoder-decoder (validated by Prasanth 2025: hybrid outperforms pure SSM/memory)
- Encoder: standard Transformer
- Decoder: self-attention + MAC neural memory + cross-attention + FFN + memory write
- Surprise-based memory update (core Titans concept), fixed momentum to limit params
- Right-sized for small dataset: same config as best baseline from Task 2

### Null Result Strategy
- With ~187 QCD training samples, memory module may not converge
- Frame honestly: analyze WHY if Titans ≈ Transformer + noise (short sequences, structured outputs, insufficient data)

---

## Evaluation Plan
- Sequence accuracy (exact match %)
- Token accuracy (% correct tokens)
- Algebraic equivalence via SymPy (best-effort)
- Physics-awareness checks (valid Mandelstam vars, coupling constant powers, mass terms)
- Failure mode analysis
- Comparison table: Transformer vs Titans MAC (QED + QCD)

---

## Submission Requirements
- Jupyter notebooks (3)
- Trained model weights
- GitHub repository
- Email to ml4-sci@cern.ch with subject "Evaluation Test: SYMBA"

---

## Edge Cases & Risks
- Small dataset → overfitting risk → dropout + label smoothing + weight decay + early stopping
- QCD amplitudes are longer/more complex than QED → may need separate hyperparameter tuning
- SymPy parsing may fail for physics-specific notation → document failures honestly
- Memory module inference: must use model's own predictions (not teacher-forced) for causal consistency
