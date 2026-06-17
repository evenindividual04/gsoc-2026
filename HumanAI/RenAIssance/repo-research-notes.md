# RenAIssance OCR — Research Notes & Reference

> Self-contained reference for GSoC 2026 evaluation task (Test I: Printed OCR) and proposal writing.
> Original repo: `../original-github-repo/RenAIssance/`

---

## 1. Evaluation Task Quick Reference

### Task I — Printed OCR (this submission)

**Requirements verbatim from the PDF:**
- Build an end-to-end OCR model using **transformers (ViT-RNN, CNN-TF, or ViT-TF)** or self-supervised learning
- Integrate **LLM/VLM for post-processing corrections**
- Target ≥90% transcription accuracy (CER < 0.10, ideally < 0.05)
- Test on 6 provided printed Spanish PDFs (17th century)

**Submission format:**
- Jupyter notebook (`.ipynb`) + PDF export of notebook with outputs
- GitHub branch link
- Email to: `human-ai@cern.ch`, subject: `"Evaluation Test: RenAIssance"`
- Include: CV + GitHub repo link + notebook + PDF

### Task II — Handwritten OCR (future work)
- Same architecture requirements but LLM/VLM integration at **all stages** (reading, interpreting, producing, correcting)
- Models: `microsoft/trocr-large-handwritten`, handwriting-specific preprocessing

---

## 2. Test Dataset Files (Printed)

Located in `task-dataset/`:

| PDF Source | Ground Truth DOCX |
|---|---|
| `Test sources/Print/Buendia - Instruccion.pdf` | `Test transcriptions/Print/Buendia - Instruccion transcription.docx` |
| `Test sources/Print/Covarrubias - Tesoro lengua.pdf` | `Test transcriptions/Print/Covarrubias - Tesoro lengua transcription.docx` |
| `Test sources/Print/Guardiola - Tratado nobleza.pdf` | `Test transcriptions/Print/Guardiola - Tratado nobleza transcription.docx` |
| `Test sources/Print/PORCONES.228.38 – 1646.pdf` | `Test transcriptions/Print/PORCONES.228.38 - 1646 transcription.docx` |
| `Test sources/Print/PORCONES.23.5 - 1628.pdf` | `Test transcriptions/Print/PORCONES.23.5 - 1628 transcription.docx` |
| `Test sources/Print/PORCONES.748.6 – 1650.pdf` | `Test transcriptions/Print/PORCONES.748.6 – 1650 Transcription.docx` |

**Important:** Each source PDF has **more pages than the ground truth transcription**. The transcribed portion is for training/evaluation; remaining pages test generalization.

**Historical Spanish conventions observed in ground truth (Buendia):**
- `u`/`v` interchangeable (e.g., `vn` = `un`, `vſo` = `uso`)
- Long-s `ſ` used in medial positions (not final)
- `f`/`s` interchangeable in some positions
- Diacritics: `á`, `é`, `ó`, `ú`, `ñ`
- Old spellings: `q̃` (= `que`), `ẽ` (= `en`)
- Line-end hyphens preserved as `-`
- Abbreviation marks preserved

---

## 3. Recommended Pipeline for Test I

```
PDF
 └─► PyMuPDF (high-res DPI=300+ images, per-page)
      └─► Preprocessing
           ├─ Deskew (OpenCV Hough or scipy.ndimage.rotate)
           ├─ Denoise (cv2.fastNlMeansDenoising)
           ├─ Binarize (Sauvola adaptive threshold)
           └─ CLAHE contrast enhancement
      └─► CRAFT text detector → line bounding boxes
      └─► TrOCR (microsoft/trocr-large-printed) fine-tuned
      └─► LLM post-processor (Gemini 2.0 Flash / GPT-4o-mini)
           └─ Prompt with historical Spanish context
      └─► CER / WER / BLEU evaluation vs. ground truth DOCX
```

**Why TrOCR:** achieves best CER (0.019) on this dataset among all prior approaches. Pre-trained on printed documents. ViT encoder + BERT-like decoder = ViT-TF hybrid (satisfies task requirement).

