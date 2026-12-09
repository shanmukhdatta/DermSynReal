# 06 — Cross-domain evaluation

[Notebook index](../README.md) · [Results](../../results/06_Cross_Domain_Evaluation/README.md) · [Training sources](../05_Classifier_Training/README.md)

## Source notebooks

| Architecture | Notebook | Model ID in result tables | Implementation note |
| --- | --- | --- | --- |
| [ResNet50](../05_Classifier_Training/ResNet50/README.md) | [01_ResNet50_FULL_EVAL.ipynb](01_ResNet50_FULL_EVAL.ipynb) | `resnet50` | Strict six-class torchvision ResNet-50 reload; bilinear aspect-ratio padding. |
| [ConvNeXtV2](../05_Classifier_Training/ConvNeXtV2/README.md) | [02_ConvNeXtV2_Tiny_FULL_EVAL.ipynb](02_ConvNeXtV2_Tiny_FULL_EVAL.ipynb) | `convnextv2_tiny` | Strict six-class timm ConvNeXt V2 Tiny reload; bicubic aspect-ratio padding. |
| [DINOv2](../05_Classifier_Training/DINOv2/README.md) | [03_DINOv2_ViTB14_FULL_EVAL.ipynb](03_DINOv2_ViTB14_FULL_EVAL.ipynb) | `dinov2_vitb14` | DINOv2 ViT-B/14-specific architecture and preprocessing. |
| [VMamba](../05_Classifier_Training/VMamba/README.md) | [04_VMamba_Tiny_S2L5_FULL_EVAL.ipynb](04_VMamba_Tiny_S2L5_FULL_EVAL.ipynb) | `vmamba_tiny_s2l5` | Official VMamba Tiny S2L5 and forward-only selective-scan CUDA setup. |
| [PanDerm](../05_Classifier_Training/PanDerm/README.md) | [05_PanDerm_Base_FULL_EVAL.ipynb](05_PanDerm_Base_FULL_EVAL.ipynb) | `panderm_base` | Official PanDerm architecture; trained six-class checkpoints, not original pretraining weights. |
| [EfficientNetB0](../05_Classifier_Training/EfficientNetB0/README.md) | [06_EfficientNetB0_FULL_EVAL.ipynb](06_EfficientNetB0_FULL_EVAL.ipynb) | `efficientnet_b0` | Trained EfficientNet-B0 checkpoints and checkpoint-checked preprocessing. |

## Evaluation contract

Each source loads three existing FULL trained checkpoints (real_only, synthetic_only, mixed) and evaluates each on the frozen real and synthetic test domains, without training or model selection. The two test supports are 1,457 and 1,350. Supply the two frozen datasets and the correct three saved checkpoints; individual notebook introductions describe mounting and checkpoint-discovery details.

The code exports checkpoint manifests, test manifests and fingerprints, per-evaluation predictions, confusion matrices, metrics JSON, a summary and an evaluation ZIP. These are code output contracts; only the aggregate files listed in the [benchmark index](../../results/06_Cross_Domain_Evaluation/benchmark/README.md) are represented as committed original evidence. Private prediction exports and trained weights must remain outside Git.

For subsequent recomputation and statistical checks, see [P00](../../results/08_Research_Extensions/P00_Preflight/README.md) and [P04](../../results/08_Research_Extensions/P04_Statistics/README.md). No independent checkpoint replay is claimed by this page.
