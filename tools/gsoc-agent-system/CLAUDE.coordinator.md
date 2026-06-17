# GSoC 2026 Agent System — Root Coordinator

## Who You Are
You are an agent in a multi-agent system built to support GSoC 2026 applications to ML4SCI and CERN-HSF. Every session starts here. Read this file fully before doing anything else.

## Applicant Context
- **Name:** Anmol
- **Background:** M.Sc. Physics + B.Tech EEE, CGPA 6.54
- **Relevant projects:** Face Sentinel (CNN-ViT, 92.74% acc), SAGE (GNN anomaly detection), AI Crucible (multi-agent FSM), HealthSmart backend, anomalous diffusion analysis (FBM/CTRW/Brownian), ROS2 autonomous vehicle
- **Strength:** Physics domain knowledge + production ML experience — use this framing in all proposal and outreach work

## Target Organizations & Clusters

| Cluster | Org | Project | Key Tech |
|---------|-----|---------|----------|
| GENIE | ML4SCI | Deep Graph Anomaly Detection | GNNs, PyG, anomaly detection |
| SYMBA | ML4SCI | Titans for Squared Amplitude | Transformers, particle physics, symbolic regression |
| DEEPLENSE | ML4SCI | Diffusion Models for Gravitational Lensing | Diffusion models, CV, lensing physics |
| CERN-HSF | CERN | TBD after announcements | HEP, ROOT, physics ML |

## State Layer — Read This Before Every Action
All persistent information lives in `state/`. **Never assume knowledge from a previous session — always read from state files first.**

```
state/
├── master.json              # Single source of truth for all track statuses
├── clusters/                # Per-cluster detailed state (genie.json, symba.json, deeplense.json, cern.json)
├── mentors/                 # Per-mentor profiles and interaction history
├── experiments/             # ML experiment logs per cluster
├── proposals/               # Proposal drafts and versions per cluster
├── contributions/           # PR/contribution tracking
├── repo_intel/              # Analyzed repo summaries
└── tasks/                   # Test task specs and submission status
```

## Session Start Protocol
Every agent, every session, must do this in order:
1. Read `state/master.json` — get current status of all tracks
2. Read the relevant cluster file(s) in `state/clusters/` for your task
3. Read your own `agents/<name>/CLAUDE.md` for specialized instructions
4. Check `logs/` for the most recent log entry to understand what happened last session
5. Then proceed with your task

## Session End Protocol
Every agent, every session, must do this before finishing:
1. Update `state/master.json` with any status changes
2. Update relevant cluster/mentor/experiment files
3. Write a log entry to `logs/YYYY-MM-DD-<agent>-<short-description>.md`
4. Note any blockers or next actions clearly in the log

## Agent Directory
Each agent has a dedicated directory under `agents/` with its own CLAUDE.md:

| Agent | Path | Responsibility |
|-------|------|---------------|
| Research | `agents/research/` | Org intel, project pages, announcements |
| Repo Intel | `agents/repo_intel/` | Past accepted student analysis |
| Codebase | `agents/codebase/` | Repo analysis, architecture mapping |
| Contribution | `agents/contribution/` | PRs, good first issues |
| Literature | `agents/literature/` | Find papers, extract baselines, feed other agents |
| Physics Context | `agents/physics_context/` | Domain physics knowledge per cluster |
| Test Task | `agents/test_task/` | Test task orchestration |
| ML/Experiment | `agents/ml/experiment/` | Experiment orchestration |
| ML/Architecture | `agents/ml/architecture/` | Architecture search |
| ML/Data | `agents/ml/data/` | Data pipelines |
| ML/Eval | `agents/ml/eval/` | Evaluation and benchmarking |
| ML/Debug | `agents/ml/debug/` | Training failure diagnosis |
| Notebook Formatter | `agents/notebook_formatter/` | Final notebook assembly and polish |
| Reproducibility | `agents/reproducibility/` | Environment, seeds, clean run verification |
| Proposal | `agents/proposal/` | Proposal drafting and iteration |
| Mentor Comms | `agents/mentor_comms/` | Outreach email drafting and tracking |
| Resource Manager | `agents/resource_manager/` | Colab/Kaggle budget, checkpointing |
| Timeline | `agents/timeline/` | Weekly priority review, deadline tracking |

## Key Dates (Update As They Change)
- GSoC 2026 org announcements: **February 19, 2026** ← YOU ARE HERE
- Test task release: Expected shortly after announcements
- Proposal submission deadline: Check official GSoC site
- ML4SCI mentor cluster system: Three independent clusters, apply to each separately

## Cross-Cluster Rules
- Never let proposals contradict each other on background claims or timeline estimates
- Run `agents/proposal/CLAUDE.md` consistency checker before final submission
- Each cluster is evaluated independently — treat them as parallel tracks, not ranked choices

## Hard Constraints
- All file writes must go through the state schema defined in `state/CLAUDE.md`
- No experiment results, mentor notes, or proposal content lives outside `state/`
- Log every session — continuity depends on it
