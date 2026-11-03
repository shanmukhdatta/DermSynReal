# Classifier training — 18 regimes across six architectures

**Six-class checkpoint order:** Acne, Fungal_infection, Hyper_Pigmentation, Normal_Skin, Skin_cancer, Vitiligo. Never resplit a processed Kaggle dataset per architecture.

**Three checkpoint regimes:** `real_only` uses frozen real train; `synthetic_only` uses frozen synthetic train; `mixed` combines **train-only** partitions of both domains. Best weights must be selected on the model's declared validation protocol; evaluation on frozen real/synthetic test is separate. Do not assume all 18 models had identical validation-domain selection or hyperparameters without their original run configs.

| Architecture | Real-only code | Synthetic-only + mixed code |
|---|---|---|
| ResNet-50 | [Real](../notebooks/Training/FinalRuns/01_ResNet50_Real_FULL.ipynb) | [Synthetic/Mixed](../notebooks/Training/FinalRuns/01_ResNet50_Synthetic_Mixed_FULL.ipynb) |
| ConvNeXt V2 Tiny | [Real](../notebooks/Training/FinalRuns/02_ConvNeXtV2_Tiny_Real_FULL.ipynb) | [Synthetic/Mixed](../notebooks/Training/FinalRuns/02_ConvNeXtV2_Tiny_Synthetic_Mixed_FULL.ipynb) |
| DINOv2 ViT-B/14 | [Real](../notebooks/Training/FinalRuns/03_DINOv2_ViTB14_Real_FULL.ipynb) | [Synthetic/Mixed](../notebooks/Training/FinalRuns/03_DINOv2_ViTB14_Synthetic_Mixed_FULL.ipynb) |
| VMamba Tiny S2L5 | [Real](../notebooks/Training/FinalRuns/04_VMamba_Tiny_S2L5_Real_FULL.ipynb) | [Synthetic/Mixed](../notebooks/Training/FinalRuns/04_VMamba_Tiny_S2L5_Synthetic_Mixed_FULL.ipynb) |
| PanDerm Base | [Real](../notebooks/Training/FinalRuns/05_PanDerm_Base_Real_FULL.ipynb) | [Synthetic/Mixed](../notebooks/Training/FinalRuns/05_PanDerm_Base_Synthetic_Mixed_FULL.ipynb) |
| EfficientNet-B0 | [Provided training — inspect experiment flag](../notebooks/Training/FinalRuns/06_EfficientNetB0_Provided_Training.ipynb) | [Synthetic/Mixed](../notebooks/Training/FinalRuns/06_EfficientNetB0_Synthetic_Mixed_FULL.ipynb) |

### Actual steps to report

1. Freeze dataset versions, class index, group manifests, seeds and input transforms. Separate augmentation strictly from evaluation.
2. Instantiate genuine architecture with pretrained weights, replace/fit six-class head, check state dict/model origin, forward pass and dependencies. Official VMamba includes selective-scan/CUDA environment dependencies.
3. Use architecture-specific staged head-only → later-stage → optional fine-tuning according to final notebook; validation-only best checkpoint/early stopping.
4. Export private checkpoint, config/transform SHA, training history, optimizer stage metrics, run logs and **per-image probabilities**.
5. Evaluate each of the 18 saved checkpoints against **both** fixed test domains using [EVALUATION.md](EVALUATION.md).

**Evidence:** 18 trained checkpoint configurations are **reported** by 36 cross-domain metric records; clean final source notebooks exist. GitHub does **not** include binary weights or executed cell outputs. Earlier `notebooks/Training/01_*`–`06_*` files are SMOKE/FULL development alternatives, not necessarily the latest run. Different backbone metrics are **not independent seed replications**.

| Missing per-run fields | Actual recorded value |
|---|---|
| Validation metrics, learning rates/steps, augmentation, batch sizes | TBD — retrieve 18 Kaggle logs |
| Checkpoint SHA, preprocessing version, Kaggle version URLs | TBD |
| Repeated random seeds on matched interventions | TBD |
| Full per-image original predictions for both domains | TBD |