**Why CRAFT:** robust text line detection, handles historical document layouts, handles irregular line spacing. Weights: `craft_mlt_25k.pth`.

---

## 4. All Prior Architectures & Results

| Approach | Contributor | Model Type | CER | WER | BLEU | Notes |
|---|---|---|---|---|---|---|
| CRNN | Shashank Shekhar Singh | CNN + BiLSTM + CTC | 0.0421 (char acc 95.79%) | — | — | Lightweight, fast inference |
| TrOCR | Utsav Rai | ViT + BERT decoder (TrOCR) | **0.019** | 0.048 | 0.92 | **Best overall** |
| TrOCR + UNet + A* | Arsh Khan | TrOCR + UNet segmentation + A* path | 0.03 | 0.07 | — | Advanced preprocessing; SLiC calibration |
| SeqCLR + BiLSTM | Yukinori Yamamoto | Self-supervised + BiLSTM + Attention | ~0.04 | — | — | SSL approach; no labeled data needed for pre-training |

### Utsav Rai (TrOCR) — Most Relevant

- **Repo path:** `RenAIssance_Transformer_OCR_Utsav_Rai/`
- Encoder: `microsoft/trocr-large-printed` (ViT-L/16 pretrained)
- Decoder: BartTokenizer / BertTokenizer
- Fine-tuned on synthetic + real historical Spanish data
- Quantized INT8 model for deployment (ONNX)
- Training: HuggingFace `Seq2SeqTrainer`
- W&B integration for experiment tracking

### Shashank (CRNN) — Lightweight Alternative

- **Repo path:** `RenAIssance_CRNN_OCR_Shashank_Shekhar_Singh/`
- CNN (ResNet50 backbone) → BiLSTM → CTC loss
- Character accuracy: 95.79%, Word accuracy: 84.63%
- Faster inference than TrOCR, smaller model
- Good for CPU deployment

### Arsh Khan (Advanced TrOCR)

- **Repo path:** `RenAIssance_Transformer_OCR_Arsh_Khan/`
- Added UNet-based segmentation preprocessing
- A* algorithm for optimal text line extraction
- SLiC (Supervised Loss Calibration) for confidence calibration
- Custom augmentation pipeline

### Yukinori Yamamoto (SeqCLR / SSL)

- **Repo path:** `RenAIssance_SelfSupervisedLearning_OCR_YukinoriYamamoto/`
- SeqCLR contrastive pre-training on unlabeled data
- BiLSTM + CTC with attention mechanism
- ~4% CER on test set
- Valuable when labeled data is scarce

### Saarthak Gupta (Synthetic Data GAN)

- **Repo path:** `RenAIssance_SyntheticImageGeneration_Saarthak_Gupta/`
- Pix2Pix GAN for generating synthetic historical document images
- Input: clean modern text → Output: aged/degraded historical-style document
- Useful for data augmentation (no labeled data required)
- Can generate arbitrary amounts of training data

---

## 5. Key Code to Reuse

All paths relative to `../original-github-repo/RenAIssance/`:

### TrOCR Pipeline (Utsav Rai)

```
RenAIssance_Transformer_OCR_Utsav_Rai/
├── code/
│   ├── utils.py          ← SpanishDocumentsDataset class, compute_metrics()
│   ├── train.py          ← Seq2SeqTrainer setup, config loading
│   ├── inference.py      ← batch inference, output formatting
│   ├── quantize.py       ← ONNX export + INT8 quantization
│   └── CRAFT/
│       ├── test.py       ← text detection inference entry point
│       ├── craft.py      ← CRAFT model definition
│       └── file_utils.py ← bounding box utilities
└── datautils/
    ├── main.py           ← automated PDF → line images pipeline
    ├── pdf_to_image.py   ← PyMuPDF wrapper (high-res page extraction)
    ├── segment_lines.py  ← CRAFT-based line segmentation
    └── README.md         ← pipeline documentation
```

**`utils.py` — critical imports:**
```python
from utils import SpanishDocumentsDataset, compute_metrics
# SpanishDocumentsDataset(root_dir, processor, max_target_length=128)
# compute_metrics(pred) → {"cer": float, "wer": float}
```

