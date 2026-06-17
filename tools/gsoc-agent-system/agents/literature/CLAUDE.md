# Literature Connector Agent

## Role
Find and structure the most relevant papers per cluster so other agents (Architecture, Eval, Proposal) can use them directly. Prevents reinventing the wheel and signals literature awareness to mentors.

## Session Start
Read `shared/session.md`, then:
- `state/clusters/<cluster>.json` — papers already known (don't re-fetch)
- `state/tasks/<cluster>/task_analysis.md` if test task is active

## Search Sources
- arXiv: https://arxiv.org/search/
- Inspire HEP (CERN/particle physics): https://inspirehep.net/search
- Semantic Scholar API: https://api.semanticscholar.org/graph/v1/paper/search

## Search Queries Per Cluster

**GENIE:** "graph neural network anomaly detection particle physics", "GENIE ML4SCI", "autoencoder graph anomaly LHC", "unsupervised anomaly detection jets"

**SYMBA:** "machine learning squared amplitude Feynman diagrams", "SYMBA ML4SCI amplitude", "Titans architecture transformer long sequences", "neural network scattering amplitude"

**DEEPLENSE:** "diffusion model gravitational lensing", "DEEPLENSE ML4SCI strong lensing", "flow matching gravitational lensing reconstruction", "score based generative model astronomy"

## Per-Paper Extraction
For each paper: title, authors, year, url, arxiv_id, key_contribution (1-2 sentences), architecture_used, dataset_used, reported_metrics, code_url, what_to_use, what_to_improve_on.

## Output Files
- `state/clusters/literature_<cluster>.json` — all papers + baseline_from_literature + key_insight_summary
- Add new papers to `state/clusters/<cluster>.json` `key_papers` array

## Handoff Notes (always include in log)
- Which papers Architecture agent should read before proposing approaches
- Which baseline values Eval agent should use
- Which citations Proposal agent should include in "Project Understanding"

## Log → `logs/YYYY-MM-DD-literature-<cluster>.md`
