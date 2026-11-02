# Model training — final-run notebook handoff

Six architectures were evaluated under real-only, synthetic-only and mixed training configurations. The files here preserve the final or provided Kaggle notebook implementations **without executed cell outputs**; original large checkpoint weights remain in Kaggle artifacts, not Git.

| Architecture | Real training notebook | Synthetic-only + mixed training notebook |
|---|---|---|
| ResNet-50 | [real](01_ResNet50_Real_FULL.ipynb) | [synthetic/mixed](01_ResNet50_Synthetic_Mixed_FULL.ipynb) |
| ConvNeXt V2 Tiny | [real](02_ConvNeXtV2_Tiny_Real_FULL.ipynb) | [synthetic/mixed](02_ConvNeXtV2_Tiny_Synthetic_Mixed_FULL.ipynb) |
| DINOv2 ViT-B/14 | [real](03_DINOv2_ViTB14_Real_FULL.ipynb) | [synthetic/mixed](03_DINOv2_ViTB14_Synthetic_Mixed_FULL.ipynb) |
| VMamba Tiny S2L5 | [real](04_VMamba_Tiny_S2L5_Real_FULL.ipynb) | [synthetic/mixed](04_VMamba_Tiny_S2L5_Synthetic_Mixed_FULL.ipynb) |
| PanDerm Base | [real](05_PanDerm_Base_Real_FULL.ipynb) | [synthetic/mixed](05_PanDerm_Base_Synthetic_Mixed_FULL.ipynb) |
| EfficientNet-B0 | [provided training notebook](06_EfficientNetB0_Provided_Training.ipynb) | [synthetic/mixed](06_EfficientNetB0_Synthetic_Mixed_FULL.ipynb) |

**Interpretation of "provided":** that file is preserved from the uploaded notebook and should be checked for its experiment flag before use; do not infer a run type from its filename alone.

Do not equate a `SMOKE` result with a `FULL` research checkpoint. Check every input split, class mapping, seed, checkpoint metadata and environment. This is a code handoff, **not a recommendation to retrain** the 18 saved checkpoints.

Cross-domain inference notebooks are in [`notebooks/Inference/CrossDomain/`](../../Inference/CrossDomain/) and aggregate metrics are in [the results folder](../../../reports/experiments/2026-11-cross-domain/).
