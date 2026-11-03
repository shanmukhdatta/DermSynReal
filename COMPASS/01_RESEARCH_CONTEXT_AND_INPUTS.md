# 01 — Research context, completed work, and the input contract

## A. What the repo actually contains

The current DermSynReal repository records work on **six-class facial skin image classification** (not dermoscopy segmentation) with checkpoint class order:

**Acne, Fungal_infection, Hyper_Pigmentation, Normal_Skin, Skin_cancer, Vitiligo.**

1. Real-image collection and grouped duplicate screening, with a protected real train/validation/test workflow. The real test has **1,457** recorded images. Original patient identity, source provenance and clinical-label validity **are not yet independently established**.
2. Prompt bank in [prompts/Acne/01_Acne/](../prompts/Acne/01_Acne/), Stable Diffusion 2.1, Acne LoRA training/inference notebooks and other class-specific generation experiments. The recorded Acne LoRA **10-step smoke execution** confirms reload/output for the smoke path, not necessarily the later FULL checkpoint.
3. Synthetic merging, review, prompt-disjoint splitting and exact duplicate controls in [synthetic preprocessing](../notebooks/Preprocessing/Synthetic_Data/README.md). Generation labels are **prompt-assigned**.
4. Trained-run notebook families and reported checkpoint outcomes for **ResNet-50, EfficientNet-B0, ConvNeXt V2 Tiny, DINOv2 ViT-B/14, VMamba Tiny S2L5 and PanDerm Base**; original heavy checkpoint files live in Kaggle artifacts, not Git.
5. **36 published cross-domain metric records**, internally checked for arithmetic/structure; 12/18 prior real-test checkpoint summaries reproduced exactly and six have small discrepancies. This is *not* independent clinical/source validation.

Historical real-test macro-F1 (real-only -> mixed): PanDerm **0.9851 -> 0.9728**; DINOv2 **0.9791 -> 0.9785**; VMamba **0.9594 -> 0.9604**; ConvNeXt **0.9593 -> 0.9522**; ResNet-50 **0.9551 -> 0.9522**; EfficientNet **0.9403 -> 0.9345**. These are descriptive historical results, **not a reason to tune COMPASS using test data**, and do not prove why changes occur. See [the prior audit](../reports/experiments/2026-11-cross-domain/FINAL_CROSS_DOMAIN_AUDIT.md).

## B. Real images -> generator -> synthetic candidates

The intended lineage is:

~~~text
Real TRAIN images -> training-only Acne LoRA adaptation
                              |
Acne structured prompts -> SD 2.1 base + compatible LoRA -> generated images
                              |
                  image-level provenance manifest
                              |
       human QA + rights + train-prompt partition + leakage audit
                              |
                    COMPASS candidate pool P
~~~

This lineage must be **checked against actual generation manifests and checkpoints**, not assumed merely because notebook code exists.

The **300 Acne prompts** have exactly **210 train / 45 val / 45 test** prompt assignments in the checked CSVs; each currently requests **5 images per prompt**. Thus the *planned* 1,500 total would contain at most **1,050 from train-partition prompts** if all were generated once, with 225 val and 225 test generations. Other runs may change the counts; **derive eligible n from the image manifest**, not multiplication. Keep all held-out prompt families out of selection/training.

The repository also has a *separate* combined six-class synthetic diagnostic test of **1,350 images (225 per class)**. Never confuse that set with candidate augmentation data.

## C. Inputs to freeze, before any COMPASS code executes

| Symbol | Input and origin | Acceptance evidence |
| --- | --- | --- |
| R | real six-class training; processed Kaggle dataset | split + image hashes, IDs, sources and class map |
| V_score | real validation data for gradients and scoring | group-disjoint split, all six classes nonempty |
| V_tune | real validation data for selection/hyperparameter and checkpoint decisions | separate from V_score by defensible groups |
| T | existing real final test | immutable; **not** consulted for new model or method selection |
| T_external | independent licensed, appropriately labeled real-source data if obtainable | independent source and no overlap |
| P | accepted train-family generated Acne images | image SHA, valid path, prompt family and split, adapter ID, seed, QA and license |
| theta0 | real-only ResNet-50 FULL checkpoint | SHA, six-class head order, transforms, correct state dict and logits |
| Models | previous FinalRuns and checkpoint artifacts | reproducible initialization, optimizer, schedule and evaluation |
| Code | versioned COMPASS implementation | Git commit, configs and runtime versions logged |

**Important:** if the reference checkpoint was selected on all original validation images, splitting V_score/V_tune afterward does not remove that dependence. Disclose a pilot that uses it, and use a scoring-checkpoint protocol independent of the relevant validation pool for stringent final evidence.

## D. Hypotheses we will test

- H1: first-order real-validation gradient alignment predicts *some* measured benefit from adding eligible synthetic candidates.
- H2: matrix-aware selection at the same k beats scalar top-k and random.
- H3: penalizing predicted negative effects on five other classes adds a measurable gain over class-balanced CDVM-style selection.
- H4: a genuine non-Acne-class-mean orthogonal projection contributes additional useful signal.
- H5: positive findings persist over seeds, budgets and at least some other model families.

All are hypotheses, not conclusions.

## E. Existing code paths to reuse

- [Acne generation README](../notebooks/Generation/Acne/README.md), including compatibility warnings.
- [Acne prompt bank](../prompts/Acne/01_Acne/acne_001_100.csv) with phenotype, morphology, family and split.
- [Real preprocessing](../notebooks/Preprocessing/Real_Data/00_Facial_Real_V2_Kaggle_Start_Here.ipynb).
- [Accepted synthetic pool guidance](../notebooks/Preprocessing/Synthetic_Data/README.md).
- [ResNet real-only training](../notebooks/Training/FinalRuns/01_ResNet50_Real_FULL.ipynb).
- [ResNet synthetic/mixed training](../notebooks/Training/FinalRuns/01_ResNet50_Synthetic_Mixed_FULL.ipynb).
- [All six inference/evaluation notebooks](../notebooks/Inference/README.md).
- [Reporting/evaluation utilities](../src/dermsynreal/evaluation.py).

**What is not present:** verified on-GitHub COMPASS source code, an executed COMPASS selection, verified candidate pixel pool or independent class-label audit. This folder specifies how to create those in future work.
