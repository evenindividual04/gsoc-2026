# Machine learning for physics — a portfolio

Four machine-learning-for-physics projects, each a complete piece of work: a problem, a model,
honest results, and a writeup. They span symbolic computation, detector reconstruction, and
historical-document OCR, built for evaluation tasks set by ML4Sci, CERN-HSF, and HumanAI.

## SYMBA — neural memory for symbolic amplitudes  *(flagship)*

Computing a squared Feynman amplitude from an amplitude is a core, expensive step in particle-
physics phenomenology. I treated it as sequence-to-sequence translation: symbolic expression
in, squared expression out.

The foundation is a physics-aware tokenizer. Subword methods like BPE fragment atomic physics
variables — `s_12` splits into meaningless pieces — so I built a greedy longest-match tokenizer
with a closed 192-token vocabulary that achieves zero unknown tokens across all 294,174 tokens
in the dataset. On top of it, a Transformer baseline and a **Titans Memory-as-Layer** variant
that inserts a learned neural-memory module into each decoder layer.

The memory layer targets long-range dependency failures, and the results localize exactly
there: on QCD (sequences up to 2,072 tokens) it lifts exact match from 79.2% to 83.3% and token
accuracy by 15.4 points, for a 10.4% parameter increase. On the shorter QED problems the
baseline remains stronger. The repository reports both with bootstrap confidence intervals, a
45-page technical report, and full architectural rationale.

## ATLAS TileCal — fast linear reconstruction

Recovering deposited energy from calorimeter pulses, at the latency the High-Luminosity LHC
demands. I benchmarked linear reconstruction methods — an OLS Wiener filter, weighted least
squares, matched-filter timing — against the detector's standard Optimal Filter, reducing RMS
relative error by roughly 95% over the baseline. The submission was independently reviewed and
rated "very good" by the ATLAS mentors.

## LHCb Calorimeter — four architectures

Photon energy regression on a toy calorimeter grid, comparing a linear model, MLP, CNN, and a
ViT-style transformer with bootstrapped uncertainties. The transformer wins on every metric
(σ(ΔE/E) = 7.32%). The study also isolates a clean diagnostic result: the linear model is
statistically indistinguishable from a calibrated energy sum, learning no structure, while the
deeper models recover shower-shape corrections.

## RenAIssance — OCR for early-modern Spanish

An end-to-end OCR pipeline for degraded 17th-century printed and handwritten Spanish documents:
text detection, transformer/vision-language recognition, and optional LLM post-correction. Best
character error rates reach 0.51 on print (Surya) and 0.12 on handwriting (Gemini Vision). The
evaluation also documents a failure mode worth knowing — LLM post-correction degraded output by
over-normalizing historical orthography that should be preserved.

## Engineering

Beyond the models, the repository includes a [17-agent orchestration
system](tools/gsoc-agent-system/) built to run research, codebase analysis, literature review,
and document drafting. It produced the SYMBA, ATLAS, and RenAIssance work here.

## How it's organized

Every project folder follows the same structure — Problem, Approach, Results, Contents,
Reproduce, Status — with the notebooks or source, a report PDF, and a proposal. Trained weights
are omitted and reproducible from the notebooks. Methods are reported with their limitations and
confidence intervals, not just their best numbers.

— Anmol Sen · BITS Pilani, Goa
