# GSoC Agent System — Quick Reference & Setup Guide

---

## Download & Setup

### Step 1: Download
Click the `gsoc-agent-system.zip` download link in the Claude.ai chat.

### Step 2: Extract
```bash
unzip gsoc-agent-system.zip
mv gsoc-agent-system ~/gsoc-agent-system
cd ~/gsoc-agent-system
```

### Step 3: Install Claude Code
```bash
npm install -g @anthropic/claude-code
```
Requires Node.js 18+.

### Step 4: Authenticate
```bash
claude auth login
```

### Step 5: Run
```bash
cd ~/gsoc-agent-system
claude
```
That's it. You're now talking to the dispatcher. Describe what you want in plain language.

---

## How to Use

Always run from the project root. You never need to cd into agent directories.

```bash
cd ~/gsoc-agent-system
claude
```

Then just describe what you want:

```
"What should I work on today?"
"Prepare me for the GENIE test task"
"The SYMBA test task just arrived"
"Solve the DEEPLENSE test task"
"Write the GENIE proposal"
"Draft an email to the GENIE mentor"
"Find a good PR to make for DEEPLENSE"
"Check if my GENIE notebook is reproducible"
"What's my status across all tracks?"
```

The dispatcher will:
1. Read current state to understand what's already done
2. Show you a plan of which agents it will run and why
3. Run them in the right order, passing outputs between them
4. Pause at key decisions (architecture choice, proposal review, mentor emails)
5. Give you a summary of what was produced

---

## What Gets Triggered by What

| You say | Agents that run |
|---------|----------------|
| "what should I do" / "status" | reads state, answers directly |
| "plan my week" | timeline |
| "prepare for [cluster]" | repo_intel → literature → physics_context → codebase |
| "test task arrived for [cluster]" | research → physics_context → literature → resource_manager → test_task |
| "solve the [cluster] task" | ml/data → ml/architecture → [pause] → ml/experiment → ml/eval → notebook_formatter → reproducibility |
| "write proposal for [cluster]" | literature → proposal → [pause] → proposal (iterate) |
| "email mentor for [cluster]" | research → mentor_comms → [pause for approval] |
| "find contribution for [cluster]" | codebase → contribution |
| "check reproducibility" | reproducibility |
| "urgent / deadline" | timeline first, then relevant workflow |

---

## Key State Files (for reference)
| File | What it tracks |
|------|---------------|
| `state/master.json` | Status of all 5 tracks — the source of truth |
| `state/clusters/<c>.json` | Per-cluster details, baselines, test task status |
| `state/tasks/<c>/task_spec.md` | Raw test task text (paste here when received) |
| `state/experiments/<c>/summary.md` | All experiment results for a cluster |
| `state/proposals/<c>/v<n>.md` | Proposal drafts |
| `logs/` | Every session's log — continuity across sessions |

---

## Tips
- **Git:** `git init && git add . && git commit -m "init"` in the project root. Commit after sessions.
- **Context limits:** If Claude Code hits context limits mid-session, start a new session from root — it re-reads all state from JSON files.
- **Colab/Kaggle:** The ML agents plan locally. Run actual training in Colab, then paste results back and ask Claude to update the experiment JSONs.
- **Parallel tracks:** Open two terminal windows both running from the root — they share state files.
