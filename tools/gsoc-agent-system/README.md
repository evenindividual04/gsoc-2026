# GSoC Agent System

A multi-agent orchestration system built to run the GSoC 2026 application process end-to-end — researching organizations, analyzing codebases, doing literature review, and drafting proposals.

---

## What it is

This is a real artifact built and used by Anmol Sen for his own GSoC 2026 applications. It is a tree of CLAUDE.md instruction files that together form a coordinator-dispatched multi-agent system running inside Claude Code. The system drove the research and proposal work behind the SYMBA (ML4SCI Titans) and ATLAS/CERN-HSF applications visible elsewhere in this portfolio.

---

## Agent roster

The system has 17 specialized agents, each living under `agents/<name>/CLAUDE.md`:

| Agent | Directory | Purpose |
|-------|-----------|---------|
| Research | `agents/research/` | Organization intel, project page scraping, announcements |
| Repo Intel | `agents/repo_intel/` | Past accepted student pattern analysis |
| Codebase | `agents/codebase/` | Repository architecture mapping and tech stack analysis |
| Contribution | `agents/contribution/` | Good-first-issue discovery and PR planning |
| Literature | `agents/literature/` | Paper search, baseline extraction, feeding other agents |
| Physics Context | `agents/physics_context/` | Domain physics knowledge per cluster |
| Test Task | `agents/test_task/` | Test task analysis and time budgeting |
| ML / Experiment | `agents/ml/experiment/` | Experiment orchestration |
| ML / Architecture | `agents/ml/architecture/` | Architecture search and proposals |
| ML / Data | `agents/ml/data/` | Data pipelines and preprocessing |
| ML / Eval | `agents/ml/eval/` | Evaluation, benchmarking, metric tracking |
| ML / Debug | `agents/ml/debug/` | Training failure diagnosis |
| Notebook Formatter | `agents/notebook_formatter/` | Final notebook assembly and polish |
| Reproducibility | `agents/reproducibility/` | Environment, seed, and clean-run verification |
| Proposal | `agents/proposal/` | Proposal drafting and consistency checking across tracks |
| Mentor Comms | `agents/mentor_comms/` | Outreach email drafting and interaction tracking |
| Resource Manager | `agents/resource_manager/` | Colab/Kaggle compute budget and checkpointing |
| Timeline | `agents/timeline/` | Weekly priority review and deadline tracking |

---

## How dispatch works

The root coordinator (`docs/system_overview.md`) is the single entry point. Every session starts there: it reads `state/master.json` to know the current status of every application track, then matches the user's plain-language request against named workflows defined in `dispatch/workflows.md`.

Workflows are ordered agent chains with explicit pause points:

- `prepare_cluster` — chains `repo_intel → literature → physics_context → codebase`, skipping any stage whose output already exists in `state/`
- `solve_test_task` — chains the five ML sub-agents (`ml/data → ml/architecture → [pause] → ml/experiment → ml/eval → notebook_formatter → reproducibility`); the architecture pause requires human confirmation before training starts
- `write_proposal` — `literature → proposal → [pause] → proposal` (iterate)
- `contact_mentor` — always pauses before any email is sent; nothing is auto-sent
- `full_sprint` — chains all of the above for a single cluster from zero to submission-ready

All agent outputs are persisted to `state/` (cluster JSONs, experiment summaries, proposal drafts, logs) so each session picks up exactly where the last one left off.

---

## How to run

This is a CLAUDE.md-based system; it runs entirely inside Claude Code.

```bash
# 1. Install Claude Code (requires Node 18+)
npm install -g @anthropic/claude-code

# 2. Authenticate
claude auth login

# 3. Start from the system root
cd /path/to/gsoc-agent-system
claude
```

Once the session starts, talk to the dispatcher in plain language:

```
"What should I work on today?"
"Prepare me for the SYMBA test task"
"The DEEPLENSE test task just arrived"
"Solve the GENIE task"
"Write the CERN proposal"
"Draft an email to the SYMBA mentor"
"Check if my GENIE notebook is reproducible"
"What is my status across all tracks?"
```

The dispatcher reads current state, shows you which agents it will run and why, runs them in the correct order, pauses at decision points, and summarizes what was produced.

**Important:** always run from the project root, never from inside an agent directory. State is stored in `state/` and logs in `logs/`; both must be accessible from the working directory.

---

## State layout

| File / Directory | What it tracks |
|------------------|---------------|
| `state/master.json` | Status of all application tracks — single source of truth |
| `state/clusters/<c>.json` | Per-cluster details, baselines, test task status |
| `state/tasks/<c>/task_spec.md` | Raw test task text (paste here when received) |
| `state/experiments/<c>/summary.md` | All experiment results for a cluster |
| `state/proposals/<c>/v<n>.md` | Proposal drafts |
| `state/mentors/` | Per-mentor profiles and interaction history |
| `logs/` | One log file per session — provides continuity across context resets |

---

## Status

Built and actively used by the applicant during GSoC 2026 preparation; the system is a candidate for standalone release as a general-purpose GSoC application framework (a "Phase 2" deep track in this portfolio).
