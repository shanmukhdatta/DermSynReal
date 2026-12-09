# Experimental notebooks

[Repository home](../README.md) | [Results index](../results/README.md) | [Data access](../data/README.md) | [Reproducibility](../REPRODUCIBILITY.md)

This directory contains the research implementations. Follow the numbered stages to locate the notebook source, then open its corresponding results page for the available evidence. Notebook presence alone does not establish execution.

## Workflow index

| Stage | What is in the folder | Corresponding evidence |
| --- | --- | --- |
| [01 — Real-image preprocessing](01_Real_Preprocessing/) | Original deduplication and grouped-split Kaggle notebook; workflow overview. | [Recovered preprocessing reports](../results/01_Real_Preprocessing/) |
| [02 — LoRA training](02_LoRA_Training/) | Six corrected Stable Diffusion 2.1 class-specific training notebooks. | [Adapter and training records](../results/02_LoRA_Training/) |
| [03 — Synthetic generation](03_Synthetic_Generation/) | Six corrected class-specific generation notebooks; uses [the original prompts](../prompts/README.md). | [Production report availability](../results/03_Synthetic_Generation/) |
| [04 — Synthetic preprocessing](04_Synthetic_Preprocessing/) | Merge-six-outputs notebook and lightweight QC notebook. | [Report availability](../results/04_Synthetic_Preprocessing/); [frozen synthetic counts](../results/08_Research_Extensions/P00_Preflight/synthetic_split_counts.csv) |
| [05 — Classifier training](05_Classifier_Training/) | Twelve final-run sources for six architectures, with real-only and synthetic/mixed notebooks. | [Training evidence](../results/05_Classifier_Training/); [P00 checkpoint availability](../results/08_Research_Extensions/P00_Preflight/checkpoint_availability.csv) |
| [06 — Cross-domain evaluation](06_Cross_Domain_Evaluation/) | Six inference-only evaluation notebooks, one per architecture. | [36-evaluation benchmark](../results/06_Cross_Domain_Evaluation/benchmark/) |
| [07 — Diagnostic audits](07_Diagnostic_Audits/) | One historical executed source and four explicitly CODE ONLY notebooks. | [Historical audit report](../reports/historical/DensemVL/RESULTS.md); [audit evidence status](../results/07_Diagnostic_Audits/) |
| [08 — Research extensions](08_Research_Extensions/) | P00–P05 notebooks and isolated P03 recovery/analysis sources. | [Extension results index](../results/README.md#08--research-extensions) |
| [09 — Analysis utilities](09_Analysis_Utilities/) | Auxiliary evaluation, QA, export, statistics, token-audit and figure-generation sources. Some use historical definitions or are templates. | Refer to the original [benchmark](../results/06_Cross_Domain_Evaluation/benchmark/) and [extension results](../results/README.md#08--research-extensions). |

## Stage 01 and 04: preprocessing source files

- [Real deduplication and group split](01_Real_Preprocessing/DermaLens_Real_Dedup_GroupSplit_Kaggle.ipynb); [workflow overview](01_Real_Preprocessing/WORKFLOW_OVERVIEW.md).
- [Merge six generation outputs](04_Synthetic_Preprocessing/01_Merge_Six_Generation_Outputs_FIXED.ipynb).
- [Synthetic lightweight QC](04_Synthetic_Preprocessing/02_Synthetic_Lightweight_QC.ipynb).

## Stages 02 and 03: disease subpages

| Class | LoRA training source | Generation source |
| --- | --- | --- |
| Acne | [Training](02_LoRA_Training/Acne/) | [Generation](03_Synthetic_Generation/Acne/) |
| Fungal Infection | [Training](02_LoRA_Training/Fungal_Infection/) | [Generation](03_Synthetic_Generation/Fungal_Infection/) |
| Hyperpigmentation | [Training](02_LoRA_Training/Hyperpigmentation/) | [Generation](03_Synthetic_Generation/Hyperpigmentation/) |
| Normal Skin | [Training](02_LoRA_Training/Normal_Skin/) | [Generation](03_Synthetic_Generation/Normal_Skin/) |
| Skin Cancer | [Training](02_LoRA_Training/Skin_Cancer/) | [Generation](03_Synthetic_Generation/Skin_Cancer/) |
| Vitiligo | [Training](02_LoRA_Training/Vitiligo/) | [Generation](03_Synthetic_Generation/Vitiligo/) |

## Stages 05 and 06: architecture subpages

| Architecture | Training notebooks | Cross-domain evaluation notebook |
| --- | --- | --- |
| ResNet50 | [Training](05_Classifier_Training/ResNet50/) | [Evaluation](06_Cross_Domain_Evaluation/01_ResNet50_FULL_EVAL.ipynb) |
| ConvNeXtV2 Tiny | [Training](05_Classifier_Training/ConvNeXtV2/) | [Evaluation](06_Cross_Domain_Evaluation/02_ConvNeXtV2_Tiny_FULL_EVAL.ipynb) |
| DINOv2 ViT-B/14 | [Training](05_Classifier_Training/DINOv2/) | [Evaluation](06_Cross_Domain_Evaluation/03_DINOv2_ViTB14_FULL_EVAL.ipynb) |
| VMamba Tiny S2L5 | [Training](05_Classifier_Training/VMamba/) | [Evaluation](06_Cross_Domain_Evaluation/04_VMamba_Tiny_S2L5_FULL_EVAL.ipynb) |
| PanDerm Base | [Training](05_Classifier_Training/PanDerm/) | [Evaluation](06_Cross_Domain_Evaluation/05_PanDerm_Base_FULL_EVAL.ipynb) |
| EfficientNet-B0 | [Training](05_Classifier_Training/EfficientNetB0/) | [Evaluation](06_Cross_Domain_Evaluation/06_EfficientNetB0_FULL_EVAL.ipynb) |

## Stage 08: research-extension notebooks

| Package | Source | Evidence |
| --- | --- | --- |
| P00 | [Assets and preflight](08_Research_Extensions/00_Assets_Preflight.ipynb) | [P00](../results/08_Research_Extensions/P00_Preflight/) |
| P01 | [Integrity and shortcuts](08_Research_Extensions/01_Integrity_Shortcuts.ipynb) | [P01](../results/08_Research_Extensions/P01_Integrity/) |
| P02 | [Domain discrimination](08_Research_Extensions/02_Domain_Discrimination.ipynb) | [P02](../results/08_Research_Extensions/P02_Domain_Discrimination/) |
| P03 | [Original representation-quality source](08_Research_Extensions/03_Representation_Quality.ipynb) | [P03 recovery and measured scope](../results/08_Research_Extensions/P03_Representation/) |
| P04 | [Statistical analysis](08_Research_Extensions/04_Statistical_Analysis.ipynb) | [P04](../results/08_Research_Extensions/P04_Statistics/) |
| P05 | [Applications and validation](08_Research_Extensions/05_Applications_Validation.ipynb) | [P05](../results/08_Research_Extensions/P05_Applications/) |

### Isolated P03 sources

| Part | Notebook | Results |
| --- | --- | --- |
| A | [Previous-run audit](08_Research_Extensions/P03_00_Previous_Run_Audit.ipynb) | [Recovery](../results/08_Research_Extensions/P03_Representation/A_Recovery/) |
| B | [Source classifier — fixed](08_Research_Extensions/P03_B_Source_Classifier_Fixed.ipynb) | [Source classifier](../results/08_Research_Extensions/P03_Representation/B_Source_Classifier/) |
| C | [UMAP](08_Research_Extensions/P03_C_UMAP.ipynb) | [UMAP](../results/08_Research_Extensions/P03_Representation/C_UMAP/) |
| D | [t-SNE](08_Research_Extensions/P03_D_tSNE.ipynb) | [t-SNE](../results/08_Research_Extensions/P03_Representation/D_tSNE/) |
| E | [Original representation-quality source](08_Research_Extensions/03_Representation_Quality.ipynb) | [Recovered distribution metrics](../results/08_Research_Extensions/P03_Representation/E_Distribution_Metrics/) |
| F | [Nearest neighbors](08_Research_Extensions/P03_F_Nearest_Neighbors.ipynb) | [Nearest-neighbor results](../results/08_Research_Extensions/P03_Representation/F_Nearest_Neighbors/) |

The P03 evidence page records the recovery, execution and figure-transfer status. G is an optional unexecuted screen; H is deferred. Do not infer their results from the original full notebook's code.

For earlier notebook variants, see [the pre-cleanup archive](https://github.com/shanmukhdatta/DermSynReal/tree/archive/pre-cleanup). The separate newer generation pilots are under [exploratory](../exploratory/README.md). Reuse saved evidence; do not rerun training simply to obtain report copies.
