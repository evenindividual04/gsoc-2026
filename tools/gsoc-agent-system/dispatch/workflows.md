# Dispatch Workflows

## WORKFLOW: status_check
**Triggers:** "status", "what should I do", "what's next", "where am I", "summarize"
**Action:** Answer directly from state — no agents needed.

## WORKFLOW: weekly_planning
**Triggers:** "plan my week", "what to work on", "prioritize", "what's urgent"
**Agents:** `timeline`

## WORKFLOW: prepare_cluster
**Triggers:** "prepare for [cluster]", "get ready for [cluster]", "research [cluster]"
**Agents (skip if output already exists):**
1. `repo_intel` — skip if `state/repo_intel/<cluster>/pattern_analysis.md` exists
2. `literature` — skip if `state/clusters/literature_<cluster>.json` has 3+ papers
3. `physics_context` — skip if `state/tasks/<cluster>/physics_context.md` exists
4. `codebase` — skip if `state/clusters/<cluster>_codebase.md` exists

## WORKFLOW: test_task_received
**Triggers:** "test task arrived", "task is out", "I got the task for [cluster]"
**Agents:**
1. `research` — save spec to `state/tasks/<cluster>/task_spec.md`, update master.json
2. `physics_context` — if not already done
3. `literature` — if not already done
4. `resource_manager` — check compute ready
5. `test_task` — task analysis + time budget
**Pause:** Confirm approach before starting ML pipeline.

## WORKFLOW: solve_test_task
**Triggers:** "solve the task", "start coding", "begin [cluster] task"
**Requires:** `test_task_received == true` for cluster
1. `ml/data`
2. `ml/architecture`
3. **PAUSE** — show architecture proposals, get Anmol's confirmation
4. `resource_manager`
5. `ml/experiment` (+ `ml/debug` inline if needed)
6. `ml/eval`
7. `notebook_formatter`
8. `reproducibility`

## WORKFLOW: write_proposal
**Triggers:** "write proposal", "draft proposal for [cluster]"
**Requires:** `test_task_submitted == true` (warn if not)
1. `literature` — if not done
2. `proposal` — draft v1
3. **PAUSE** — Anmol reviews
4. `proposal` — iterate

## WORKFLOW: contact_mentor
**Triggers:** "email mentor", "contact mentor for [cluster]", "draft mentor email"
1. `research` — if mentor file empty
2. `mentor_comms` — draft email
3. **PAUSE — always. Never auto-send.**

## WORKFLOW: find_contribution
**Triggers:** "find contribution", "good first issue", "what PR should I make"
1. `codebase` — if not done
2. `contribution`

## WORKFLOW: check_reproducibility
**Triggers:** "check reproducibility", "verify submission", "pre-submit check"
1. `reproducibility`

## WORKFLOW: full_sprint
**Triggers:** "full sprint for [cluster]", "do everything for [cluster]"
**Action:** Chain prepare_cluster → test_task_received → solve_test_task → write_proposal. Pauses at each decision point.

## WORKFLOW: update_state
**Triggers:** "I submitted", "mark [x] done", "deadline is [date]", "update state"
**Action:** Update master.json and cluster JSONs directly — no agents needed.

---

## Intent Extraction

**Cluster from message:**
- "genie" / "graph anomaly" / "graph detection" → genie
- "symba" / "amplitude" / "squared amplitude" / "feynman" → symba
- "deeplense" / "lensing" / "gravitational" / "diffusion lensing" → deeplense
- "cern" / "cern-hsf" / "hsf" → cern
- "sktime" / "esoc" / "time series" → esoc_sktime
- Ambiguous + one active test task → use that cluster
- Ambiguous + unclear → ask once

**Urgency:** "urgent" / "deadline" / "asap" / "today" / "due" → run `timeline` first

**Scope:** "quick/just/only" → minimal chain | "full/complete/everything" → maximal | default → standard
