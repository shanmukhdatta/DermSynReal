# DermSynReal canonical notebook and evidence index

**Status as of 4 November 2026.** This document indexes work already committed and distinguishes source code, reported Kaggle execution, and independently verified experiments. No original notebook, checkpoint or photo was replaced by this editorial pass.

## Executed data and current source handoffs

| Workflow | Canonical source | What it supports | Evidence status |
|---|---|---|---|
| Real preprocessing | [DermaLens_Real_Dedup_GroupSplit_Kaggle.ipynb](../notebooks/Preprocessing/Real_Data/DermaLens_Real_Dedup_GroupSplit_Kaggle.ipynb) | SHA-256 / pixel hashing, flip-aware pHash, ResNet-50 embeddings, connected-component grouping and fixed splits | Kaggle 069 summary recorded: 9,791 raw, 6 quarantined, 9,785 eligible, 7,428 final groups, 6,908/1,420/1,457 image splits; identity and label audits pending |
| Synthetic merge and split | [Synthetic_Data](../notebooks/Preprocessing/Synthetic_Data/) | Manifest combination, original SHA checks, accepted-image controls, prompt-family split, lightweight QC | Source and diagnostic synthetic test exist; complete physical generation/accepted counts must be rechecked |
| Six-category generation | [Corrected generation index](../notebooks/Generation/CORRECTED_NOTEBOOKS_INDEX.md) | Six separate corrected SD 2.1 generation and disease LoRA notebooks; retains legacy revisions | Code archived, live checkpoint and generator metadata audits outstanding |
| Classifier training | [FinalRuns](../notebooks/Training/FinalRuns/README.md) | Six architectures, real-only and synthetic/mixed notebook sources | 18 regimes have reported checkpoint-evaluation records; notebook sources omit executed outputs |
| Cross-domain inference | [CrossDomain](../notebooks/Inference/README.md) | Six model-specific notebooks; real/synthetic evaluation for three saved checkpoints each | 36/36 records structurally/arithmetic checked, not fresh checkpoint-and-image replays |
| Additional analysis | [Evaluation](../notebooks/Evaluation/README.md) | Preflight, morphology QA, calibration, reporting, statistical templates | Presence of source notebooks is **not** evidence that those analyses were executed |

## Exact model identities

1. ResNet-50 — [real](../notebooks/Training/FinalRuns/01_ResNet50_Real_FULL.ipynb), [synthetic/mixed](../notebooks/Training/FinalRuns/01_ResNet50_Synthetic_Mixed_FULL.ipynb), [inference](../notebooks/Inference/CrossDomain/01_ResNet50_FULL_EVAL.ipynb).
2. ConvNeXt V2 Tiny — [real](../notebooks/Training/FinalRuns/02_ConvNeXtV2_Tiny_Real_FULL.ipynb), [synthetic/mixed](../notebooks/Training/FinalRuns/02_ConvNeXtV2_Tiny_Synthetic_Mixed_FULL.ipynb), [inference](../notebooks/Inference/CrossDomain/02_ConvNeXtV2_Tiny_FULL_EVAL.ipynb).
3. DINOv2 ViT-B/14 — [real](../notebooks/Training/FinalRuns/03_DINOv2_ViTB14_Real_FULL.ipynb), [synthetic/mixed](../notebooks/Training/FinalRuns/03_DINOv2_ViTB14_Synthetic_Mixed_FULL.ipynb), [inference](../notebooks/Inference/CrossDomain/03_DINOv2_ViTB14_FULL_EVAL.ipynb).
4. VMamba Tiny S2L5 — [real](../notebooks/Training/FinalRuns/04_VMamba_Tiny_S2L5_Real_FULL.ipynb), [synthetic/mixed](../notebooks/Training/FinalRuns/04_VMamba_Tiny_S2L5_Synthetic_Mixed_FULL.ipynb), [inference](../notebooks/Inference/CrossDomain/04_VMamba_Tiny_S2L5_FULL_EVAL.ipynb).
5. PanDerm Base — [real](../notebooks/Training/FinalRuns/05_PanDerm_Base_Real_FULL.ipynb), [synthetic/mixed](../notebooks/Training/FinalRuns/05_PanDerm_Base_Synthetic_Mixed_FULL.ipynb), [inference](../notebooks/Inference/CrossDomain/05_PanDerm_Base_FULL_EVAL.ipynb).
6. EfficientNet-B0 — [provided real-training notebook: check mode flag](../notebooks/Training/FinalRuns/06_EfficientNetB0_Provided_Training.ipynb), [synthetic/mixed](../notebooks/Training/FinalRuns/06_EfficientNetB0_Synthetic_Mixed_FULL.ipynb), [inference](../notebooks/Inference/CrossDomain/06_EfficientNetB0_FULL_EVAL.ipynb).

