# Research results and evidence

[Repository home](../README.md) | [Notebook index](../notebooks/README.md) | [Evidence ledger](../reports/EVIDENCE_LEDGER.csv) | [Provisional research report](../reports/FINAL_RESEARCH_REPORT.md)

This index navigates aggregate evidence committed to the repository. A source notebook, a README, a checksum entry or an empty folder is not itself a measured result. Files not present in this Git tree may exist in private saved runs; this index does not claim to have inspected them.

## 01 — Real-image preprocessing

[Stage page](01_Real_Preprocessing/) | [Implementation](../notebooks/01_Real_Preprocessing/)

| Report | Contents |
| --- | --- |
| [07_adaptive_threshold_audit.csv](01_Real_Preprocessing/07_adaptive_threshold_audit.csv) | Adaptive similarity-threshold audit. |
| [11_per_class_split_counts.csv](01_Real_Preprocessing/11_per_class_split_counts.csv) | Class and frozen split counts. |
| [12_pipeline_stage_counts.csv](01_Real_Preprocessing/12_pipeline_stage_counts.csv) | Processing stages, candidate edges and exclusions. |
| [12_final_summary.json](01_Real_Preprocessing/12_final_summary.json) | Final summary: 9,785 eligible images, 7,428 visual groups and frozen train/validation/test counts of 6,908/1,420/1,457. |

These are recovered aggregate values supplied as text. Original file-byte identity and patient independence are not established.

## 02 — Class-specific LoRA training

[Stage page](02_LoRA_Training/) | [Implementation](../notebooks/02_LoRA_Training/)

Disease subpages: [Acne](02_LoRA_Training/Acne/), [Fungal Infection](02_LoRA_Training/Fungal_Infection/), [Hyperpigmentation](02_LoRA_Training/Hyperpigmentation/), [Normal Skin](02_LoRA_Training/Normal_Skin/), [Skin Cancer](02_LoRA_Training/Skin_Cancer/), [Vitiligo](02_LoRA_Training/Vitiligo/).

Each contains adapter-manifest and bundle-verification records, supplied command/status and log records, and console-derived loss summaries. [training_summary.csv](02_LoRA_Training/training_summary.csv) records six completed class-specific training runs; [training_loss_50step_blocks.csv](02_LoRA_Training/training_loss_50step_blocks.csv) contains derived block summaries. See the stage page for provenance caveats. These are training-console records, not validation-loss evidence; weights remain private.

## 03 — Synthetic generation

[Stage page](03_Synthetic_Generation/) | [Implementation](../notebooks/03_Synthetic_Generation/)

| Class | Files currently present |
| --- | --- |
| [Fungal Infection](03_Synthetic_Generation/Fungal_Infection/) | [Summary](03_Synthetic_Generation/Fungal_Infection/summary.json), [prompt source](03_Synthetic_Generation/Fungal_Infection/prompt_source.json), [token audit](03_Synthetic_Generation/Fungal_Infection/token_audit_summary.json), [derived verification](03_Synthetic_Generation/Fungal_Infection/generation_evidence_verification.json). |
| [Vitiligo](03_Synthetic_Generation/Vitiligo/) | [Summary](03_Synthetic_Generation/Vitiligo/summary.json), [prompt source](03_Synthetic_Generation/Vitiligo/prompt_source.json), [token audit](03_Synthetic_Generation/Vitiligo/token_audit_summary.json), [derived verification](03_Synthetic_Generation/Vitiligo/generation_evidence_verification.json). |
| [Acne](03_Synthetic_Generation/Acne/), [Hyperpigmentation](03_Synthetic_Generation/Hyperpigmentation/), [Normal Skin](03_Synthetic_Generation/Normal_Skin/), [Skin Cancer](03_Synthetic_Generation/Skin_Cancer/) | README pages only; original run reports are not present in the reviewed tree. |

The two available summaries each report 1,500 generated images before final dataset QC. Manifest checks are partial; generated appearance does not establish clinical diagnosis.

## 04 — Synthetic preprocessing

[Stage page](04_Synthetic_Preprocessing/) | [Implementation](../notebooks/04_Synthetic_Preprocessing/)

The stage results directory currently contains a README, not the original merger and QC output files. The [P00 synthetic split counts](08_Research_Extensions/P00_Preflight/synthetic_split_counts.csv) document 8,980 frozen images (6,282 train, 1,348 validation, 1,350 test). Use that file as the frozen count source; it is not a replacement for the original merge/QC reports.

## 05 — Classifier training

[Stage page](05_Classifier_Training/) | [Implementation](../notebooks/05_Classifier_Training/)

Architecture subpages: [ResNet50](05_Classifier_Training/ResNet50/), [ConvNeXtV2](05_Classifier_Training/ConvNeXtV2/), [DINOv2](05_Classifier_Training/DINOv2/), [VMamba](05_Classifier_Training/VMamba/), [PanDerm](05_Classifier_Training/PanDerm/), [EfficientNetB0](05_Classifier_Training/EfficientNetB0/).

The 18 regime directories (real_only, synthetic_only and mixed for each architecture) contain placeholder files in their reports subfolders. Run-specific histories and configurations are not present in the reviewed tree. The [P00 checkpoint availability table](08_Research_Extensions/P00_Preflight/checkpoint_availability.csv) records 18 PASS entries; the actual evaluation tables are in Stage 06.

