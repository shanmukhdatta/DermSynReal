# DensemVL — complete research handoff for DermSynReal

**Snapshot:** 2026-11-04. **Purpose:** preserve the experimental record, current evidence, canonical code locations, missing artifacts, and an executable path to a defensible research paper. This is a new documentation folder, **not** a replacement of the existing notebooks or manuscript.

## Start here

1. [STATUS_AND_REPOSITORY_AUDIT.md](STATUS_AND_REPOSITORY_AUDIT.md) — precise completed/reported/pending status; every repository notebook is indexed.
2. [DATA_COLLECTION.md](DATA_COLLECTION.md), [REAL_PREPROCESSING.md](REAL_PREPROCESSING.md), [SYNTHETIC_PREPROCESSING.md](SYNTHETIC_PREPROCESSING.md) — input sources, processing steps, counts, leakage controls.
3. [GENERATION.md](GENERATION.md), [LORA_TRAINING.md](LORA_TRAINING.md), [CLASSIFIER_TRAINING.md](CLASSIFIER_TRAINING.md), [EVALUATION.md](EVALUATION.md) — reproducible model code and methods.
4. [RESULTS.md](RESULTS.md) and [KAGGLE_EXECUTION.md](KAGGLE_EXECUTION.md) — measurements and executed Kaggle evidence.
5. [SOURCE_CONFOUNDING.md](SOURCE_CONFOUNDING.md), [STATISTICAL_ANALYSIS.md](STATISTICAL_ANALYSIS.md), [FUTURE_IMPLEMENTATION.md](FUTURE_IMPLEMENTATION.md) — evidence-driven next research.
6. [paper.md](paper.md) — paper-ready prose and an **eight-page maximum** layout, with unverified information clearly marked.
7. [OPEN_EVIDENCE.md](OPEN_EVIDENCE.md) — fillable ledger of missing run URLs, manifests, hyperparameters and clinical/source reviews.
8. [code/README.md](code/README.md) — paths to canonical code without maintaining duplicate divergent notebooks.

## Research contract

**Classes, in checkpoint order:** Acne; Fungal_infection; Hyper_Pigmentation; Normal_Skin; Skin_cancer; Vitiligo. Real processed Kaggle dataset: shanmukhadattaboda/facial-dermatology-image-dataset (train **6,908**, validation **1,420**, test **1,457**). Synthetic processed Kaggle dataset: shanmukhadattaboda/facial-dermatology-synthetic-image-dataset (train **6,282**, val **1,348**, test **1,350**, observed in executed audit).

**Six architectures:** ResNet-50; ConvNeXt V2 Tiny; DINOv2 ViT-B/14; VMamba Tiny S2L5; PanDerm Base; EfficientNet-B0. **Three checkpoint regimes:** real-only, synthetic-only and mixed. **Two fixed test domains:** real and synthetic. Six × three × two = **36 reported evaluation records**, not 36 training seeds.

## Evidence language

- **EXECUTED AUDIT:** an executed notebook and result ZIP were actually supplied (overnight four-work audit).
- **REPORTED RUN:** checkpoint/evaluation metrics and Kaggle run descriptions exist, but public GitHub omits actual execution outputs/weights.
- **CODE PRESENT:** source notebook is in GitHub, not proof of execution.
- **PENDING:** missing proof or planned new study; no result may be inferred.

This public repository is a research record, **not a medical device**. Dataset class names are not independently dermatologist-confirmed diagnoses. No patient-level independence, full licensing chain, clinical reliability, causal explanation of domain gap, or CVPR acceptance has been established.

**Privacy:** Do not commit private patient images, image-level inventory/hashes/paths, unredacted predictions, credentials, weights or source identity mappings. The existing repository outside DensemVL is intentionally untouched.
