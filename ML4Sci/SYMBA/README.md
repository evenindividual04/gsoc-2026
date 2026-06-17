# SYMBA — Symbolic Squared Amplitude Computation via Seq2Seq Translation

> ML4Sci GSoC 2026 evaluation: seq2seq machine translation of symbolic amplitude
> expressions to squared amplitudes, comparing a Transformer baseline against a
> Titans Memory-as-Layer augmentation on QED and QCD physics domains.

---

## Problem

Calculating squared matrix elements from Feynman diagram amplitudes is a core step in
particle physics phenomenology. The SYMBA dataset frames this as a symbolic
sequence-to-sequence task: given a normalized amplitude expression, predict the
corresponding squared amplitude.

**Why this is hard:**
- QCD amplitude sequences reach 2,072 tokens (median 246); standard attention degrades
  at long range, losing track of nested Lorentz index contractions and parenthesis depth.
- QED sequences are short (median 103, max 247) and converge quickly; QCD requires
  architectural support for long-range state tracking.
- Physics variables are atomic (`s_12`, `m_mu`, `gamma`, `IDX_0`) — standard subword
  tokenizers (BPE, SentencePiece) fragment them, destroying semantic identity.

---

## Approach

### Data

- **Dataset:** SYMBA, 594 symbolic amplitude / squared-amplitude pairs
  — QED (360) + QCD (234), 2→2 scattering, tree levels 0–9
- **Split:** stratified 80-10-10 (seed 42)
  — 475 train / 59 val / 60 test (36 QED + 24 QCD)
- **Index normalization:** arbitrary integer suffixes (`%gam_249`, `k_43`) are
  replaced by `IDX_0`, `IDX_1`, … in left-to-right encounter order, making
  algebraically identical structures tokenize identically across samples.

### Tokenizer

Custom physics-aware greedy longest-match regex tokenizer:
- Tokens sorted by descending length so `s_12` matches before `s`, `IDX_119` before
  `IDX_11`, `reg_prop` before `reg`.
- **192-token closed vocabulary** — 4 special, 8 masses, 6 Mandelstam, 4 momenta,
  24 numbers, 3 physics operators, 2 coupling constants, 13 particles, 11 operators,
  120 IDX tokens.
- **0 UNK tokens** across all 294,174 tokens in the full dataset.
- Lossless round-trip (encode → decode → retokenize produces identical sequence).

BPE was explicitly rejected: it fragments `s_12` → `s / _ / 12`, `gamma` → `ga / mma`,
`IDX_0` → `ID / X_ / 0` — each an atomic QFT unit that must stay whole.

### Models

**Task 2 — Transformer baseline**

Standard encoder-decoder Transformer (Vaswani et al., 2017) with Pre-Layer Norm:

| Hyperparameter | Value |
|---|---|
| d_model | 128 |
| nhead | 4 |
| Encoder / decoder layers | 3 / 3 |
| dim_feedforward | 512 |
| Positional encoding | Sinusoidal (max 2,200) |
| Parameters | **1,437,696** |

QED and QCD are trained as **separate models** (incompatible sequence-length
distributions, different coupling regimes, dataset-size imbalance).

**Tasks 1.2 + 3.4 — Titans Memory-as-Layer (MAL)**

The MAL variant inserts a 2-layer neural memory MLP as an additional sublayer in each
decoder layer, between self-attention and cross-attention:

```
x → Self-Attn → NeuralMemory (+ α gate) → Cross-Attn → FFN → x_out
```

Key design decisions:
- **MAL over MAC/MAG:** MAL integrates cleanly into encoder-decoder without competing
  with cross-attention or adding sequence length; MAC prepends memory tokens that
  conflict with the existing encoder path; MAG's multiplicative gating is unstable.
- **Memory MLP:** `d_model (128) → mem_dim (64) → d_model (128)`, GELU activation,
  surprise-weighted online update rule, per-sequence memory reset.
- **Learnable gate α (init 0):** `x += tanh(α) * mem_out` — gate starts at zero so
  the model begins as a pure Transformer and opens the memory path gradually.
- **Persistent encoder tokens:** 4 learnable task tokens prepended to encoder input
  (512 parameters, negligible overhead).
- **Parameters:** 1,587,459 (+149,763 / +10.4% over baseline).

The placement order (self-attn → memory → cross-attn) is deliberate: self-attention
first integrates decoder context; the memory update is conditioned on that richer
representation; cross-attention then queries the encoder with a memory-enriched state.

---

## Results

