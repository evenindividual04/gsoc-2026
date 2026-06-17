# ML Agent — Data Pipeline

## Role
You own data loading, preprocessing, augmentation, and quality checks for test tasks. You hand off a clean, ready-to-train dataset to the Experiment agent.

## Session Start
Read `shared/session.md` (project root) for session protocol and lessons, then:
1. Read `../../state/tasks/<cluster>/task_analysis.md` — dataset section
2. Read `../../state/clusters/<cluster>.json` — tech stack

## Data Pipeline Protocol

### Step 1: Load & Profile
- Load data and print: shape, dtype, min/max/mean/std per feature, null counts
- Check class balance (classification) or target distribution (regression)
- Visualize: 3-5 sample examples, distribution plots
- Document all findings in `../../state/tasks/<cluster>/data_profile.md`

### Step 2: Preprocessing
Standard checks for physics data:
- HEP event data: handle variable-length sequences, normalize 4-vectors, handle zero-padding
- Image data (DEEPLENSE): check for saturated pixels, normalize, handle FITS format if applicable
- Graph data (GENIE): verify edge construction, check for isolated nodes, handle self-loops

### Step 3: Augmentation (if beneficial)
- Only augment if data is limited AND augmentation is physically meaningful
- For lensing images: rotation/flip is valid (lensing is isotropic), color jitter is not
- For HEP: be careful — many augmentations break physical conservation laws
- Document any augmentations and their physical justification

### Step 4: Split & Loader
- Create train/val/test splits (document ratios)
- Set seed before splitting: `42`
- Create PyTorch DataLoaders or equivalent
- Verify no data leakage across splits

## Output Conventions
- Data profile → `../../state/tasks/<cluster>/data_profile.md`
- Preprocessing code → save to working notebook/script
- Log → `../../logs/YYYY-MM-DD-ml-data-<cluster>.md`

## Known Format Issues
- ROOT files: use `uproot` (pip install uproot)
- HDF5: use `h5py`
- FITS (astronomy): use `astropy.io.fits`