**Do not substitute older planned variants** (EfficientNet-B3, ConvNeXt Tiny without V2, DINOv2 ViT-S/14) for the architectures in the actual 36-result table. The 12 FinalRuns files are source handoffs, **not 12 different model architectures**.

## Prompt and data contracts

- Six class folders under `prompts/`; authored design is 300 prompts/class, 210 train, 45 validation and 45 test, with disjoint prompt families. Five samples/prompt is an **intended** production setting, not a measured accepted-image count.
- Corrected generation notebooks: `03_*Generation*.ipynb`, `04_*LoRA*.ipynb` inside each of the six class directories.
- Legacy SDXL / textual inversion variants remain historical. Do not assume a single generator identity across all synthetic outputs.
- The source collection is [here](https://www.kaggle.com/datasets/shanmukhadattaboda/facial-skin-conditions-real-image-collection); the processed real dataset is [here](https://www.kaggle.com/datasets/shanmukhadattaboda/facial-dermatology-image-dataset).
- The synthetic diagnostic test (reported 1,350 images, 225/class) must be distinguished from train-family synthetic generation candidates and a generation production total.

## Where results actually live

- [36 evaluations CSV](../reports/experiments/2026-11-cross-domain/metrics_36_evaluations.csv)
- [18-row model comparison](../reports/experiments/2026-11-cross-domain/six_model_comparison.csv)
- [Class-wise support/P/R/F1](../reports/experiments/2026-11-cross-domain/per_class_metrics.csv)
- [Real-test reproduction check](../reports/experiments/2026-11-cross-domain/real_test_reproduction_check.csv)
- [Full reported JSON](../reports/experiments/2026-11-cross-domain/full_source_metrics.json)
- [Audit report](../reports/experiments/2026-11-cross-domain/FINAL_CROSS_DOMAIN_AUDIT.md)

**Missing paper evidence:** source-classifier experiment outputs, controlled metadata/border disease classifier outputs, genuine training histories for plotted learning curves, per-image probability files for paired CIs/calibration replay, independent-source label audit, independent seed replications, actual permission-reviewed generated image panels. Do not publish fabricated versions of those artifacts.

## Paper figure regeneration

[Evaluation notebook 09](../notebooks/Evaluation/09_CrossDomain_Reported_Results_Paper_Figures.ipynb) reads the committed 36-row result CSV and writes plots/summary CSVs without a GPU. It intentionally does **not** fabricate training histories, prediction-level uncertainty or disease provenance.

## New manuscript completion notebook (not executed)
[Paired grouped bootstrap scaffold](../experiments/paper_completion/03_paired_statistics/12_Paired_Cluster_Bootstrap_NOT_RUN.ipynb) is designed for the original private 18-checkpoint by 1,457-image real-test prediction rows. It validates input alignment and computes paired clustered intervals once actual files are attached; it contains **no saved empirical outputs**. Other future audit protocols and intentionally blank result tables live in [paper completion](../experiments/paper_completion/README.md).

## Exact first action and historical prediction alignment

The authoritative [final handoff](../experiments/paper_completion/START_HERE_FINAL_CHECK.md) documents which original Kaggle artifacts must be recovered. The original cross-domain notebooks save `relative_path,true_label,pred_label` per image; the private [adapter](../experiments/paper_completion/00_prepare_real_prediction_rows.py) verifies the Kaggle 069 six-digit image-ID filename prefix against the original `10_frozen_real_split_manifest.csv` (`image_id,group_id,class,split`) before generating a long-form aligned prediction file for the notebook. Real Kaggle execution is **not** yet verified; no artifact may be reconstructed from aggregate F1 alone.