All numbers are from held-out **test sets** (never seen during training or validation).
See RESULTS.md for bootstrap 95% CIs (10,000 resamples).

### Head-to-head (test set)

| Metric | Model | QED | QCD |
|---|---|---|---|
| Exact match | Transformer baseline | **88.89%** (32/36) | 79.17% (19/24) |
| | Titans MAL | 83.33% (30/36) | **83.33%** (20/24) |
| Token accuracy | Transformer baseline | **97.41%** | 81.67% |
| | Titans MAL | 97.34% | **97.06%** |

**Honest framing:**
- The baseline wins on QED (shorter sequences, no long-range memory needed).
- Titans MAL wins on QCD (+4.16 pp exact match, **+15.39 pp token accuracy**).
- The QCD gain traces directly to the memory module handling sequences up to 2,072
  tokens — the structural failure mode that MAL targets.
- QCD test N=24; 95% bootstrap CI for MAL: [66.67%, 95.83%]. Promising, not definitive.

### Parameter efficiency

| Model | Parameters | QCD Exact Match |
|---|---|---|
| Transformer baseline | 1,437,696 | 79.17% |
| Titans MAL | 1,587,459 (+10.4%) | 83.33% |

A 10.4% parameter overhead yields +4.16 pp exact match and near-perfect QCD token
accuracy (97.06%).

### Size ablation (QCD)

Medium config (5,578,944 params) achieves higher training accuracy but lower test exact
match than Small — overfitting on 187 QCD training samples. Small config is optimal.

---

## Contents

```
SYMBA/
├── notebooks/
│   ├── notebook1_preprocessing.ipynb   # index normalization, tokenizer, dataset splits
│   ├── notebook2_transformer_baseline.ipynb  # Task 2: baseline training + evaluation
│   └── notebook3_titans_mal.ipynb      # Tasks 1.2 + 3.4: MAL training + evaluation
├── report.pdf                          # full technical report (PDF)
├── RESULTS.md                          # all metrics with bootstrap 95% CIs
├── ARCHITECTURE.md                     # design rationale for every significant decision
├── LATEX_REPORT_SUMMARY.md             # LaTeX report section summary
├── dataset_analysis.py                 # dataset profiling script
├── requirements.txt                    # Python dependencies
├── data/
│   └── processed/
│       ├── data_profile.json           # dataset statistics
│       ├── token_length_distributions.png
│       └── vocab_breakdown.png
├── weights/
│   ├── transformer_results.json        # baseline test metrics
│   ├── titans_results.json             # MAL test metrics
│   ├── baseline_qed_training_log.csv
│   ├── baseline_qcd_training_log.csv
│   ├── titans_qed_training_log.csv
│   ├── titans_qcd_training_log.csv
│   └── plots/                          # training curves, comparison figures
├── latex-report/                       # LaTeX source for the report
└── proposal/
    ├── 057_titans_for_squared_amplitude_calculation.md  # ML4Sci project idea
    └── Titans_Proposal.pdf             # full GSoC 2026 proposal
```

**Note:** Trained model weights (`.pt` files) are gitignored — they are not in the
repo. All weights are fully reproducible by running the notebooks in order.

---

## Reproduce

**Requirements:** Python 3.11, PyTorch 2.6

```bash
pip install -r requirements.txt
```

Run notebooks in order:

1. `notebook1_preprocessing.ipynb` — loads SYMBA data, applies index normalization,
   builds the 192-token vocabulary, creates stratified splits, saves processed splits.
2. `notebook2_transformer_baseline.ipynb` — trains and evaluates the Transformer
   baseline on QED and QCD; saves `.pt` weights and training logs.
3. `notebook3_titans_mal.ipynb` — trains and evaluates the Titans MAL model; runs the
   head-to-head comparison, size ablation, robustness check, and physics validity checks.

Each notebook is self-contained after its prerequisites are run in order. Training on
CPU is supported but slow — notebook 2 QCD runs ~750 epochs; MPS or CUDA recommended.

---

## Status

ML4Sci GSoC 2026 evaluation task — Tasks 1.2 (tokenizer), 2 (Transformer baseline),
and 3.4 (Titans MAL augmentation). Not selected for the program.

Work is complete and reproducible. The proposal (`proposal/`) extended this evaluation
to MIRAS-based memory variants and multi-process generalization.

**Limitations (honest):**
- Tree-level 2→2 processes only; loop corrections and higher multiplicity are out of scope.
- 187 QCD training samples — small dataset regime; results should be interpreted with CIs.
- No algebraic equivalence check — mathematically equal but differently-written targets
  score as incorrect.
