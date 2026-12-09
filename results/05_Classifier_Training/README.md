# 05 — Classifier training: evidence

[Results index](../README.md) · [Training source index](../../notebooks/05_Classifier_Training/README.md)

| Architecture | real_only | synthetic_only | mixed |
| --- | --- | --- | --- |
| [ResNet50](ResNet50/README.md) | [Run](ResNet50/real_only/README.md) | [Run](ResNet50/synthetic_only/README.md) | [Run](ResNet50/mixed/README.md) |
| [ConvNeXtV2](ConvNeXtV2/README.md) | [Run](ConvNeXtV2/real_only/README.md) | [Run](ConvNeXtV2/synthetic_only/README.md) | [Run](ConvNeXtV2/mixed/README.md) |
| [DINOv2](DINOv2/README.md) | [Run](DINOv2/real_only/README.md) | [Run](DINOv2/synthetic_only/README.md) | [Run](DINOv2/mixed/README.md) |
| [VMamba](VMamba/README.md) | [Run](VMamba/real_only/README.md) | [Run](VMamba/synthetic_only/README.md) | [Run](VMamba/mixed/README.md) |
| [PanDerm](PanDerm/README.md) | [Run](PanDerm/real_only/README.md) | [Run](PanDerm/synthetic_only/README.md) | [Run](PanDerm/mixed/README.md) |
| [EfficientNetB0](EfficientNetB0/README.md) | [Run](EfficientNetB0/real_only/README.md) | [Run](EfficientNetB0/synthetic_only/README.md) | [Run](EfficientNetB0/mixed/README.md) |

All 18 run destinations are represented. Original histories/configuration reports are not committed in these folders at the reviewed snapshot; each reports folder has an empty .gitkeep. The [P00 checkpoint availability](../08_Research_Extensions/P00_Preflight/checkpoint_availability.csv) table records PASS for every architecture/regime. Consult the [original 36-evaluation metrics](../06_Cross_Domain_Evaluation/benchmark/metrics_36_evaluations.csv) and [reproduction comparison](../06_Cross_Domain_Evaluation/benchmark/real_test_reproduction_check.csv) for measured test results.

Training code, checkpoint availability and measured test results are separate evidence categories. Do not infer original training history from benchmark metrics. Preserve existing private archives; no rerun or publication of image-level records is implied.
