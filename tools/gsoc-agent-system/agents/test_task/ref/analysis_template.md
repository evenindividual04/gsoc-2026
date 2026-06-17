# Task Analysis Template

Copy to `state/tasks/<cluster>/task_analysis.md` when a test task arrives.

```markdown
# Task Analysis — <Cluster>
**Received:** YYYY-MM-DD
**Deadline:** YYYY-MM-DD
**Days Remaining:** N

## What They're Actually Asking
Plain language summary.

## Required Deliverables
Exact list.

## Implied Evaluation Criteria
What will mentors look at?

## Dataset
- Location / access method
- Format, size, known quirks

## Suggested Approach
- Architectures to try (see ml/architecture agent)
- Baseline to implement first
- Experiment order

## Time Budget
- Day 1: Data exploration + baseline
- Day 2: Main approach
- Day 3: Ablations + writeup
- Day N-1: Polish notebook
- Day N: Submit

## Subagents to Invoke
- ml/data: [preprocessing needed]
- ml/architecture: [what to design]
- ml/experiment: [what to run]
- ml/eval: [metrics to compute]
```
