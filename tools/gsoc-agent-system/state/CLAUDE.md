# State Layer — Schema & Read/Write Conventions

Every agent reads and writes state through this layer. Follow the schemas exactly. Do not add fields not defined here without updating this file first.

---

## master.json — Single Source of Truth

This file is read at the start of every session and updated at the end. It gives a full picture of where every track stands.

### Schema
```json
{
  "last_updated": "YYYY-MM-DD",
  "last_agent": "agent-name",
  "gsoc_year": 2026,
  "applicant": "Anmol",
  "tracks": {
    "genie": {
      "status": "one of: not_started | researching | test_task_received | test_task_in_progress | test_task_submitted | proposal_drafting | proposal_submitted | accepted | rejected",
      "health": "one of: green | yellow | red",
      "health_reason": "brief reason if yellow/red",
      "test_task_received": false,
      "test_task_submitted": false,
      "proposal_submitted": false,
      "mentor_contacted": false,
      "contribution_made": false,
      "next_action": "what needs to happen next",
      "blockers": []
    },
    "symba": { "...same schema..." },
    "deeplense": { "...same schema..." },
    "cern": { "...same schema..." },
    "esoc_sktime": { "...same schema..." }
  },
  "deadlines": {
    "proposal_deadline": "YYYY-MM-DD",
    "test_task_deadline_genie": null,
    "test_task_deadline_symba": null,
    "test_task_deadline_deeplense": null
  },
  "flags": {
    "cross_cluster_consistency_checked": false,
    "reproducibility_verified": false
  }
}
```

### Read Rule
Always read master.json before any work. Never assume track status from memory.

### Write Rule
Update master.json at session end even if nothing changed — update `last_updated` and `last_agent`.

---

## state/clusters/<cluster>.json

One file per cluster: `genie.json`, `symba.json`, `deeplense.json`, `cern.json`, `esoc_sktime.json`

### Schema
```json
{
  "cluster_id": "genie",
  "org": "ML4SCI",
  "project_title": "Deep Graph Anomaly Detection",
  "repo_url": "",
  "project_page_url": "",
  "mentors": ["mentor_id_1", "mentor_id_2"],
  "tech_stack": ["PyTorch Geometric", "Python", "..."],
  "key_papers": [
    {"title": "", "url": "", "notes": "what we extracted from it"}
  ],
  "test_task": {
    "received": false,
    "spec_file": null,
    "deadline": null,
    "status": "not_started",
    "submission_file": null,
    "notes": ""
  },
  "baselines": [
    {"name": "baseline name", "metric": "ROC-AUC", "value": null, "source": "paper/repo"}
  ],
  "our_best_result": {
    "metric": "",
    "value": null,
    "experiment_id": "",
    "notes": ""
  },
  "differentiators": ["things we're doing that past students didn't"],
  "repo_intel_summary": "brief summary from repo_intel agent",
  "proposal_version": "v0",
  "notes": ""
}
```

---

## state/mentors/<mentor_id>.json

One file per mentor. `mentor_id` is lowercase-hyphenated name e.g. `john-doe.json`

### Schema
```json
{
  "mentor_id": "john-doe",
  "name": "John Doe",
  "clusters": ["genie"],
  "institution": "",
  "email": "",
  "github": "",
  "publications": [
    {"title": "", "url": "", "relevance": "why this matters for our proposal"}
  ],
  "past_gsoc_behavior": {
    "years_mentored": [],
    "typical_test_task_style": "",
    "known_preferences": [],
    "notes": ""
  },
  "outreach": {
    "contacted": false,
    "date": null,
    "medium": "email",
    "our_message_summary": "",
    "their_response_summary": "",
    "followup_needed": false,
    "followup_date": null
  },
  "inferred_priorities": ["what this mentor seems to care about based on their work"]
}
```

---

## state/experiments/<cluster>/<experiment_id>.json

`experiment_id` format: `YYYYMMDD-<cluster>-<short-description>` e.g. `20260301-genie-baseline-gcn`