## 06 — Cross-domain evaluation

[Stage page](06_Cross_Domain_Evaluation/) | [Implementation](../notebooks/06_Cross_Domain_Evaluation/) | [Benchmark page](06_Cross_Domain_Evaluation/benchmark/)

| File | Contents |
| --- | --- |
| [metrics_36_evaluations.csv](06_Cross_Domain_Evaluation/benchmark/metrics_36_evaluations.csv) | Original aggregate metrics for six architectures, three regimes and two test domains. |
| [per_class_metrics.csv](06_Cross_Domain_Evaluation/benchmark/per_class_metrics.csv) | 216 class-level precision, recall, F1 and support records. |
| [real_test_reproduction_check.csv](06_Cross_Domain_Evaluation/benchmark/real_test_reproduction_check.csv) | 18 real-test comparisons: 12 exact matches and six small differences. |
| [six_model_comparison.csv](06_Cross_Domain_Evaluation/benchmark/six_model_comparison.csv) | Six-model comparison table. |
| [full_source_metrics.json](06_Cross_Domain_Evaluation/benchmark/full_source_metrics.json) | Preserved source metrics. |
| [FINAL_CROSS_DOMAIN_AUDIT.md](06_Cross_Domain_Evaluation/benchmark/FINAL_CROSS_DOMAIN_AUDIT.md) | Original benchmark audit narrative. |
| [PAPER_RESULTS_README.md](06_Cross_Domain_Evaluation/benchmark/PAPER_RESULTS_README.md) | Historical paper-results documentation. |

## 07 — Historical diagnostic audits

[Stage page](07_Diagnostic_Audits/) | [Implementation](../notebooks/07_Diagnostic_Audits/)

Read the [historical DensemVL results narrative](../reports/historical/DensemVL/RESULTS.md) and [P01 historical metadata audit](08_Research_Extensions/P01_Integrity/historical_metadata_audit.csv). The original safe aggregate output archive for the overnight run is not present in the reviewed tree. The four additional CODE ONLY notebooks do not supply new measured results.

## 08 — Research extensions

[Extension notebook index](../notebooks/README.md#stage-08-research-extension-notebooks)

| Package | Evidence page | Scope of committed evidence |
| --- | --- | --- |
| P00 | [Assets and preflight](08_Research_Extensions/P00_Preflight/) | Frozen split/group counts, checkpoint availability, prediction checks, statuses and hashes. |
| P01 | [Integrity and shortcuts](08_Research_Extensions/P01_Integrity/) | Two-architecture shortcut-view results, duplicate screen and historical metadata audit. |
| P02 | [Domain discrimination](08_Research_Extensions/P02_Domain_Discrimination/) | Full, center and border pixel source probes; matched counts and transfer correlations. |
| P03 | [Representation quality](08_Research_Extensions/P03_Representation/) | Recovery and measured A–F evidence; see subpages below. |
| P04 | [Statistical analysis](08_Research_Extensions/P04_Statistics/) | Bootstrap, calibration, per-class/confusion, risk-coverage and ranking tables; four original PNGs absent from the reviewed tree. |
| P05 | [Applications](08_Research_Extensions/P05_Applications/) | Fixed and validation-weighted ensemble results and curation diagnostic; partial scope, no external clinical validation. |

### P03 subpages

| Part | Evidence | Availability |
| --- | --- | --- |
| A | [Recovery](08_Research_Extensions/P03_Representation/A_Recovery/) | Audit CSV/JSON and encoder metadata. |
| B | [Source classifier](08_Research_Extensions/P03_Representation/B_Source_Classifier/) | Probe results, matched counts, metadata, execution and checksum files; two original figures absent. |
| C | [UMAP](08_Research_Extensions/P03_Representation/C_UMAP/) | Metadata, execution, input provenance and checksums; original figure absent. |
| D | [t-SNE](08_Research_Extensions/P03_Representation/D_tSNE/) | Metadata, execution, input provenance and checksums; original figure absent. |
| E | [Distribution metrics](08_Research_Extensions/P03_Representation/E_Distribution_Metrics/) | Recovered class-summary and matched-repeat tables. |
| F | [Nearest neighbors](08_Research_Extensions/P03_Representation/F_Nearest_Neighbors/) | [Summary CSV](08_Research_Extensions/P03_Representation/F_Nearest_Neighbors/independent_dino_nearest_neighbor_summary.csv), metadata, input provenance, execution and hashes. |
| G | Near-duplicate screening | Optional, unexecuted according to the evidence ledger. |
| H | Checkpoint representation analyses | Deferred. |

For P03 recovery/producer-hash limitations and the interpretation of similarity results, read the [P03 evidence page](08_Research_Extensions/P03_Representation/).

## Reporting and verification

The numerical tables and original reports are the evidence sources. Use the [evidence ledger](../reports/EVIDENCE_LEDGER.csv), [research report](../reports/FINAL_RESEARCH_REPORT.md) and [verification scripts](../scripts/README.md) to navigate provenance, checksums and limitations. The existing figure-tolerant verification mode does not establish that missing plots are available in Git.

This index reflects committed files reviewed when written; update the corresponding subpage when new artifacts arrive. Do not replace missing measurements with placeholders, present code-only notebooks as executed, or add private image-level records to public Git.