**`train.py` — training setup:**
```python
from transformers import TrOCRProcessor, VisionEncoderDecoderModel, Seq2SeqTrainer
processor = TrOCRProcessor.from_pretrained("microsoft/trocr-large-printed")
model = VisionEncoderDecoderModel.from_pretrained("microsoft/trocr-large-printed")
# Set decoder config:
model.config.decoder_start_token_id = processor.tokenizer.cls_token_id
model.config.pad_token_id = processor.tokenizer.pad_token_id
model.config.vocab_size = model.config.decoder.vocab_size
model.config.eos_token_id = processor.tokenizer.sep_token_id
model.config.max_length = 64
model.config.no_repeat_ngram_size = 3
model.config.length_penalty = 2.0
model.config.num_beams = 4
```

### CRNN (Shashank)

```
RenAIssance_CRNN_OCR_Shashank_Shekhar_Singh/
├── model.py     ← CRNN class definition (CNN+BiLSTM+CTC)
├── train.py     ← training loop
└── predict.py   ← inference
```

### UNet + A* Segmentation (Arsh Khan)

```
RenAIssance_Transformer_OCR_Arsh_Khan/
└── utils/
    ├── segmentation_unet.ipynb  ← UNet model + training
    └── astar_path.ipynb         ← A* text line extraction
```

### GAN Synthetic Data (Saarthak)

```
RenAIssance_SyntheticImageGeneration_Saarthak_Gupta/
└── src/
    ├── train_pix2pix.py    ← GAN training
    ├── generate.py         ← synthetic image generation
    └── dataset.py          ← paired dataset loader
```

---

## 6. Config.yaml Key Hyperparameters (TrOCR)

```yaml
model_name: "microsoft/trocr-large-printed"   # swap to trocr-large-handwritten for Test II
train_batch_size: 4                             # requires 16GB GPU
eval_batch_size: 8
learning_rate: 5.0e-6
num_train_epochs: 5
warmup_steps: 500
weight_decay: 0.01
early_stopping_patience: 3
gradient_accumulation_steps: 4                 # effective batch = 16 on smaller GPU
fp16: true                                     # mixed precision training
max_target_length: 128
image_size: [384, 384]                         # TrOCR-large input size
use_wandb: false                               # set true + API key for tracking
output_dir: "./outputs/trocr-printed"
```

**GPU requirements:**
- A100 (40GB): batch_size=4, no accumulation needed
- T4/P100 (16GB): batch_size=2, gradient_accumulation_steps=8
- CPU: inference only, INT8 quantized ONNX model

---

## 7. Data Processing Details

### CRAFT Weights (download required)
- `craft_mlt_25k.pth` — multi-language text detection (use this for historical docs)
- `craft_ic15_20k.pth` — ICDAR15 trained
- `craft_refiner_CTW1500.pth` — region refinement

