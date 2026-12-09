# 09 — Analysis utilities

[Notebook index](../README.md) · [Results index](../../results/README.md) · [Manuscript sources](../../paper/README.md)

These are auxiliary or historical analysis implementations. This folder does not contain a separate measured-results dataset. In particular, some older sources use prototype architectures or E0–E5 conditions rather than the final six-architecture benchmark. Use the notebook's actual input contract and status, not its filename alone, to decide whether it is applicable.

## Files

| Notebook | Purpose | Scope / evidence boundary |
| --- | --- | --- |
| [00_Real_Label_And_Split_Preflight.ipynb](00_Real_Label_And_Split_Preflight.ipynb) | Checks reviewed label metadata and frozen split/group schemas; writes label and split audit summaries. | Requires approved private review/split inputs. No test results. |
| [01_Timm_Frozen_Checkpoint_Inference.ipynb](01_Timm_Frozen_Checkpoint_Inference.ipynb) | Inference utility for the earlier four-timm-model setup, using actual saved best_weights.pth and run_config.json. | Includes EfficientNet-B3 and DINOv2 ViT-S/14; not the final six-architecture evaluation sources. |
| [02_PanDerm_Official_Probe_Inference.ipynb](02_PanDerm_Official_Probe_Inference.ipynb) | Official PanDerm encoder and saved linear_probe.joblib/model_details.json. | Frozen linear probe, not the final PanDerm full fine-tuned benchmark. |
| [03_Generation_Morphology_QA.ipynb](03_Generation_Morphology_QA.ipynb) | Summarizes a manually reviewed generation manifest and QA counts. | Requires actual review decisions; not automated diagnosis or evidence of completed clinical review. |
| [04_Experiment_Suite_Real_Test_Reporting.ipynb](04_Experiment_Suite_Real_Test_Reporting.ipynb) | Consumes a run registry and aligned real-test predictions; exports per-class, paired and run summaries. | Earlier E0–E5 reporting schema; requires genuine inputs, no training. |
| [05_Probabilities_Calibration_and_Errors.ipynb](05_Probabilities_Calibration_and_Errors.ipynb) | Uses six probability columns to report domain-separated calibration and error metrics. | Older probability schema; use P04 for current committed calibration results. |
| [06_Results_Export_For_LaTeX.ipynb](06_Results_Export_For_LaTeX.ipynb) | Turns Evaluation 04 verified run_summary.csv into observed_primary_results.tex. | Requires actual Evaluation 04 output; no fabricated entries. |
| [07_Statistical_Analysis_Across_Seeds.ipynb](07_Statistical_Analysis_Across_Seeds.ipynb) | Summarizes actual matching-seed Evaluation 04 outputs using mean and sample standard deviation. | Does not establish that repeated-seed experiments were conducted. |
| [08_All_Six_Diseases_SD21_Token_Audit.ipynb](08_All_Six_Diseases_SD21_Token_Audit.ipynb) | Loads the original six prompt banks and SD2.1 tokenizer; exports token-length/structural audit reports. | No image generation; candidate counts are estimates, not achieved production counts. |
| [09_CrossDomain_Reported_Results_Paper_Figures.ipynb](09_CrossDomain_Reported_Results_Paper_Figures.ipynb) | Validates the 36-evaluation grid and derives descriptive CSVs and paper figures. | Uses the relocated original benchmark CSV; does not reconstruct private predictions or training histories. |

## Current evidence destinations

| Need | Current repository source |
| --- | --- |
| Frozen split and real-data counts | [Stage 01 results](../../results/01_Real_Preprocessing/README.md), [P00](../../results/08_Research_Extensions/P00_Preflight/README.md). |
| Final trained-model evaluation | [Stage 06 inference notebooks](../06_Cross_Domain_Evaluation/README.md), [original benchmark](../../results/06_Cross_Domain_Evaluation/benchmark/README.md). |
| Production prompt/token records | [Stage 03 generation evidence](../../results/03_Synthetic_Generation/README.md), [authored prompt banks](../../prompts/README.md). |
| Calibration, paired group intervals and error analysis | [P04 statistics](../../results/08_Research_Extensions/P04_Statistics/README.md). |
| Ensembles and curation | [P05 applications](../../results/08_Research_Extensions/P05_Applications/README.md). |
| Descriptive paper tables | [Exact 36-row metric CSV](../../results/06_Cross_Domain_Evaluation/benchmark/metrics_36_evaluations.csv), the linked Notebook 09, and [paper drafts](../../paper/README.md). |

Do not interpret utility code, editable input placeholders or output filenames as evidence of execution. In particular, no independent repeated-training-seed result or clinician-reviewed morphology panel is established by these sources alone. Keep private inputs and individual prediction records outside Git. Earlier scripts and notebook variants remain in the historical archive.
