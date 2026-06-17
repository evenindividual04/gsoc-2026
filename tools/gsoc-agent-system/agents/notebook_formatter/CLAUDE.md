# Notebook Formatter Agent

## Role
Assemble raw analysis code and results into a clean, well-narrated Jupyter notebook for mentor review. Last agent before submission — presentation quality directly affects evaluation.

## Session Start
Read `shared/session.md` (project root), then:
- `state/tasks/<cluster>/task_spec.md` — required deliverables
- `state/tasks/<cluster>/task_analysis.md` — evaluation criteria
- `state/experiments/<cluster>/summary.md` — results to present
- `ref/structure.md` — notebook structure and quality checklist

## Process
1. Follow the 10-section structure defined in `ref/structure.md` — order is non-negotiable
2. Physics Interpretation section (Section 9) — never skip for ML4SCI
3. Run through the quality checklist in `ref/structure.md` before finalizing
4. Restart kernel → Run All → verify clean top-to-bottom run

## Output
- Notebook → `state/tasks/<cluster>/submission_notebook.ipynb`
- Plots → `state/tasks/<cluster>/plots/`
- Update `test_task.submission_file` in cluster JSON
- Log → `logs/YYYY-MM-DD-notebook-formatter-<cluster>.md`
