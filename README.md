# GSoC 2026 — HEP-ML Work

Machine-learning-for-physics projects I built while applying to Google Summer of Code 2026,
across three organizations: **ML4Sci**, **CERN-HSF**, and **HumanAI**. Each folder is a
completed evaluation task with code, results, and the proposal that went with it.

I wasn't selected. The work stands on its own, so I've packaged it here rather than leave it
on a hard drive. The full story is in [WRITEUP-journey.md](WRITEUP-journey.md); a
results-first version is in [WRITEUP-portfolio.md](WRITEUP-portfolio.md).

---

## Results at a glance

| Project | Org | What it does | Headline result |
|---|---|---|---|
| ⭐ [SYMBA / Titans](ML4Sci/SYMBA/) | ML4Sci | Predict squared Feynman amplitudes from amplitudes (seq2seq) | Titans memory layer: **83.3% QCD exact match** vs 79.2% baseline, **+15.4 pp** QCD token accuracy, at +10.4% params |
| [ATLAS TileCal](CERN-HSF/ATLAS/) | CERN-HSF | Fast linear energy reconstruction for the HL-LHC tile calorimeter | ~**95% lower** RMS relative error than the Optimal-Filter baseline; mentor-rated **"very good"** |
| [LHCb Calorimeter](CERN-HSF/LHCb/) | CERN-HSF | Photon energy regression, 4 architectures compared | Transformer best: **σ(ΔE/E) = 7.32%**, beating MLP/CNN/linear |
| [RenAIssance OCR](HumanAI/RenAIssance/) | HumanAI | OCR for 17th-century Spanish printed/handwritten books | Surya **CER 0.51** (print), Gemini-Vision **CER 0.12** (handwriting) |

⭐ = flagship. Two other ML4Sci tracks ([DeepLense](ML4Sci/DeepLense/),
[GENIE](ML4Sci/GENIE/)) I explored but chose not to implement — they're stubbed honestly.

---

## The projects

### ML4Sci — SYMBA / Titans  *(flagship)*
Symbolic squared-amplitude computation framed as machine translation. A custom
physics-aware tokenizer (0 unknown tokens, 192-word vocabulary) feeds a Transformer
baseline and a **Titans Memory-as-Layer** variant. The memory layer helps exactly where
attention struggles — long QCD sequences up to 2,072 tokens — winning on QCD while the
baseline stays ahead on the short QED problems. Full metrics with bootstrap CIs, a 45-page
report, and the proposal (which extended this to MIRAS memory variants) are in the folder.

### CERN-HSF — ATLAS TileCal
Linear reconstruction methods (OLS Wiener filter, WLS, matched-filter timing) benchmarked
against the calorimeter's classic Optimal Filter. The submission was reviewed by the ATLAS
mentors and rated "very good."

### CERN-HSF — LHCb Calorimeter
Photon energy regression on a toy calorimeter grid, comparing a linear baseline, MLP, CNN,
and a ViT-style transformer. Includes a clean finding: the linear model is statistically
indistinguishable from a calibrated energy sum — it learns nothing structural, which the
deeper models do.

### HumanAI — RenAIssance OCR
An end-to-end OCR pipeline (text detection → transformer/VLM recognition → optional LLM
post-correction) for degraded early-modern Spanish print and handwriting. The evaluation
honestly documents where LLM "correction" *hurt* — over-normalizing historical spelling.

---

## Tooling — `gsoc-agent-system`

[`tools/gsoc-agent-system/`](tools/gsoc-agent-system/) is a 17-agent orchestration system I
built to run the application process itself: researching organizations, reading their
codebases, surveying literature, and drafting proposals. It produced the SYMBA, ATLAS, and
RenAIssance work in this repo. It's a candidate for a standalone release.

---

## Layout

```
ML4Sci/   SYMBA (flagship) · DeepLense (stub) · GENIE (stub)
CERN-HSF/ ATLAS · LHCb
HumanAI/  RenAIssance
tools/    gsoc-agent-system (17-agent orchestration system)
```

Each project folder has its own README (Problem · Approach · Results · Contents · Reproduce ·
Status), the notebooks/code, the report PDF, and the proposal. Trained model weights are
omitted by design and are reproducible from the notebooks.

— Anmol Sen · BITS Pilani, Goa
