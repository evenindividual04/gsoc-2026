# Resource Manager Reference

## Platform Profiles

| Platform | GPU | VRAM | Session Limit | Weekly Budget | Best For |
|----------|-----|------|--------------|--------------|---------|
| Colab Free | T4/V100 | 16GB | 12hr active, 3hr idle | Unlimited | GENIE, SYMBA baseline |
| Colab Pro | A100 | 40GB | 24hr | Unlimited (~$10/mo) | DEEPLENSE diffusion |
| Kaggle Free | P100/T4 | 16GB | 12hr | 30 GPU hrs/week | Hyperparameter search |

## Estimated Compute Per Experiment

| Cluster | Model | Est. Hours | Recommended Platform |
|---------|-------|-----------|---------------------|
| GENIE | GCN/GAT | 1-3 | Colab Free / Kaggle |
| GENIE | Hyperparam search | 3-8 | Kaggle |
| SYMBA | Transformer baseline | 2-4 | Colab Free |
| SYMBA | Titans | 4-10 | Kaggle / Colab Pro |
| DEEPLENSE | DDPM | 6-15 | Colab Pro / Kaggle |
| DEEPLENSE | Flow matching | 8-20 | Colab Pro required |

## Checkpointing Template
```python
import os
CKPT_DIR = "/content/drive/MyDrive/gsoc_checkpoints/<cluster>/<exp_id>/"
os.makedirs(CKPT_DIR, exist_ok=True)

if epoch % SAVE_EVERY == 0:
    torch.save({'epoch': epoch, 'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'val_metric': val_metric}, f"{CKPT_DIR}/ckpt_{epoch}.pt")
if val_metric > best_metric:
    best_metric = val_metric
    torch.save(model.state_dict(), f"{CKPT_DIR}/best_model.pt")
```

## Resume From Checkpoint
```python
ckpt = torch.load(f"{CKPT_DIR}/ckpt_{last_epoch}.pt")
model.load_state_dict(ckpt['model_state_dict'])
optimizer.load_state_dict(ckpt['optimizer_state_dict'])
start_epoch = ckpt['epoch'] + 1
```

## Colab Keepalive (paste in browser console)
```javascript
function keep() { document.querySelector("#top-toolbar > colab-connect-button")
  .shadowRoot.querySelector("#connect").click(); setTimeout(keep, 60000); }
keep();
```

## Upgrade Signal
Upgrade to Colab Pro if: DEEPLENSE diffusion sessions keep timing out, or Kaggle 30hr/week budget is exhausted mid-experiment.
