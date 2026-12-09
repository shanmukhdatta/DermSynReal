# DermSynReal

A notebook-first research repository for six-class facial dermatology image classification using frozen real and synthetic datasets. The original benchmark compares six classifier architectures, three training regimes and two test domains. This repository is for research, not clinical diagnosis.

## Start here

| Page | Contents |
| --- | --- |
| [Experimental notebooks](notebooks/README.md) | Source code, organized by stage, disease, architecture and research extension. |
| [Research results](results/README.md) | Saved aggregate reports, evaluation tables, audit outputs and evidence availability. |
| [Data access and provenance](data/README.md) | Raw and frozen Kaggle dataset links, declared sources and manifest documentation. |
| [Disease prompts](prompts/README.md) | Original six-class prompt banks and prompt-family partitioning. |
| [Research reporting](reports/README.md) | Evidence ledger, provisional research report, historical material and migration registry. |
| [Manuscript sources](paper/README.md) | Historical short and extended manuscript drafts and supplementary material. |

## Research workflow

| Stage | Notebook source | Results and evidence |
| --- | --- | --- |
| 01 — Real-image preprocessing | [Code](notebooks/01_Real_Preprocessing/) | [Reports](results/01_Real_Preprocessing/) |
| 02 — Class-specific LoRA training | [Code](notebooks/02_LoRA_Training/) | [Reports](results/02_LoRA_Training/) |
| 03 — Synthetic generation | [Code](notebooks/03_Synthetic_Generation/) | [Reports](results/03_Synthetic_Generation/) |
| 04 — Synthetic preprocessing | [Code](notebooks/04_Synthetic_Preprocessing/) | [Evidence status](results/04_Synthetic_Preprocessing/) |
| 05 — Classifier training | [Code](notebooks/05_Classifier_Training/) | [Evidence status](results/05_Classifier_Training/) |
| 06 — Cross-domain evaluation | [Code](notebooks/06_Cross_Domain_Evaluation/) | [Original benchmark](results/06_Cross_Domain_Evaluation/benchmark/) |
| 07 — Historical diagnostic audits | [Code](notebooks/07_Diagnostic_Audits/) | [Evidence status](results/07_Diagnostic_Audits/) |
| 08 — Research extensions P00–P05 | [Code](notebooks/08_Research_Extensions/) | [Results index](results/README.md#08--research-extensions) |
| 09 — Analysis utilities | [Code](notebooks/09_Analysis_Utilities/) | See corresponding measured evidence in [results](results/README.md). |

## Supporting material

| Page | Contents |
| --- | --- |
| [Configurations](configs/README.md) | Benchmark design and frozen counts; not a complete set of run-specific configurations. |
| [Requirements](requirements/README.md) | Environment notes and dependency boundaries. |
| [Source package](src/README.md) | Shared research implementation. |
| [Scripts](scripts/README.md) | Benchmark, aggregate and migration verification utilities. |
| [Tests](tests/README.md) | Offline test sources. |
| [Reproducibility](REPRODUCIBILITY.md) | Instructions and evidence boundaries for reproduction. |
| [Figures](figures/README.md) | Publication-figure documentation; see the results index for availability of original plots. |
| [Exploratory generation](exploratory/README.md) | Separate base-face, SDXL and FLUX pilots; not the source of the frozen benchmark. |
| [Historical archive](archive/README.md) | Original pre-cleanup snapshot and superseded implementations. |
| [Citation metadata](CITATION.cff) | Repository citation information. |

## Evidence and use

Start with [the 36-evaluation benchmark](results/06_Cross_Domain_Evaluation/benchmark/metrics_36_evaluations.csv), [the evidence ledger](reports/EVIDENCE_LEDGER.csv) and [the provisional research report](reports/FINAL_RESEARCH_REPORT.md) when preparing research reports. A notebook is implementation evidence, not proof that every cell or optional experiment executed. The [results index](results/README.md) distinguishes committed aggregate outputs, historical reports and missing artifacts.

The original 2,241-file snapshot is preserved on [archive/pre-cleanup](https://github.com/shanmukhdatta/DermSynReal/tree/archive/pre-cleanup); its file mapping is in [ARTIFACT_REGISTRY.csv](reports/ARTIFACT_REGISTRY.csv). Earlier scripts and notebooks should be interpreted in their original context.

For offline verification, see [scripts](scripts/README.md) and [reproducibility](REPRODUCIBILITY.md). The existing aggregate check can allow missing original figures; it is not a full GPU replay or proof that all historical run reports are present.

Keep private facial images, weights, per-image manifests, predictions and embeddings outside public Git. Dataset source rights, patient independence and clinical label validity are not independently established. Manuscript drafts are not final submissions.
