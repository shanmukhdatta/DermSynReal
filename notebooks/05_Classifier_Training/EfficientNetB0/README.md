# EfficientNetB0 — classifier training source

[Stage index](../README.md) · [Training evidence](../../../results/05_Classifier_Training/EfficientNetB0/README.md) · [Cross-domain evaluation](../../06_Cross_Domain_Evaluation/README.md)

## Notebook files

| Notebook | Training regimes |
| --- | --- |
| [06_EfficientNetB0_Provided_Training.ipynb](06_EfficientNetB0_Provided_Training.ipynb) | real_only |
| [06_EfficientNetB0_Synthetic_Mixed_FULL.ipynb](06_EfficientNetB0_Synthetic_Mixed_FULL.ipynb) | synthetic_only, then mixed; independent runs |

## Code navigation

ImageNet-pretrained EfficientNet-B0 (not B3); head, features.7/8, features.6/7/8, optional full fine-tuning. The training source contains model loading, data/split audit, transformations, progressive training, validation-based checkpoint selection, locked real test evaluation and export cells. The combined notebook initializes separate models for the two regimes; synthetic validation/test are not training inputs. Use the [frozen dataset links](../../../data/README.md). The source includes FULL/SMOKE modes; smoke metrics are not research results.

The source names these report artifacts: config.json, history.csv, final_metrics.json; real-only uses stage_results.json and run_status.json, combined source names stages.json. These names describe code, not files known to have been recovered. Exact run settings and histories must be read from actual saved run reports if available.

## Evidence

- [real_only](../../../results/05_Classifier_Training/EfficientNetB0/real_only/README.md), [synthetic_only](../../../results/05_Classifier_Training/EfficientNetB0/synthetic_only/README.md), [mixed](../../../results/05_Classifier_Training/EfficientNetB0/mixed/README.md).
- [P00 checkpoint availability](../../../results/08_Research_Extensions/P00_Preflight/checkpoint_availability.csv) uses model ID `efficientnet_b0`.
- [Original benchmark metrics](../../../results/06_Cross_Domain_Evaluation/benchmark/metrics_36_evaluations.csv) and [per-class metrics](../../../results/06_Cross_Domain_Evaluation/benchmark/per_class_metrics.csv).

## Previous implementation note

Final real-only and synthetic/mixed notebook sources. Reuse frozen datasets and existing FULL checkpoints; template settings are not proof of actual run settings.

No training replay is claimed.
