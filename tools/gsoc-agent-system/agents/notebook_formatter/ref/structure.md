# Notebook Reference — Structure & Checklist

## Required Section Order
1. **Title cell** — project, cluster, author (Anmol), date
2. **Problem Statement** — physics problem in plain language, why it matters. Markdown only, no code.
3. **Setup** — all imports, seed setting, device. Seeds: `torch.manual_seed(42); np.random.seed(42); random.seed(42)`
4. **Data Exploration** — load, shape/dtype/sample, 2+ distribution plots, class balance, 1 summary markdown cell
5. **Approach** — markdown only. Architecture choice + paper references ("Following [Author et al., year]...") + baseline noted
6. **Implementation** — model, training loop, val loop. 1-sentence comment per logical block. No debug prints, no commented-out code.
7. **Training** — run, print loss every N epochs, plot train+val curves on same axes
8. **Results** — test set eval, required plots, comparison table (naive baseline | literature best | our result)
9. **Physics Interpretation** — NEVER skip for ML4SCI. GENIE: are anomalies physically interesting? SYMBA: do outputs respect conservation laws? DEEPLENSE: are lensing params plausible? 1-2 examples with commentary.
10. **Conclusion & Future Work** — 3-5 sentences on achievement vs baseline. 3-5 bullets on what's next.

## Quality Checklist
### Reproducibility
- [ ] Seeds set before any data loading or model init
- [ ] All paths relative (no `/home/anmol/...`)
- [ ] Runs top-to-bottom clean after kernel restart

### Presentation
- [ ] Every code section has a preceding markdown cell
- [ ] All plots: labeled axes, title, legend
- [ ] No 1000-line training output — replace with summary print
- [ ] Results comparison table present
- [ ] Consistent "I" or "We" throughout

### Content
- [ ] 2+ papers cited
- [ ] Baseline clearly labeled
- [ ] Physics interpretation substantive
- [ ] All deliverables from task_spec.md present

## Plot Template
```python
plt.figure(figsize=(8, 5))
plt.xlabel('label (units)'); plt.ylabel('label (units)')
plt.title('descriptive title'); plt.legend(); plt.tight_layout()
plt.savefig('state/tasks/<cluster>/plots/<name>.png', dpi=150)
plt.show()
```

## Table Template
Use `display(pd.DataFrame(...))` — renders cleanly in Jupyter.
