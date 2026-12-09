# DermSynReal — Facial Dermatology, Synthetic Images & Cross-Domain Evaluation

**Six-class facial skin-image classification with real-only, synthetic-only and mixed training.**

This is a **research repository**, not a clinical diagnostic system. The six labels describe the collected dataset taxonomy; they are **not equivalent to dermatology-confirmed diagnoses**. Particular caution is required for the broad `Skin_cancer`, `Fungal_infection`, and `Normal_Skin` labels.

**Research extensions snapshot (9 December 2026):** [results, notebooks and evidence ledger](Research_Extensions/README.md). P00 verified all 18 checkpoint artifacts and 36 original evaluation exports; P01 completed the scoped DINOv2/ConvNeXt V2 shortcut study; P02 completed pixel-domain probes; P04 completed grouped statistical, calibration and error analyses; P05 completed fixed ensembles and test-image recognizability. P03 representation-quality results are pending. Validation-based analyses cover two architectures only. These are research findings on frozen benchmark splits, not clinical validation or proof of patient independence.

**Historical benchmark status (3 November 2026):** all six architectures have training-run artifacts and **36 cross-domain evaluation records** (six models × three checkpoint regimes × two test domains). The published tables have passed **internal arithmetic and structural verification**, not independent image-/checkpoint-level replication. **Clinical-label audit, real-data shortcut/confounding audit, real-versus-synthetic source-classifier audit, and independent-source validation remain outstanding.**

## Research question

How does training on real, generated, or mixed facial dermatology images affect six-class classification when evaluated on held-out images from **both** domains? Which disease categories and visual acquisition artifacts limit generalization?

The tested conditions are:
- **Real-only:** fine-tune using the frozen real training partition.
- **Synthetic-only:** train on the separately prepared synthetic training set.
- **Mixed:** combine the real training and synthetic training images.
  
Checkpoints are selected using validation data; the test sets must not be used for model selection or generation tuning.

## Datasets and fixed evaluation

