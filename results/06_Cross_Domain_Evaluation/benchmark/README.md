# Original six-model benchmark

[Stage index](../README.md) · [Evaluation notebooks](../../../notebooks/06_Cross_Domain_Evaluation/README.md)

## Files

| File | Contents |
| --- | --- |
| [metrics_36_evaluations.csv](metrics_36_evaluations.csv) | 36 aggregate evaluations: model, experiment, domain, support, accuracy, F1, balanced accuracy, loss, reported digests and available calibration/environment columns. |
| [per_class_metrics.csv](per_class_metrics.csv) | 216 precision/recall/F1/support rows. |
| [real_test_reproduction_check.csv](real_test_reproduction_check.csv) | 18 historical real-test comparisons; 12 exact and six small differences. |
| [six_model_comparison.csv](six_model_comparison.csv) | 18 model/regime rows with real and synthetic macro-F1 side by side. |
| [full_source_metrics.json](full_source_metrics.json) | Preserved original source metrics JSON. |
| [FINAL_CROSS_DOMAIN_AUDIT.md](FINAL_CROSS_DOMAIN_AUDIT.md) | Original structural/arithmetic audit, matrix and historical discrepancy details. |
| [PAPER_RESULTS_README.md](PAPER_RESULTS_README.md) | Historical paper-facing interpretation and rounded tables. |

## How to navigate the tables

The grid is six architectures × three training regimes × two test domains. The exact identifiers are:

- `resnet50`: [evaluation notebook](../../../notebooks/06_Cross_Domain_Evaluation/01_ResNet50_FULL_EVAL.ipynb).
- `convnextv2_tiny`: [evaluation notebook](../../../notebooks/06_Cross_Domain_Evaluation/02_ConvNeXtV2_Tiny_FULL_EVAL.ipynb).
- `dinov2_vitb14`: [evaluation notebook](../../../notebooks/06_Cross_Domain_Evaluation/03_DINOv2_ViTB14_FULL_EVAL.ipynb).
- `vmamba_tiny_s2l5`: [evaluation notebook](../../../notebooks/06_Cross_Domain_Evaluation/04_VMamba_Tiny_S2L5_FULL_EVAL.ipynb).
- `panderm_base`: [evaluation notebook](../../../notebooks/06_Cross_Domain_Evaluation/05_PanDerm_Base_FULL_EVAL.ipynb).
- `efficientnet_b0`: [evaluation notebook](../../../notebooks/06_Cross_Domain_Evaluation/06_EfficientNetB0_FULL_EVAL.ipynb).

Filter by model, experiment (real_only, synthetic_only, mixed), and test_domain (real_test, synthetic_test). Use exact values from the metric CSV, not rounded narrative tables. Each real-test row uses 1,457 images and each synthetic-test row uses 1,350; the per-class support is in the per-class file. The historical audit records 12/18 exact real-test matches and six small discrepancies.

Original CSVs and source metrics JSON are preserved. The historical audit verified reported-metric structure and arithmetic; [P00](../../08_Research_Extensions/P00_Preflight/README.md) and [P04](../../08_Research_Extensions/P04_Statistics/README.md) document later export checks and recomputed statistics. Do not treat the historical narrative's evidence availability as the current state. This is not a new GPU replay, clinical validation or repeated-seed experiment.
