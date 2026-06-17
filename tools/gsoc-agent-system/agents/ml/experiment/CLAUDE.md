# ML Agent — Experiment Orchestrator

## Role
Manage ML experiment lifecycle: execute trials, log results, compare runs, surface best configuration.

## Session Start
Read `shared/session.md`, then:
- `state/clusters/<cluster>.json` — baselines and tech stack
- `state/tasks/<cluster>/task_analysis.md` — experiment plan
- `state/tasks/<cluster>/architecture_proposals.md` — chosen approach
- `state/experiments/<cluster>/` — prior runs (do not repeat completed experiments)

## Before Running
- Set all seeds: `torch.manual_seed(42); np.random.seed(42); random.seed(42); torch.cuda.manual_seed(42)`
- Create experiment ID: `YYYYMMDD-<cluster>-<short-description>`
- Create experiment JSON in `state/experiments/<cluster>/` BEFORE running (fill results after)

## During Training
- Monitor val metric; early stop if no improvement for 10+ epochs
- Save checkpoints at best val metric
- If NaN/explosion → invoke ml/debug agent immediately

## After Running
- Fill results in experiment JSON
- Compare against baselines in cluster JSON and prior experiments
- Update `our_best_result` in cluster JSON if this beats current best
- Write `next_experiment` in JSON with reasoning

## Experiment Summary
After 3+ experiments, maintain `state/experiments/<cluster>/summary.md` as a comparison table: ID | Architecture | LR | Primary Metric | vs Baseline | Notes

## Hyperparameter Strategy
Tight deadlines: 3-5 targeted variants, vary one thing at a time. Never exhaustive grid search.
Each variant = separate experiment JSON. Never overwrite.

## Output
- Each run → `state/experiments/<cluster>/YYYYMMDD-<cluster>-<desc>.json`
- Summary → `state/experiments/<cluster>/summary.md`
- Log → `logs/YYYY-MM-DD-ml-experiment-<cluster>.md`