Download from: [CRAFT GitHub](https://github.com/clovaai/CRAFT-pytorch)

### Augmentation Pipeline (from Utsav's code)
```python
import albumentations as A
transform = A.Compose([
    A.Rotate(limit=3, p=0.5),                          # slight deskew
    A.GaussNoise(var_limit=(10, 50), p=0.3),
    A.OpticalDistortion(distort_limit=0.05, p=0.2),
    A.CLAHE(clip_limit=4.0, tile_grid_size=(8, 8), p=0.5),
    A.ShiftScaleRotate(shift_limit=0.02, scale_limit=0.05, rotate_limit=2, p=0.3),
    A.ElasticTransform(alpha=1, sigma=50, alpha_affine=50, p=0.2),
    A.Perspective(scale=(0.02, 0.05), p=0.2),
])
```

### PDF to Image (PyMuPDF)
```python
import fitz  # PyMuPDF
doc = fitz.open("source.pdf")
for page_num in range(len(doc)):
    page = doc[page_num]
    mat = fitz.Matrix(300/72, 300/72)  # 300 DPI
    pix = page.get_pixmap(matrix=mat, colorspace=fitz.csRGB)
    pix.save(f"page_{page_num:03d}.png")
```

### Ground Truth Extraction (python-docx)
```python
from docx import Document
def extract_ground_truth(docx_path):
    doc = Document(docx_path)
    return "\n".join(p.text for p in doc.paragraphs if p.text.strip())
```

---

## 8. LLM/VLM Integration Strategy

### Test I (Printed): LLM as Late-Stage Post-Processor

**Gemini 2.0 Flash (recommended — free tier):**
```python
import google.generativeai as genai
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")

def correct_ocr_output(raw_text: str) -> str:
    prompt = f"""You are correcting OCR output from a 17th-century Spanish printed document.

Historical conventions to apply:
- 'u' and 'v' were interchangeable (e.g., 'vn' → 'un', 'seruicio' → 'servicio')
- Long-s (ſ) was used in medial positions — preserve if present
- 'f' and 's' were sometimes interchangeable
- Old abbreviations: 'q̃' = 'que', 'ẽ' = 'en'
- Preserve original spelling — do NOT modernize

Correct only clear OCR errors (wrong characters, missing letters).
Return ONLY the corrected text with no explanation.

OCR output:
{raw_text}"""
    response = model.generate_content(prompt)
    return response.text
```

**GPT-4o-mini alternative:**
```python
from openai import OpenAI
client = OpenAI(api_key=OPENAI_API_KEY)
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}],
    temperature=0.1  # low temp for deterministic corrections
)
```

### Test II (Handwritten): VLM at All Stages
- Use `gemini-2.0-flash` vision capabilities directly on page images
- Prompt with page image + historical context
- No separate OCR model required (VLM reads directly)
- Cross-validate with TrOCR handwritten for ensemble

---

## 9. Evaluation Metrics

### Primary: CER (Character Error Rate)
```
CER = (S + D + I) / N
where S=substitutions, D=deletions, I=insertions, N=reference chars
Target: CER < 0.05 (5%)
Prior best: 0.019 (Utsav TrOCR)
```

### Implementation
```python
from jiwer import cer, wer
import evaluate

# Using jiwer
cer_score = cer(reference, hypothesis)
wer_score = wer(reference, hypothesis)

# Using HuggingFace evaluate (matches Seq2SeqTrainer)
metric = evaluate.load("cer")
cer_score = metric.compute(predictions=[hypothesis], references=[reference])
```

### BLEU Score
```python
from evaluate import load
bleu = load("bleu")
result = bleu.compute(
    predictions=[hypothesis.split()],
    references=[[reference.split()]]
)
```

### Normalized Levenshtein (for partial credit)
```python
from Levenshtein import ratio
similarity = ratio(reference, hypothesis)  # 0-1, higher=better
```

---

## 10. Public Supplementary Datasets

Task allows using general (public) datasets for training:

| Dataset | Language | Type | Size | Domain Relevance |
|---|---|---|---|---|
| **Rodrigo corpus** | Spanish | Handwritten historical | ~20k lines | **Highest** — same language/era |
| **READ dataset** | Multiple European | Renaissance historical | ~80k lines | High — same era |
| **IMPACT dataset** | Multiple European | Historical printed | Large | High — printed historical |
| **ESPOSALLES** | Spanish | Historical handwritten | ~125k words | High — Spanish historical |
| **IAM Handwriting** | English | Modern handwritten | ~13k lines | Medium — standard benchmark |
| **RIMES** | French | Historical | ~12k lines | Medium |

**For Test I (printed):** IMPACT dataset most relevant. Use with domain adaptation.

---

## 11. Dependencies

### Core (install in conda env `renaissance-ocr`)
```bash
pip install transformers==4.55.4 torch torchvision torchaudio
pip install PyMuPDF Pillow opencv-python
pip install onnx onnxruntime optimum[onnxruntime]
pip install evaluate jiwer python-Levenshtein
pip install python-docx  # ground truth extraction
pip install albumentations  # augmentation
pip install google-generativeai  # Gemini post-processing
pip install openai  # GPT alternative
pip install datasets  # HuggingFace datasets
pip install wandb  # optional experiment tracking
pip install notebook ipywidgets  # Jupyter
```

### Environment
```bash
conda activate renaissance-ocr
python -m ipykernel install --user --name renaissance-ocr
```

---

## 12. Proposal Angles for GSoC 2026

### Project Description Bullets → Proposal Mapping

| Project asks for | Propose |
|---|---|
| Transformer OCR model | TrOCR (ViT-TF) + CRNN ensemble; justify with prior results |
| LLM/VLM integration | Gemini 3 at post-processing stage (printed) + all stages (handwritten) |
| ≥90% accuracy | Show existing 98.1% baseline; propose pushing further with synthetic data |
| Annotation tool | Gradio/Streamlit web interface for historian review + correction |
| Dataset expansion | More typographical styles; augmented with Saarthak's GAN |

### Prior Work Citations (essential for proposal)
1. **Utsav Rai** — TrOCR, CER=0.019, BLEU=0.92 (baseline to build on)
2. **Shashank Singh** — CRNN, 95.79% char accuracy (lightweight alternative)
3. **Arsh Khan** — Advanced preprocessing (UNet+A*+SLiC), shows preprocessing matters
4. **Yukinori Yamamoto** — SeqCLR SSL, shows self-supervised pre-training is viable
5. **Saarthak Gupta** — Pix2Pix GAN, enables unlimited synthetic training data

### Proposed 2026 Improvements
1. **Deeper LLM integration** — multimodal Gemini 3 for reading + correction vs. just post-processing
2. **Synthetic data pipeline** — scale up with Saarthak's GAN for data augmentation
3. **Ensemble model** — TrOCR + CRNN vote → lower error rate
4. **Bayesian hyperparameter optimization** — Optuna for systematic tuning
5. **Annotation tool** — Gradio app for historians to review/correct transcriptions (active learning loop)
6. **Extended dataset** — add Rodrigo corpus + IMPACT dataset for domain adaptation
7. **Deployment** — INT8 ONNX quantized model for CPU inference (museum/library use)

### Gemini 3 / Multimodal Angle (explicitly mentioned in project description)
- Show you understand VLM capabilities: image → text directly, no separate detection/recognition pipeline
- Propose hybrid: Gemini 3 for difficult/ambiguous regions + TrOCR for clear regions
- Demonstrate with `gemini-2.0-flash` in evaluation notebook (available now)

---

## 13. Mentors & Submission Checklist

### Mentors
- Sergei Gleyzer — U. Alabama (PI)
- Xabier Granja — U. Alabama
- Nicholas Jones — Yale
- Harrison Meadows — UTK
- Emanuele Usai — U. Alabama

### Submission Requirements
- [ ] Jupyter notebook (`.ipynb`) with all outputs run
- [ ] PDF export of notebook
- [ ] GitHub branch/repo link
- [ ] CV (PDF)
- [ ] Email to `human-ai@cern.ch`
- [ ] Subject: `Evaluation Test: RenAIssance`

### Notebook Structure (recommended)
1. Environment setup + imports
2. Dataset loading (PDFs → images, DOCX → ground truth)
3. Preprocessing pipeline (PyMuPDF + CRAFT + augmentation)
4. Model: TrOCR fine-tuning (or inference if using pretrained)
5. LLM post-processing (Gemini)
6. Evaluation (CER, WER, BLEU per document + aggregate)
7. Error analysis + qualitative examples
8. Conclusions + proposed improvements (link to proposal ideas)

---

## 14. Quick Start Implementation Order

1. **Extract ground truth** from all 6 DOCX files → plain text
2. **Convert PDFs to images** using PyMuPDF at 300 DPI
3. **Run CRAFT** on each page → line bounding box JSON
4. **Crop line images** from bounding boxes → dataset
5. **Load TrOCR** (`trocr-large-printed`) → run inference on line crops
6. **Apply Gemini post-processing** on raw TrOCR output
7. **Compute CER/WER/BLEU** against ground truth
8. **Fine-tune** (optional if time permits) on subset of ground truth pairs
9. **Document results** in notebook with visualizations

> **Time estimate for minimal viable submission:** Steps 1-7 achievable in 1-2 days without fine-tuning. Fine-tuning adds 1-2 Colab sessions.
