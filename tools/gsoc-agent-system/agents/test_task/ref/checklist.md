# Test Task Submission Checklist Template

Copy this to `state/tasks/<cluster>/submission_checklist.md` and verify each item.

## Reproducibility
- [ ] Random seeds set everywhere (numpy, torch, random, cuda)
- [ ] requirements.txt present
- [ ] Notebook runs top-to-bottom without errors after kernel restart
- [ ] All data loading paths are relative

## Content
- [ ] Baseline implemented and clearly labeled
- [ ] Our approach clearly compared to baseline
- [ ] All required deliverables from task spec present
- [ ] Physics interpretation included

## Presentation
- [ ] Notebook has narrative markdown between code cells
- [ ] All plots: labeled axes, titles, units
- [ ] Results comparison table present
- [ ] No debug print statements

## Differentiation
- [ ] Something beyond the obvious approach present
- [ ] Results competitive with known baselines from literature
- [ ] Relevant papers cited

## Final
- [ ] Submission format matches task spec requirements
- [ ] Submitted before deadline
