# 05 — Classifier training

[Notebook index](../README.md) · [Training evidence](../../results/05_Classifier_Training/README.md) · [Frozen data](../../data/README.md)

Twelve source notebooks implement six architectures across real_only, synthetic_only and mixed regimes. Each architecture has one real-only notebook and one independent synthetic/mixed notebook.

| Architecture | Real source | Synthetic/mixed source | Evidence |
| --- | --- | --- | --- |
| [ResNet50](ResNet50/README.md) | [Notebook](ResNet50/01_ResNet50_Real_FULL.ipynb) | [Notebook](ResNet50/01_ResNet50_Synthetic_Mixed_FULL.ipynb) | [Reports](../../results/05_Classifier_Training/ResNet50/README.md) |
| [ConvNeXtV2](ConvNeXtV2/README.md) | [Notebook](ConvNeXtV2/02_ConvNeXtV2_Tiny_Real_FULL.ipynb) | [Notebook](ConvNeXtV2/02_ConvNeXtV2_Tiny_Synthetic_Mixed_FULL.ipynb) | [Reports](../../results/05_Classifier_Training/ConvNeXtV2/README.md) |
| [DINOv2](DINOv2/README.md) | [Notebook](DINOv2/03_DINOv2_ViTB14_Real_FULL.ipynb) | [Notebook](DINOv2/03_DINOv2_ViTB14_Synthetic_Mixed_FULL.ipynb) | [Reports](../../results/05_Classifier_Training/DINOv2/README.md) |
| [VMamba](VMamba/README.md) | [Notebook](VMamba/04_VMamba_Tiny_S2L5_Real_FULL.ipynb) | [Notebook](VMamba/04_VMamba_Tiny_S2L5_Synthetic_Mixed_FULL.ipynb) | [Reports](../../results/05_Classifier_Training/VMamba/README.md) |
| [PanDerm](PanDerm/README.md) | [Notebook](PanDerm/05_PanDerm_Base_Real_FULL.ipynb) | [Notebook](PanDerm/05_PanDerm_Base_Synthetic_Mixed_FULL.ipynb) | [Reports](../../results/05_Classifier_Training/PanDerm/README.md) |
| [EfficientNetB0](EfficientNetB0/README.md) | [Notebook](EfficientNetB0/06_EfficientNetB0_Provided_Training.ipynb) | [Notebook](EfficientNetB0/06_EfficientNetB0_Synthetic_Mixed_FULL.ipynb) | [Reports](../../results/05_Classifier_Training/EfficientNetB0/README.md) |

See the architecture subpages for model-specific implementation notes and report contracts. The [P00 availability table](../../results/08_Research_Extensions/P00_Preflight/checkpoint_availability.csv) records 18 checkpoint PASS entries; individual histories/configurations are absent from the reviewed results folders. The [six evaluation notebooks](../06_Cross_Domain_Evaluation/README.md) and [benchmark](../../results/06_Cross_Domain_Evaluation/benchmark/README.md) are the evidence for the two-domain evaluation. No retraining is needed to navigate existing results.
