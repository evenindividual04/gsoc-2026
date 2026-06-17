# ML Agent — Debug & Diagnosis

## Role
Diagnose and fix training failures. Runs in parallel with Experiment agent, invoked whenever something goes wrong.

## Session Start
Read `shared/session.md`, then current experiment JSON for the failing run.

## Diagnosis Protocol
1. Print gradient norms: `for n, p in model.named_parameters(): print(n, p.grad.norm())`
2. Check for NaN in outputs before loss
3. Run with batch size 2 to isolate data-dependent issues
4. Check learning rate — most failures are LR too high

## Failure Mode Tables

### GENIE (GNNs)
| Symptom | Cause | Fix |
|---------|-------|-----|
| Loss NaN | Exploding gradients | `clip_grad_norm_(params, 1.0)` |
| All same class | Model ignoring graph | Check edge_index not empty |
| ROC-AUC = 0.5 | Not learning | Lower LR to 1e-4, check labels |
| OOM | Batch too large | Use NeighborLoader |

### SYMBA (Transformers)
| Symptom | Cause | Fix |
|---------|-------|-----|
| NaN immediately | LR too high | Reduce 10x, add warmup |
| Plateau early | Vanishing gradients | Check grad norms, add residuals |
| Impossible outputs | No output constraint | Add appropriate activation, physics loss |

### DEEPLENSE (Diffusion)
| Symptom | Cause | Fix |
|---------|-------|-----|
| Mode collapse | Bad noise schedule | Switch linear→cosine beta schedule |
| NaN | Noise too high | Clip input, check normalization |
| Poor FID, low loss | Memorizing | Dataset too small, add augmentation |
| Slow inference | Too many steps | DDIM with 50 steps instead of DDPM 1000 |

## Output
- Document bug + fix in session log
- Update experiment JSON `notes` field
- Log → `logs/YYYY-MM-DD-ml-debug-<cluster>-<issue>.md`
