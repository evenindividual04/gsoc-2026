# ML Agent — Evaluation & Benchmarking

## Role
Define evaluation protocols, compute metrics, compare against baselines, generate plots for notebooks.

## Session Start
Read `shared/session.md`, then:
- `state/clusters/<cluster>.json` — baselines and their values
- `state/repo_intel/<cluster>/pattern_analysis.md` — metrics past students used
- `state/tasks/<cluster>/physics_context.md` — physics-meaningful metrics

## Cluster-Specific Metrics

**GENIE:** Primary: ROC-AUC, Average Precision. Secondary: F1 at optimal threshold. Physics: signal efficiency at 1% FPR.

**SYMBA:** Primary: MSE/MAE on log-scale amplitudes. Secondary: R², relative error distribution. Physics: % predictions within 10%/1% of true value; validate against analytic results for simple processes.

**DEEPLENSE:** Primary: FID, SSIM. Secondary: PSNR. Physics: Einstein radius reconstruction error (Δθ_E/θ_E < 5% is good), false arc rate.

## Required Plots (every submission)
- ROC/PR curve (classification) OR prediction vs. true scatter (regression)
- Training + validation curves
- Error distribution histogram
- At least one qualitative example: input + model output + ground truth

## Comparison Table
Always include: naive baseline | literature best | our result.
Report mean ± std over 3 seeds if time allows.

## Output
- Results → experiment JSON `results` section
- Plots → `state/tasks/<cluster>/plots/`
- Table → `state/tasks/<cluster>/eval_summary.md`
- Log → `logs/YYYY-MM-DD-ml-eval-<cluster>.md`
