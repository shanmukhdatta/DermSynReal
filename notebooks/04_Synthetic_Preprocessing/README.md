# 04 — Synthetic preprocessing

[Notebook index](../README.md) · [Results](../../results/04_Synthetic_Preprocessing/README.md) · [Generation sources](../03_Synthetic_Generation/README.md)

## Source notebooks and order

| File | Input | Output described by the code |
| --- | --- | --- |
| [01_Merge_Six_Generation_Outputs_FIXED.ipynb](01_Merge_Six_Generation_Outputs_FIXED.ipynb) | Six saved class-generation outputs, extracted or ZIP | DermSynReal_Synthetic_6Class_Merged.zip; metadata and merge reports |
| [02_Synthetic_Lightweight_QC.ipynb](02_Synthetic_Lightweight_QC.ipynb) | Merged dataset output | DermSynReal_Synthetic_QC_FINAL.zip; final QC reports |

The merger recursively discovers outputs and requires all six classes. It verifies matching PNG/JSON metadata, prompt and seed keys, exact content hashes and prompt-group split integrity. It preserves the original partitions; missing validation/test outputs must not be fabricated from training images.

The QC notebook checks readability, blank images, metadata and exact duplicates; it flags class-wise dHash near matches for review rather than automatically removing them. Its conservative default retains validation/test ahead of train for exact duplicate collisions and does not move images between splits. The QC source is CPU-capable and does not retrain the generator.

## Evidence

The [frozen counts](../../results/08_Research_Extensions/P00_Preflight/synthetic_split_counts.csv) are present in P00. The [stage evidence page](../../results/04_Synthetic_Preprocessing/README.md) distinguishes the counts from missing original merge/QC reports. The exact saved execution versions remain unconfirmed; technical QC does not validate medical labels.
