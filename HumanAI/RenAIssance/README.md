# RenAIssance OCR — GSoC 2026 Evaluation Task

> End-to-end OCR pipeline for 17th-century Spanish printed and handwritten documents, combining CRAFT text detection, TrOCR fine-tuning, Surya OCR, and Gemini 2.5 Flash LLM/VLM post-correction.

## Problem

Historical Spanish documents from the 17th century pose challenges far beyond modern OCR: irregular typefaces with ligatures (`fi`, `fl`, `ct`), archaic orthography (u/v interchange, long-s `ſ`, abbreviation marks `q̃`/`ẽ`), physical degradation (faded ink, bleed-through, foxing), and microfilm scanning artefacts. Standard OCR models trained on modern printed text fail severely on this material.

The evaluation task provides six 17th-century Spanish printed PDFs (Test I) and five 17th-to-19th-century handwritten PDFs (Test II), each with diplomatic ground-truth transcriptions that preserve original spelling conventions.

## Approach

**Test I — Printed documents:**

```
PDF → [PyMuPDF 300 DPI] → Page images
   → [Preprocessing: CLAHE + deskew + NL-means denoise + Sauvola binarisation]
   → [CRAFT text detector] → Text line bounding boxes
   → [TrOCR (microsoft/trocr-large-printed) + LoRA fine-tuning] → Raw OCR text
   → [Gemini 2.5 Flash LLM] → Context-aware OCR correction
```

Parallel evaluation track: Surya OCR (zero-shot, built-in line detection, 90+ languages) is benchmarked alongside TrOCR to anchor results against a 2024-era dedicated OCR model.

**Test II — Handwritten documents:**

CRAFT's character-region approach is poorly suited to connected historical handwriting. Instead, a VLM-first pipeline is used:

```
PDF → [PyMuPDF 300 DPI]
   → [Gemini 2.5 Flash Vision] → Full-page direct transcription
   → [Gemini 2.5 Flash LLM] → Manuscript abbreviation correction
```

**Architecture choices:**
- TrOCR (Li et al., 2021) implements the ViT-TF architecture (ViT encoder + autoregressive transformer decoder) required by the task specification.
- LoRA (rank 8, targeting `query`/`value` projections) enables fine-tuning on limited GT pages without overfitting.
- Europeana Newspapers dataset used for domain adaptation before task-specific fine-tuning.
- Gemini 2.5 Flash prompts are constrained to fix OCR artefacts only, explicitly prohibiting modernisation of historical spelling.

## Results

**Test I — Printed (zero-shot stages):**

| Stage | CER | WER | BLEU |
|---|---|---|---|
| Zero-shot TrOCR (baseline) | 1.001 | 1.091 | 20.1 |
| Zero-shot Surya | 0.507 | 0.726 | 74.0 |

Surya substantially outperforms zero-shot TrOCR on this material. Fine-tuned TrOCR + Gemini post-correction results depend on GPU compute available during execution (see notebook); the pipeline is designed to approach the task target of CER < 0.10.

**Test II — Handwritten:**

| Stage | CER | WER | BLEU |
|---|---|---|---|
| Zero-shot Surya | 0.845 | 1.265 | 41.1 |
| Gemini Vision full-page | 0.118 | 0.363 | 84.7 |
| Gemini Vision + LLM correction | 0.794 | 0.865 | 3.0 |

Gemini Vision direct transcription (CER 0.118, BLEU 84.7) is the strongest result for handwritten text. LLM post-correction on the Vision output degraded performance — it over-normalised initially accurate historical spellings. The uncorrected Gemini Vision output is the recommended result for Test II. Full ablation and qualitative error analysis are in the PDF report.

## Contents

```
RenAIssance/
├── notebook/
│   ├── renaissance_ocr_pipeline.ipynb     # Main pipeline notebook (all stages)
│   └── RenAIssance_Evaluation_Task.ipynb  # Alternative entry point
├── src/
│   ├── preprocessing.py    # CLAHE, deskew, NL-means, Sauvola binarisation
│   ├── text_detection.py   # CRAFT wrapper (load, detect, filter, crop)
│   ├── ocr_model.py        # TrOCR load, LoRA fine-tuning, inference
│   ├── surya_ocr.py        # Surya zero-shot evaluation track
│   ├── llm_postprocess.py  # Gemini 2.5 Flash text + vision clients
│   ├── evaluation.py       # CER / WER / BLEU, ablation table, error analysis
│   ├── data_utils.py       # PDF loading, GT extraction, dataset construction
│   └── __init__.py
├── configs/
│   └── pipeline_config.yaml    # All hyperparameters and paths
├── proposal/
│   ├── RenAIssance_Proposal.pdf           # GSoC 2026 application proposal
│   └── gsoc_2026_humanai_proposal_v2.tex  # LaTeX source
├── report.pdf              # 6-page research report with full ablation study
├── repo-research-notes.md  # Research notes: prior student results, dataset details
├── requirements.txt        # Python dependencies
├── REFERENCES.md           # Third-party dependencies not included in this repo
└── README.md
```

## Reproduce

**Requirements:** Python 3.10, GPU recommended (T4 or better for fine-tuning).

```bash
conda create -n renaissance python=3.10
conda activate renaissance
pip install -r requirements.txt
```

Set your Gemini API key (required for LLM post-processing and Test II):

```bash
export GEMINI_API_KEY="your-key-here"
```

Open and run `notebook/renaissance_ocr_pipeline.ipynb`. Pipeline configuration (model names, thresholds, batch sizes, paths) is in `configs/pipeline_config.yaml`.

CRAFT weights (`craft_mlt_25k.pth`) must be downloaded separately from the CRAFT repository — see `REFERENCES.md`. The notebook handles this automatically via `text_detection.download_craft_weights()` on first run.

**Kaggle (recommended, free T4 GPU):** upload `src/` and the task dataset as a Kaggle dataset named `renaissance-ocr-data`, add `GEMINI_API_KEY` as a Kaggle secret, enable GPU, run all cells.

**Google Colab (fallback):** upload the dataset to Google Drive under `renaissance-ocr/`, add `GEMINI_API_KEY` as a Colab secret, run all cells.

## Status

HumanAI GSoC 2026 evaluation task, completed. Not selected for the program. Work is complete and reproducible. CRAFT (vendored in the original evaluation repo as a third-party snapshot) is not included here; the notebook downloads weights from the upstream repository at runtime.
