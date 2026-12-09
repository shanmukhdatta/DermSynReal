# ConvNeXtV2 — classifier training source

[Stage index](../README.md) · [Training evidence](../../../results/05_Classifier_Training/ConvNeXtV2/README.md) · [Cross-domain evaluation](../../06_Cross_Domain_Evaluation/README.md)

## Notebook files

| Notebook | Training regimes |
| --- | --- |
| [02_ConvNeXtV2_Tiny_Real_FULL.ipynb](02_ConvNeXtV2_Tiny_Real_FULL.ipynb) | real_only |
| [02_ConvNeXtV2_Tiny_Synthetic_Mixed_FULL.ipynb](02_ConvNeXtV2_Tiny_Synthetic_Mixed_FULL.ipynb) | synthetic_only, then mixed; independent runs |

## Code navigation

timm convnextv2_tiny.fcmae_ft_in1k; head, final stage, final two stages, optional full fine-tuning. The source documents noncommercial checkpoint licensing. The training source contains model loading, data/split audit, transformations, progressive training, validation-based checkpoint selection, locked real test evaluation and export cells. The combined notebook initializes separate models for the two regimes; synthetic validation/test are not training inputs. Use the [frozen dataset links](../../../data/README.md). The source includes FULL/SMOKE modes; smoke metrics are not research results.

The source names these report artifacts: config.json, history.csv, stage_results.json, final_metrics.json, run_status.json. These names describe code, not files known to have been recovered. Exact run settings and histories must be read from actual saved run reports if available.

## Evidence

- [real_only](../../../results/05_Classifier_Training/ConvNeXtV2/real_only/README.md), [synthetic_only](../../../results/05_Classifier_Training/ConvNeXtV2/synthetic_only/README.md), [mixed](../../../results/05_Classifier_Training/ConvNeXtV2/mixed/README.md).
- [P00 checkpoint availability](../../../results/08_Research_Extensions/P00_Preflight/checkpoint_availability.csv) uses model ID `convnextv2_tiny`.
- [Original benchmark metrics](../../../results/06_Cross_Domain_Evaluation/benchmark/metrics_36_evaluations.csv) and [per-class metrics](../../../results/06_Cross_Domain_Evaluation/benchmark/per_class_metrics.csv).

## Previous implementation note

Final real-only and synthetic/mixed notebook sources. Reuse frozen datasets and existing FULL checkpoints; template settings are not proof of actual run settings.

No training replay is claimed.
