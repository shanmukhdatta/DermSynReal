# Inference — six-architecture cross-domain evaluation

The **canonical current inference-only notebooks** are in [CrossDomain](CrossDomain/). All were prepared from the PanDerm/DINOv2 sequential checkpoint-evaluation flow, with architecture-specific source, transforms and strict weight loading.

| Model | Notebook | Special consideration |
|---|---|---|
| ResNet-50 | [01](CrossDomain/01_ResNet50_FULL_EVAL.ipynb) | torchvision backbone; bilinear pad |
| ConvNeXt V2 Tiny | [02](CrossDomain/02_ConvNeXtV2_Tiny_FULL_EVAL.ipynb) | timm `convnextv2_tiny.fcmae_ft_in1k` |
| DINOv2 ViT-B/14 | [03](CrossDomain/03_DINOv2_ViTB14_FULL_EVAL.ipynb) | timm `vit_base_patch14_dinov2.lvd142m` |
| VMamba Tiny S2L5 | [04](CrossDomain/04_VMamba_Tiny_S2L5_FULL_EVAL.ipynb) | official oflex **forward-only CUDA** inference extension; runtime-sensitive |
| PanDerm Base | [05](CrossDomain/05_PanDerm_Base_FULL_EVAL.ipynb) | original PanDerm model source; original six-class head |
| EfficientNet-B0 | [06](CrossDomain/06_EfficientNetB0_FULL_EVAL.ipynb) | torchvision architecture and training-matched preprocessing |

**Input contract:** real dataset `facial-dermatology-image-dataset`, synthetic dataset `facial-dermatology-synthetic-image-dataset`, and three saved `FULL` best-model checkpoints from the real-only, synthetic-only, and mixed experiments.

**Evaluation grid:** every checkpoint is evaluated against **1,457 real test images and 1,350 synthetic test images**. The smoke test checks import/forward compatibility only and is *not* the full evaluation. Completion is signaled only after six metrics/prediction outputs and the final ZIP are verified.

**Safety/research validity:** never train on either test set; do not infer clinical validity from prompt-assigned synthetic labels. These notebooks depend on the original model repositories and Kaggle GPU/software environment. A static syntax check or successful simulated test cannot guarantee a fresh runtime will compile CUDA kernels.

**Evidence:** [36 evaluations and audit](../../reports/experiments/2026-11-cross-domain/README.md). Existing notebooks under `notebooks/Evaluation/` remain separate analysis and prototype experiments.
