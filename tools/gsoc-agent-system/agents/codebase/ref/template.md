# Codebase Analysis Output Template

Copy structure to `state/clusters/<cluster>_codebase.md`:

```markdown
# Codebase Analysis — <Cluster> — <Date>

## Repo Structure
[What each top-level directory does, where model/data/training/test code lives]

## Tech Stack
[Python version, training framework, data formats, custom utilities]

## Entry Points
[Main training script + args, how to run inference, how to add a new model]

## Conventions
[Naming conventions, docstring format, test structure, PR patterns from recent merges]

## Good First Issues
1. Issue #N: <title> — <why good for us, ease + mentor visibility>
2. ...

## Recommended First Contribution
[Specific issue and rationale]
```

## What to Look For Per Section

**Structure:** `ls` top-level, read README, look for `models/`, `data/`, `train.py`, `tests/`

**Conventions:** Read 2-3 recent merged PRs, look at existing model files for naming patterns

**Good First Issues:** Filter by `good-first-issue` or `help-wanted` labels. Rank by: (1) you can solve it, (2) mentor will notice it (core functionality > docs > tests)
