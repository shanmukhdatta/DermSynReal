# DermSynReal — Extended methodology, experimental evidence and remaining validation

**Expanded version of the DermSynReal empirical manuscript.** This is **not** a separate selection-method paper and it must not be double-submitted as a substantively duplicated publication. Cite the existing public [repository](https://github.com/shanmukhdatta/DermSynReal). Dates, author list, venue and final ethics declaration require verification.

## The hypothesis being studied
The dataset and generator do not define the same image-generating distribution. An image classifier can learn strong class-conditioned statistical regularities in one domain without learning features that transfer into another domain. Our study operationalizes this distinction through a *factorial evaluation of saved checkpoints*: six model identities × three training data regimes × two fixed test domains. The primary outcome is six-class macro-F1, not image realism or apparent identity retention.

## Acquisition and preprocessing of real photographs
The raw Kaggle collection had 9,791 source files across six disease/normal folders. The executed Kaggle 069 workflow checked decoding and file integrity, compared SHA-256 and decoded pixels for exact reuse, used flip-aware perceptual hashes and ImageNet ResNet-50 embeddings to propose near-duplicate pairs, joined linked candidates into Union–Find similarity groups, quarantined six conflicting-label images and assigned whole groups to fixed train/validation/test partitions. Recorded run: **9,785 eligible files; 7,428 final groups; train 6,908; validation 1,420; test 1,457; embedding cosine threshold 0.90; seed 42**. A group is a visually connected component, not a confirmed patient ID. The original source, rights and diagnoses remain inadequately validated for a clinical claim. The 161-file acne similarity component in the original preprocessing notes deserves manual reinspection.

For formalization, a real-image record has the fields `image_id, image_path, class_label, original_source, sha256, similarity_group, frozen_partition`. The necessary integrity condition is that one content hash or one recorded similarity group cannot cross train/validation/test. This protects known image reuse, not latent identity or source leakage.

## Prompt construction, LoRA adaptation and synthetic QC
The separate six-class generator branches contain original inference, full LoRA training and corrected final SD2.1 generation variants. The prompt collection contains intended morphological descriptions (condition, visible configuration, facial region, severity or extent, lighting, pose and background), and generic disease-name counterparts. Each category has a 300-record prompt bank assigned 210 train / 45 validation / 45 test prompts with disjoint prompt families. Under five images per prompt, 1,500 per category is a **nominal design**, split as 1,050/225/225 candidates—not a measured approved dataset count. Actual physical outputs, rejection rates, rank/learning-rate steps and adapter hashes must be extracted from generation manifests.

A generator produces `x = G(base weights, optional class LoRA, prompt, seed, sampler)`. LoRA adds a low-rank update `W' = W + BA` to chosen generator layers. Only eligible frozen real train images can adapt the LoRA; train and synthetic holdout prompt families cannot overlap. Synthetic preprocessing combines only *reviewed* manifests, checks actual bytes and decoded-image hashes, preserves each `model_id/adapter_id/prompt_family_id/partition`, and produces family-disjoint partitions. The separate synthetic test has 1,350 prompt-labeled files (225/class). A generated label is an intended visual prompt, not medical proof. Historical SDXL normal-skin and concept/conditioning variants must not be silently pooled into an SD2.1-only causal comparison.

## Why precisely six model families?
ResNet-50 provides a residual CNN baseline; EfficientNet-B0 evaluates a lightweight scaled CNN; ConvNeXt V2 Tiny evaluates a modern convolutional representation; DINOv2 ViT-B/14 tests large self-supervised transformer features; VMamba Tiny S2L5 tests state-space visual modeling; PanDerm Base tests dermatology-oriented pretrained features. They span architecture and pretraining inductive biases, but the comparison does not isolate architectural causes because pretraining datasets, input sizes and fine-tuning constraints differ. Each model has a distinct real-only and synthetic/mixed notebook handoff and a matching inference notebook. The VMamba recorded inference required official selective-scan CUDA forward support. Use the original checkpoint-specific transforms and strict class-map loading.

## Training and inference
The three regimes are: (1) *real-only*—train on the fixed real training partition, (2) *synthetic-only*—train on the eligible synthetic train partition, and (3) *mixed*—train on a configured combination of both. For each saved architecture checkpoint, evaluate **the same weights** on the real and synthetic frozen tests. Multiclass cross-entropy trains a six-output classifier; checkpoint selection must occur on validation, never test. The evaluation reports macro-F1 separately on each domain plus class-wise precision/recall/F1, support, checkpoint and manifest hashes. Preserve optimizer, batch size, learning rate, epochs, trainable layers, seed, normalization and full checkpoint revision from original run evidence before claiming exact reproduction. The repo notebooks contain source, but not executed output cells.

## Reproduced results and arithmetic status
The public [cross-domain result CSV](../../reports/experiments/2026-11-cross-domain/metrics_36_evaluations.csv) contains 36/36 distinct model–training–domain combinations. The [paper results guide](../../reports/experiments/2026-11-cross-domain/PAPER_RESULTS_README.md) prints the complete macro-F1 matrix. Each real-test record has 1,457 examples and class supports 216/87/148/429/232/345; each synthetic-test record has 1,350 examples and 225 per class. Descriptive architecture means:

| Training | Real-test F1 | Synthetic-test F1 |
|---|---:|---:|
| Real-only | 0.9630 | 0.5700 |
| Synthetic-only | 0.6825 | 0.9445 |
| Mixed | 0.9584 | 0.9441 |

Real-test mixed minus real-only point estimates: PanDerm **−0.0123**, DINOv2 **−0.0006**, VMamba **+0.0010**, ConvNeXt V2 **−0.0071**, ResNet-50 **−0.0029**, EfficientNet-B0 **−0.0058**. These are descriptive deltas across saved checkpoints, not confidence intervals. Structural checks confirm all combinations and class supports; aggregated per-class P/R/F1 recomputes. 12/18 real-test checkpoint comparisons match earlier summaries exactly; six differ slightly, at most approximately 0.0021. Calibration and AUROC from the reported JSON were *not* independently recomputed.

## Interpretation versus causation
The high synthetic-only→synthetic mean (0.9445) and lower synthetic-only→real mean (0.6825) support a *performance asymmetry*. Real-only models show the reverse pattern. The gap does not by itself prove synthetic samples lack clinically meaningful morphology: image style, label validity, source-specific cues, training recipe or split independence could explain some or all of the difference. Mixing real and synthetic preserves strong within-domain results but does not reliably exceed the strong real-only internal benchmark. A direct causal test requires source-controlled interventions.

## Four outstanding experiments—explicitly NOT RUN
**A. Source/label and reproduction audit.** Check original dataset provenance, image permissions, clinical class consistency, large similarity components and the six original-versus-repeated real-test metric discrepancies. Produce a checked log and checkpoint/transform diffs.

**B. Source and metadata/border shortcut study.** Disease-balanced binary real-versus-synthetic classifier with grouped/prompt-family holdout; metadata-only disease classification; border/background-only controls; optional skin region ablation with mask artifact control. Report balanced accuracy, AUROC, classwise errors and independent holdout confidence intervals. These source models are *planned*, not finished.

**C. Paired uncertainty and repeat-seed analysis.** Obtain genuine per-image predictions/probabilities for all real-test checkpoint pairs, resample entire similarity groups jointly to compute paired macro-F1 differences, recompute calibration, and rerun selected matched training seeds. Do not substitute an unpaired t-test over models for a paired image-based contrast.

**D. Independent external source.** Acquire a legally usable, independently collected and independently reviewed real image cohort; freeze class mapping, exclusions and denominators first. Report unsupported classes rather than silently broadening the taxonomy.

The paper cannot report training curves, synthetic sample galleries or confusion matrices until actual underlying experiment files have been recovered and reviewed. Any added illustration must clearly say *schematic*, not experiment output.

## Reproducibility and governance
Official source inventories: [Notebook map](../../docs/NOTEBOOK_AND_EVIDENCE_INDEX.md), [Training handoff](../../notebooks/Training/FinalRuns/README.md), [Inference handoff](../../notebooks/Inference/README.md), [Generation correction index](../../notebooks/Generation/CORRECTED_NOTEBOOKS_INDEX.md), [Audit](../../reports/experiments/2026-11-cross-domain/FINAL_CROSS_DOMAIN_AUDIT.md). Maintain original image rights, avoid committing private facial photos and logs, and do not promote Kaggle class folders to clinical diagnoses without validation.

## Research narrative and submission position
The defensible present contribution is an **auditable cross-domain characterization**, including negative or neutral effects of naive synthetic augmentation. The stronger future paper requires resolving source/label confounders and showing that the observed asymmetry persists under uncertainty analysis and, ideally, an independent real cohort. Short and extended versions are **alternative renderings of the same research**, not two independent contributions that can be published separately without venue permission.

**Selected literature:** Groh et al. (Fitzpatrick17k, 2021); Ward et al. (SCIN, 2024); Rombach et al. (latent diffusion, 2022); Hu et al. (LoRA, 2022); Ktena et al. (Nature Medicine 2024; DOI 10.1038/s41591-024-02838-6); Galanakis et al. (DermaFlux, MICCAI 2026); *Improving Clinical Reliability of Diffusion-Based Dermatology Image Synthesis Through Synthetic Note Alignment and Post-Generation Filtering* (2026); *A systematic review of generative artificial intelligence techniques for synthetic medical image datasets* (CMPB 2026).
