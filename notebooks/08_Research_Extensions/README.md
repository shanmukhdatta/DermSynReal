# 08 — Research extensions

[Notebook index](../README.md) · [Extension results](../../results/08_Research_Extensions/README.md)

## Main source notebooks

| Package | Notebook | What the code implements | Evidence page |
| --- | --- | --- | --- |
| P00 | [00_Assets_Preflight.ipynb](00_Assets_Preflight.ipynb) | Frozen input, group, checkpoint and export checks. | [P00](../../results/08_Research_Extensions/P00_Preflight/README.md) |
| P01 | [01_Integrity_Shortcuts.ipynb](01_Integrity_Shortcuts.ipynb) | Provenance/duplicate audits and frozen-model perturbations; checkpoint and baseline checks. | [P01](../../results/08_Research_Extensions/P01_Integrity/README.md) |
| P02 | [02_Domain_Discrimination.ipynb](02_Domain_Discrimination.ipynb) | Matched normalized pixel C2ST and optional independent feature probes. | [P02](../../results/08_Research_Extensions/P02_Domain_Discrimination/README.md) |
| P03 | [03_Representation_Quality.ipynb](03_Representation_Quality.ipynb) | Independent encoder bank, distribution/projection/nearest-neighbor analyses and optional CKA/alignment. | [P03](../../results/08_Research_Extensions/P03_Representation/README.md) |
| P04 | [04_Statistical_Analysis.ipynb](04_Statistical_Analysis.ipynb) | Original prediction checks, descriptive rankings, calibration and group-aware bootstrap. | [P04](../../results/08_Research_Extensions/P04_Statistics/README.md) |
| P05 | [05_Applications_Validation.ipynb](05_Applications_Validation.ipynb) | Ensembles, curation diagnostics and gated external/clinician evaluation. | [P05](../../results/08_Research_Extensions/P05_Applications/README.md) |

## Isolated P03 notebooks and recovered evidence

| Part | Source | Evidence |
| --- | --- | --- |
| P03-A — Recovery | [P03_00_Previous_Run_Audit.ipynb](P03_00_Previous_Run_Audit.ipynb) | [Results](../../results/08_Research_Extensions/P03_Representation/A_Recovery/README.md) |
| P03-B — Independent source classifier | [P03_B_Source_Classifier_Fixed.ipynb](P03_B_Source_Classifier_Fixed.ipynb) | [Results](../../results/08_Research_Extensions/P03_Representation/B_Source_Classifier/README.md) |
| P03-C — UMAP | [P03_C_UMAP.ipynb](P03_C_UMAP.ipynb) | [Results](../../results/08_Research_Extensions/P03_Representation/C_UMAP/README.md) |
| P03-D — t-SNE | [P03_D_tSNE.ipynb](P03_D_tSNE.ipynb) | [Results](../../results/08_Research_Extensions/P03_Representation/D_tSNE/README.md) |
| P03-E — Distribution metrics | [03_Representation_Quality.ipynb](03_Representation_Quality.ipynb) | [Results](../../results/08_Research_Extensions/P03_Representation/E_Distribution_Metrics/README.md) |
| P03-F — Nearest neighbors | [P03_F_Nearest_Neighbors.ipynb](P03_F_Nearest_Neighbors.ipynb) | [Results](../../results/08_Research_Extensions/P03_Representation/F_Nearest_Neighbors/README.md) |

P03-A/E were recovered from the interrupted original run. B/C/D/F used the same recovery-audited 18,765 × 768 DINOv2 bank and have execution evidence; the original historical producer bank checksum is unavailable. B additionally uses original grouping manifests. C/D/F reuse the bank without image feature extraction. G remains optional and unexecuted, H deferred.

## Reading and reuse

The original main notebooks describe source-only implementations; the separate [results pages](../../results/08_Research_Extensions/README.md) record actual executed scope. Do not interpret a generic notebook header as contradicting later recovered results, or a code path as execution. Each notebook verifies its own inputs. Reuse the saved frozen evidence rather than retraining classifiers or extracting the bank again for reporting. Keep original private assets private.
