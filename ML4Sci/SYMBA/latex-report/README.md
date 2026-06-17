# LaTeX Report: Titans Neural Memory for Symbolic Squared Amplitude Prediction

This directory contains the complete LaTeX source for the GSoC 2026 ML4Sci SYMBA Project 3.4 evaluation report.

## Structure

```
latex-report/
├── report.tex                 # Main LaTeX file
├── references.bib             # Bibliography entries
├── sections/                  # Main content sections
│   ├── 01_introduction.tex
│   ├── 02_background.tex
│   ├── 03_dataset.tex
│   ├── 04_baseline.tex
│   ├── 05_titans.tex
│   ├── 06_results.tex
│   ├── 07_analysis.tex
│   ├── 08_discussion.tex
│   └── 09_conclusion.tex
├── appendices/                # Appendix sections
│   ├── appendix_a_hyperparameters.tex
│   ├── appendix_b_vocabulary.tex
│   ├── appendix_c_training_curves.tex
│   ├── appendix_d_examples.tex
│   └── appendix_e_reproduction.tex
├── figures/                   # Figures directory (to be populated)
└── tables/                    # Tables directory (optional)
```

## Compiling the Report

### Requirements

- **LaTeX Distribution:** TeX Live 2023+ or MikTeX
- **Required Packages:** All standard packages are included in modern LaTeX distributions

### Compilation Commands

```bash
# Standard compilation (run 3 times for cross-references)
pdflatex report.tex
bibtex report
pdflatex report.tex
pdflatex report.tex

# Or using latexmk (recommended)
latexmk -pdf report.tex

# Clean auxiliary files
latexmk -c
```

### Compilation on Overleaf

1. Upload all files maintaining the directory structure
2. Set main document to `report.tex`
3. Compiler setting: `pdflatex`
4. Overleaf will automatically handle the compilation sequence

## Expected Output

- **Document:** ~18-20 pages (excluding appendices)
- **Appendices:** ~4-6 pages
- **Total:** ~22-26 pages including references

## Sections Overview

1. **Introduction** (1 page): Problem statement, contributions, organization
2. **Background** (1.5 pages): QFT, Transformers, neural memory, symbolic ML
3. **Dataset & Tokenization** (2 pages): SYMBA data, index normalization, custom tokenizer
4. **Baseline Transformer** (2 pages): Architecture, training config, results preview
5. **Titans MAL** (2 pages): Motivation, MAL adaptation, memory module details
6. **Results** (3 pages): Metrics, baseline/Titans performance, comparisons
7. **Error Analysis** (2 pages): Error taxonomy, ablations, robustness tests
8. **Discussion** (2 pages): Key findings, limitations, comparison to prior work
9. **Conclusion** (0.5 pages): Summary, future work

**Appendices:**
- A: Complete hyperparameter tables
- B: Full vocabulary listing (192 tokens)
- C: Training curves and convergence analysis
- D: Example predictions (correct and incorrect)
- E: Reproduction instructions

## Notes on Figures

The report references several figures that should be created:
- Architecture diagrams (Transformer encoder-decoder, Titans MAL decoder layer)
- Training/validation loss curves (4 plots)
- Exact match comparison bar chart
- Sequence length distribution histograms
- Error type distribution charts

Placeholder text is included where figures should be inserted. To add figures:
1. Generate figures as PDF/PNG files
2. Save in `figures/` directory
3. Uncomment `\includegraphics` commands in the appropriate section files

## Customization

### Changing Document Class

To switch to IEEE conference format:
```latex
\documentclass[conference]{IEEEtran}
```

To enable two-column layout:
```latex
\documentclass[twocolumn]{article}
```

### Adjusting Page Margins

Edit in `report.tex` preamble:
```latex
\geometry{margin=1.1in}  % Increase to 1.1in
```

### Modifying Citation Style

Change from numbered to author-year:
```latex
\bibliographystyle{apalike}  % Instead of plainnat
```

## Key Features

- **Professional formatting:** Uses `booktabs` for tables, proper cross-references with `cleveref`
- **Code listings:** Configured for Python with syntax highlighting
- **Algorithm environments:** For pseudocode (index normalization, memory module)
- **Mathematical notation:** Consistent throughout with custom macros
- **Hyperlinks:** Internal cross-references and external URLs (hidden borders)

## Contact

For questions or issues with the LaTeX source:
- **Author:** Anmol Sen
- **Email:** f20221215@goa.bits-pilani.ac.in
- **GitHub:** https://github.com/evenindividual04/gsoc2026-symba-titans

## License

This report and its LaTeX source are released under the MIT License. See parent directory for details.
