# Measured results and what they mean

**As of 2026-11-04.** Cross-domain sources are the repository's [36-evaluation CSV](../reports/experiments/2026-11-cross-domain/metrics_36_evaluations.csv), [per-class CSV](../reports/experiments/2026-11-cross-domain/per_class_metrics.csv) and [formal audit](../reports/experiments/2026-11-cross-domain/FINAL_CROSS_DOMAIN_AUDIT.md). The overnight-audit results below come from the user's **executed** private ZIP `DERMSYNREAL_4_WORK_OVERNIGHT_AUDIT_RESULTS.zip`, not from an invented run.

## Macro-F1 across the two fixed test domains

| Architecture | Real-only→Real | Real-only→Synthetic | Synthetic-only→Real | Synthetic-only→Synthetic | Mixed→Real | Mixed→Synthetic |
|---|---:|---:|---:|---:|---:|---:|
| PanDerm Base | **0.9851** | 0.5791 | 0.7181 | 0.9742 | 0.9728 | 0.9712 |
| DINOv2 ViT-B/14 | 0.9791 | 0.5952 | 0.7084 | 0.9606 | 0.9785 | 0.9673 |
| VMamba Tiny S2L5 | 0.9594 | 0.6156 | 0.6730 | 0.9519 | **0.9604** | 0.9563 |
| ConvNeXt V2 Tiny | 0.9593 | 0.5022 | 0.6782 | 0.9470 | 0.9522 | 0.9334 |
| ResNet-50 | 0.9551 | 0.5575 | 0.6765 | 0.9266 | 0.9522 | 0.9379 |
| EfficientNet-B0 | 0.9403 | 0.5707 | 0.6410 | 0.9070 | 0.9345 | 0.8985 |

| Checkpoint training | Mean real-test macro-F1 | Mean synthetic-test macro-F1 |
|---|---:|---:|
| Real-only | **0.9630472** | 0.5700440 |
| Synthetic-only | 0.6825415 | **0.9445262** |
| Mixed | 0.9584151 | 0.9441149 |

**Main observational result:** synthetic-only models average **0.6825** macro-F1 on real compared with **0.9445** on synthetic; real-only models average **0.9630** on real and **0.5700** on synthetic. Mixed lowers mean real-test macro-F1 relative to real-only by **~0.00463** (five models lose a little, VMamba gains ~0.000958). **No statistical significance has been established.** Synthetic-only→real hyperpigmentation mean class F1 **~0.3344** and real-only→synthetic fungal infection mean class F1 **~0.3444** motivate morphology review.

## Executed four-stage overnight Kaggle audit

| Finding | Measured result | What is and is not supported |
|---|---:|---|
| Four stages finished | 4/4, ~57 min | Execution completed; not scientific clearance |
| Dataset inventory | 9,785 real, 8,980 synthetic | Synthetic = 6,282 train / 1,348 val / 1,350 test |
| All images decoded | 0 unreadable | No proof of diagnostic correctness |
| Original real file SHA match | 9,785/9,785 | Strong historical byte consistency |
| Exact/pixel cross-split duplicates | 0 for real; 0 for synthetic | No proof of patient independence |
| Original real visual groups across splits | 0 | Frozen preprocessing succeeded for detected groups |
| Alternative pHash cross-split screen | 2,192 at distance ≤8; 77 closer at ≤5 | **Candidate pairs**, not confirmed overlap; uses different pHash method |
| Six-way real disease prediction from acquisition metadata | **macro-F1 0.689770** (accuracy 0.655456; balanced accuracy 0.690401) | Availability of nonclinical shortcut info, not proof original six models use it |
| Binary real-vs-synthetic from metadata | **AUROC 1.000** | Real is JPEG and synthetic PNG: trivial format separation |
| Binary source detector from low-res full pixels | **AUROC 0.843866** | Source/domain distinguishability, still not causal artifact proof |
| Binary source detector from outer-border crop | **AUROC 0.819139** | Border contains facial anatomy; not lesion-free background |

Metadata six-class **per-class F1** for Acne ~0.9658, Fungal ~0.9231, Skin Cancer ~0.9744; this deserves a **source–class correlation** investigation. On the actual audit, real acquisitions had nonuniform sizes; e.g. many Acne photos roughly 3112×3456 while Normal-Skin examples were 640×640.

### State of statistical and clinical evidence

36 reported records passed arithmetic/structural checks. **No original matched 36 per-image prediction arrays** were provided for an independent paired/group bootstrap. Six small repeated real-test discrepancies remain. Original site-level provenance, patient IDs, clinical adjudication, synthetic morphology panel, external independent real-source evaluation, and genuine repeated seeds remain **unverified**.

| Future result | Measured value | Evidence filename / Kaggle run |
|---|---|---|
| Standardized-vs-blurred CNN source-classifier AUROC | **TBD** | |
| Original-method pHash reconciliation | **TBD** | |
| Original six classifiers' source/region shortcut sensitivity | **TBD** | |
| Blinded six-class synthetic morphology/label review | **TBD** | |
| Matched paired real-test CI | **TBD** | |
| New synthetic-quality/morphology intervention real-test macro-F1 | **TBD** | |

Do **not** claim that diffusion artifacts caused the gap or that real-data disease models cheated: current findings support plausible hypotheses only.
