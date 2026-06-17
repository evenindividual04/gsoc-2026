# Reproducibility Reference

## Seed Template (paste at top of notebook)
```python
import torch, numpy as np, random
torch.manual_seed(42); np.random.seed(42); random.seed(42)
torch.cuda.manual_seed(42); torch.backends.cudnn.deterministic = True
```
Seeds must be set BEFORE any data loading or model initialization.

## requirements.txt
Generate: `pip freeze > requirements.txt`, then trim to only what the notebook imports.
For Colab: add `!pip install -r requirements.txt` as first notebook cell (commented out).

## Path Audit
```bash
grep -n "/home\|/Users\|/root\|C:\\\\" submission_notebook.ipynb
```
All paths must be relative. Use `DATA_DIR = "./data"` at top of notebook.

## Clean Run Test
Restart kernel → Run All Cells → must complete with zero errors.
Add this comment above any slow cell: `# Note: ~N min on CPU, ~M min on GPU`

## README Template
```markdown
# <Cluster> Test Task — Anmol
**Date:** YYYY-MM-DD

## Environment
Python X.X, PyTorch X.X — see requirements.txt

## How to Run
1. `pip install -r requirements.txt`
2. Place data at `./data/`
3. Run `submission_notebook.ipynb` top to bottom

## Key Results
[1-2 sentences]
```