| Dataset | Kaggle reference | Test size | Notes |
|---|---|---:|---|
| Real, processed | [Facial Dermatology Image Dataset](https://www.kaggle.com/datasets/shanmukhadattaboda/facial-dermatology-image-dataset) | **1,457** | Group-aware train/validation/test preprocessing; identity and clinical-provenance audit still needed |
| Synthetic, processed | Kaggle input slug: `facial-dermatology-synthetic-image-dataset` | **1,350** | 225 per class; labels originate from generation assignments |
| Real source collection | [Facial Skin Conditions Real Image Collection](https://www.kaggle.com/datasets/shanmukhadattaboda/facial-skin-conditions-real-image-collection) | — | Raw collection, not an independent clinical ground-truth set |

**Class order used in checkpoints:** `Acne`, `Fungal_infection`, `Hyper_Pigmentation`, `Normal_Skin`, `Skin_cancer`, `Vitiligo`.

Real test class supports: **216 / 87 / 148 / 429 / 232 / 345**. Synthetic test: **225 each**. Real-test split manifest SHA-256 (as *reported* by evaluators): `88ed3b65795a8e24a9c63e37c06d29a82545419925dae7f618cf8a271eac7d8d`. Synthetic-test: `d7feb38b92e6830d7d44e2c2da17e51f0a267815524057d68d56f8d8c48c8df7`. These are **manifest hashes**, not cryptographic proof that all underlying images were independently validated.

## Results: held-out macro-F1

| Architecture | Real-only → Real | Real-only → Synthetic | Synthetic-only → Real | Synthetic-only → Synthetic | Mixed → Real | Mixed → Synthetic |
|---|---:|---:|---:|---:|---:|---:|
| **PanDerm Base** | **0.9851** | 0.5791 | 0.7181 | **0.9742** | 0.9728 | 0.9712 |
| **DINOv2 ViT-B/14** | 0.9791 | 0.5952 | 0.7084 | 0.9606 | 0.9785 | 0.9673 |
| **VMamba Tiny S2L5** | 0.9594 | 0.6156 | 0.6730 | 0.9519 | **0.9604** | 0.9563 |
| **ConvNeXt V2 Tiny** | 0.9593 | 0.5022 | 0.6782 | 0.9470 | 0.9522 | 0.9334 |
| **ResNet-50** | 0.9551 | 0.5575 | 0.6765 | 0.9266 | 0.9522 | 0.9379 |
| **EfficientNet-B0** | 0.9403 | 0.5707 | 0.6410 | 0.9070 | 0.9345 | 0.8985 |

**Descriptive mean across the six architectures:**
- Real-only training: **0.9630 real-test** vs **0.5700 synthetic-test** macro-F1.
- Synthetic-only training: **0.6825 real-test** vs **0.9445 synthetic-test**.
- Mixed training: **0.9584 real-test** vs **0.9441 synthetic-test**.

The results show **strong domain dependence**. Mixed training gives strong results on both tests, but compared with real-only training it slightly lowers **real-test** macro-F1 for five architectures; VMamba shows a small positive change. Differences in class balance between test domains also affect comparisons. **These numbers do not establish why performance differs**, prove the absence of leakage, or support clinical use.

**Reproducibility note:** **12/18** real-test checkpoints reproduced their previously recorded macro-F1 exactly. Six differed slightly (absolute change at most ~0.0021) and require comparison of preprocessing and image-level predictions before being called exact reproductions. The metrics JSON provides reported AUROC, Brier and calibration values, but these cannot be recalculated without per-image probability files.

Sources: [full 36-row CSV](reports/experiments/2026-11-cross-domain/metrics_36_evaluations.csv) · [18-row comparison](reports/experiments/2026-11-cross-domain/six_model_comparison.csv) · [classwise CSV](reports/experiments/2026-11-cross-domain/per_class_metrics.csv) · [reproduction check](reports/experiments/2026-11-cross-domain/real_test_reproduction_check.csv) · [full reported metrics JSON](reports/experiments/2026-11-cross-domain/full_source_metrics.json) · [verification report](reports/experiments/2026-11-cross-domain/FINAL_CROSS_DOMAIN_AUDIT.md).

## Code organization

```text
notebooks/
  Preprocessing/
    Real_Data/                  # frozen real image grouping and split
    Synthetic_Data/             # generated image merge, group split, QC
  Generation/
    Acne/ Fungal_Infection/ Hyperpigmentation/
    Normal_Skin/ Skin_Cancer/ Vitiligo/
                               # original notebooks and corrected SD2.1/LoRA variants
  Training/
    FinalRuns/                  # per-model real and synthetic/mixed run notebooks
  Inference/
    CrossDomain/               # six final checkpoint-to-two-domain notebooks
  Evaluation/                  # analysis, morphology QA, calibration and audit templates
reports/
  experiments/2026-11-cross-domain/
                               # aggregate metrics and verification documentation
docs/                          # research protocol, known limitations and next audits
paper/                         # working manuscript; not a clinically validated result
prompts/                       # structured generator prompt banks
src/dermsynreal/               # reusable pipeline and analysis code
```

Start with [notebook index](notebooks/README.md), [the six cross-domain evaluators](notebooks/Inference/README.md), [training final-run index](notebooks/Training/FinalRuns/README.md), [corrected generation index](notebooks/Generation/CORRECTED_NOTEBOOKS_INDEX.md), and [research status](docs/RESEARCH_STATUS_2026-11.md).

Older exploratory notebooks, prompt data, architecture experiments and manuscript drafts are **retained for traceability**. The `FinalRuns` and `CrossDomain` subdirectories identify the current research handoff; they do **not** imply every Kaggle environment/extension will run unchanged.

## Recommended reproduction sequence

1. Read [the protocol](docs/RESEARCH_PROTOCOL.md) and [real preprocessing](notebooks/Preprocessing/Real_Data/README.md). Use only authorized and appropriately licensed imagery. Audit clinical labels before diagnosis-related interpretation.
2. Load the prepared Kaggle real/synthetic datasets and **preserve their frozen splits**; review the group assignment and source provenance. Do not resplit per architecture.
3. Inspect the [generation/LoRA notebook index](notebooks/Generation/CORRECTED_NOTEBOOKS_INDEX.md); LoRA adaptation must exclude validation/test images. Treat generated class labels as intended prompts, not adjudicated diagnoses.
4. Inspect the [training notebooks](notebooks/Training/FinalRuns/README.md). Run only with the same model, checkpoint class order, transforms and split definitions; keep training-only augmentation separate.
5. Attach all **three FULL checkpoints** for the architecture plus both image datasets. Run the matching notebook from [CrossDomain](notebooks/Inference/CrossDomain/) for **six** evaluations (three × two). Run checkpoint/forward preflight first.
6. Download all per-image prediction/probability files from Kaggle for private reproducibility audits. Public GitHub contains **aggregates** and no patient images/identifiers.

**VMamba note:** this repository includes the forward-only selective-scan CUDA inference repair because backward-kernel compilation failed on a Kaggle CUDA 13 runtime. It retains the official saved weights and tests the backend before full evaluation. A working extension in one runtime does not guarantee binary compatibility across CUDA/PyTorch versions.

## Research checks still required

- Real dataset confounding: image source versus disease correlation, metadata-only classification, background/border-only tests, patient and near-duplicate leakage, modality and class-definition review.
- Real-versus-synthetic source classification: disease-matched splits, group-/prompt-disjoint train/test, metadata/border controls and suitable independent generation sources.
- Reconcile six non-identical real-test re-evaluations by comparing transforms/checkpoint SHA and per-image predictions.
- Validate uncertainty with paired/group bootstrap and repeat seeds when resources permit; assess calibration from original logits/probabilities.
- Independent clinical/source-held-out evaluation and independent label review. **Not yet complete.**

See [audit plan](docs/NEXT_AUDITS.md).

## Ethics, privacy and licensing

No private patient images, source identifiers, patient-level metadata, trained model weights, Kaggle runtime secrets, or unreviewed raw image predictions are committed. An uploader-selected Kaggle license does **not** establish that third-party photographs are appropriately licensed or consented. Do not assume model accuracy implies clinical reliability. Research is exploratory, not a medical device or diagnostic recommendation.

## Final research handoff (4 November 2026)

**[START HERE — final execution checklist](experiments/paper_completion/START_HERE_FINAL_CHECK.md)**: first verify actual Kaggle outputs and hashes, then use the validated inference-to-frozen-manifest bridge to prepare grouped per-image predictions. The four manuscript-completion experiments remain pending. This is not a declaration of publication readiness.

## Paper source and evidence status

Current compiled LaTeX sources are in [paper/compiled_sources](paper/compiled_sources/README.md) (revised 6-page short form and 19-page extended form); the [older pre-results manuscript](paper/manuscript/README.md) is kept for historical traceability only. The current papers reflect the reported 36-evaluation grid while identifying unfinished clinical/provenance and statistical audits. **Neither publication readiness nor medical diagnostic validity is claimed.**


## Paper and final research evidence (November 2026)

**This repository is the DermSynReal cross-domain empirical project.** Its core study is six dermatology classes × six classifier architectures × real-only/synthetic-only/mixed training × real/synthetic held-out test = **36 reported evaluations**. The older pre-results LaTeX protocol under `paper/manuscript/` is historical and must not be submitted as the measured results manuscript.

- [Compile-ready LaTeX and paper figures](paper/compiled_sources/README.md) — exact sources for short and extended PDFs.
- [Short empirical manuscript](paper/2026_cross_domain/SHORT_MANUSCRIPT.md) — concise result-grounded research narrative.
- [Extended methodology and evidence](paper/2026_cross_domain/EXTENDED_METHODOLOGY.md) — complete workflow, limitations and reproducibility details.
- [Notebook and evidence index](docs/NOTEBOOK_AND_EVIDENCE_INDEX.md) — links to six generation branches, real/synthetic preprocessing, all 12 final training notebooks, six final cross-domain inference notebooks and aggregate evidence.
- [Paper-facing results README](reports/experiments/2026-11-cross-domain/PAPER_RESULTS_README.md) — full six-by-six macro-F1 grid and exact CSV sources.
- [Section-by-section paper gap audit](docs/MANUSCRIPT_GAP_AUDIT_2026-11-04.md) — what was missing and what was revised.
- [Blank experiment workspaces](experiments/paper_completion/README.md) — four planned studies, empty CSV results, evidence ledger and unexecuted statistics notebook.
- [Four remaining manuscript evidence gates](docs/FINAL_MANUSCRIPT_COMPLETION_GATES.md) — PENDING status for source/class confounding, grouped statistics and independent external evaluation.

**Status distinction:** 36 aggregated records passed internal arithmetic/structural audits; this does not prove clinical label validity, source-independent generalization or exact checkpoint-level reproduction. Do not invent loss curves, generated-photo examples, confusion matrices or statistical significance from aggregate reports. Both manuscript lengths describe **one DermSynReal scientific study**, not two separate original submissions.