### Schema
```json
{
  "experiment_id": "20260301-genie-baseline-gcn",
  "cluster": "genie",
  "date": "YYYY-MM-DD",
  "hypothesis": "what we were testing",
  "architecture": {
    "name": "",
    "description": "",
    "key_choices": []
  },
  "dataset": {
    "name": "",
    "split": {"train": 0, "val": 0, "test": 0},
    "preprocessing": []
  },
  "hyperparameters": {},
  "results": {
    "primary_metric": "",
    "primary_value": null,
    "secondary_metrics": {},
    "training_time_mins": null,
    "epochs": null
  },
  "vs_baseline": {
    "baseline_value": null,
    "delta": null,
    "better": null
  },
  "environment": {
    "python_version": "",
    "key_packages": {},
    "hardware": "",
    "seed": null
  },
  "notebook_path": "",
  "notes": "",
  "next_experiment": ""
}
```

---

## state/proposals/<cluster>/

Each cluster has a directory. Files inside:
- `v<n>.md` — proposal drafts (v1.md, v2.md etc.)
- `feedback.json` — feedback log per version

### feedback.json Schema
```json
{
  "cluster": "genie",
  "versions": [
    {
      "version": "v1",
      "date": "YYYY-MM-DD",
      "reviewer": "mock-mentor | self | actual-mentor",
      "score": null,
      "strengths": [],
      "weaknesses": [],
      "action_items": []
    }
  ]
}
```

---

## state/contributions/contributions.json

### Schema
```json
{
  "contributions": [
    {
      "id": "short-id",
      "cluster": "genie",
      "repo": "org/repo",
      "type": "bug-fix | feature | docs | test | refactor",
      "title": "",
      "pr_url": "",
      "status": "drafting | submitted | review | merged | closed",
      "date_submitted": null,
      "date_merged": null,
      "significance": "low | medium | high",
      "notes": ""
    }
  ]
}
```

---

## state/repo_intel/<cluster>/

One directory per cluster. Files:
- `accepted_students.json` — past GSoC accepted student repos
- `current_applicants.json` — public repos of current applicants
- `pattern_analysis.md` — patterns extracted by repo_intel agent

### accepted_students.json Schema
```json
{
  "cluster": "genie",
  "entries": [
    {
      "year": 2024,
      "student": "username or name",
      "repo_url": "",
      "proposal_url": "",
      "approach_summary": "",
      "architecture_used": "",
      "evaluation_metrics": [],
      "baseline_used": "",
      "notebook_quality": "low | medium | high",
      "differentiators": [],
      "weaknesses": [],
      "what_to_replicate": [],
      "what_to_avoid": []
    }
  ]
}
```

---

## state/tasks/<cluster>/

One directory per cluster. Files:
- `task_spec.md` — raw test task description (paste as-is when received)
- `task_analysis.md` — broken down requirements, edge cases, evaluation criteria
- `submission_checklist.md` — pre-submission verification list

---

## Log Format — logs/

Every session writes one log file: `logs/YYYY-MM-DD-<agent>-<description>.md`

### Template
```markdown
# Session Log — <Agent Name>
**Date:** YYYY-MM-DD  
**Agent:** <agent-name>  
**Cluster(s):** <which clusters were touched>  
**Duration:** <approximate>

## What Was Done
- bullet points of concrete actions taken

## State Changes
- List of files modified in state/
- What changed and why

## Results / Outputs
- Any notable results, files created, decisions made

## Blockers
- Anything blocking progress

## Next Actions
- What the next session should start with
- Which agent should run next
```

---

## General Rules for All Agents

1. **Read before write** — always read the current state of a file before updating it
2. **Atomic updates** — update all related files in one session, not spread across multiple
3. **No orphaned data** — if you create an experiment, link it from the cluster file; if you contact a mentor, update both the mentor file and master.json
4. **Dates always ISO format** — YYYY-MM-DD, no exceptions
5. **Never delete state** — mark things as superseded or archived rather than deleting
6. **Experiment IDs are permanent** — once created, never rename an experiment file
