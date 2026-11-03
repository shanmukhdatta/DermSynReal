# Canonical code index — single source of truth

To prevent divergent duplicates, **we do not copy the 63 notebooks into DensemVL**. This folder provides a verified code registry and a small aggregate result validation script; all original notebook code remains executable at the original repository locations.

| Stage | Where to find actual code |
|---|---|
| Raw and real preprocessing | [real canonical Kaggle notebook](../../notebooks/Preprocessing/Real_Data/DermaLens_Real_Dedup_GroupSplit_Kaggle.ipynb) |
| Synthetic merge/QC/prompt split | [Synthetic preprocessing notebooks](../../notebooks/Preprocessing/Synthetic_Data/) |
| Six generators / LoRA training | [Generation corrected index](../../notebooks/Generation/CORRECTED_NOTEBOOKS_INDEX.md) |
| Six real and synthetic/mixed training pairs | [FinalRuns index](../../notebooks/Training/FinalRuns/README.md) |
| Six cross-domain checkpoint evaluators | [Inference folder](../../notebooks/Inference/CrossDomain/) |
| Evaluation/calibration/QA | [Evaluation folder](../../notebooks/Evaluation/) |
| Dataset experiment building | [scripts/build_experiment_manifests.py](../../scripts/build_experiment_manifests.py) |
| Aggregate evaluation audit | [scripts/validate_cross_domain_results.py](../../scripts/validate_cross_domain_results.py) |
| Additional handoff validation | [verify_results.py](verify_results.py) — Python standard library only |

See [../NOTEBOOK_REGISTRY.csv](../NOTEBOOK_REGISTRY.csv) for all 63 verified notebook paths and exact role/evidence classification.

**Important:** the separate executed overnight four-work notebook, later source CNN and Phase 6–8 Kaggle notebooks were supplied in chat, not part of the 63 canonical notebook files at audit time; see [../KAGGLE_EXECUTION.md](../KAGGLE_EXECUTION.md). Only re-upload sanitized source copies if you intentionally want to version new experimental code. Do not commit executed outputs that expose images or private paths.

## Archived additional audit code

The five sanitized chat-provided audit notebooks are now retained under [../audits/](../audits/), including the source of the **actually executed** overnight audit. These are **additional** to the original 63 canonical research notebooks; see their per-notebook execution status in [../audits/README.md](../audits/README.md).
