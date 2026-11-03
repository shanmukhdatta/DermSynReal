# Draft manuscript — Diagnosing Real–Synthetic Generalization Gaps in Six-Class Facial Dermatology Classification

> **DRAFT, not submission-ready.** Research article for an **eight-page maximum** *including figures, tables and references*. Markdown does not have stable page dimensions; convert to the actual two-column conference template and verify PDF page count before submission. The existing LaTeX manuscript is retained at `paper/manuscript/`. Citation identifiers and all TBD result fields must be resolved from vetted sources before submission. Do not infer clinical validity, causal explanation or methodological novelty from the current numbers.

**Authors:** [TBD, owner to confirm]  
**Affiliations and contact:** [TBD]  
**Keywords:** facial dermatology; synthetic image generation; domain shift; diffusion models; LoRA; dataset shortcuts; source confounding.

## Abstract (target 150–180 words)

Synthetic facial dermatology images may help when annotated real photographs are scarce, but in-domain classifier accuracy need not imply cross-domain usefulness. We examine six-label classification for Acne, Fungal infection, Hyperpigmentation, Normal skin, Skin cancer and Vitiligo using six image architectures and three training regimes: real-only, synthetic-only and their mixture. We evaluate each saved checkpoint on frozen real and synthetic test sets, yielding 36 reported evaluations from 18 checkpoint configurations. Averaged across architectures, real-only models obtain **0.9630** macro-F1 on real test and **0.5700** on synthetic test, while synthetic-only models obtain **0.6825** on real and **0.9445** on synthetic test. Mixed models obtain **0.9584** and **0.9441**, respectively. A follow-up real-data audit identifies substantial nonclinical label predictability: metadata-only six-class prediction reaches **0.6898** macro-F1, whereas binary real-versus-synthetic metadata discrimination reaches AUROC **1.000** partly because file format differs systematically between datasets. These results document a marked domain gap and strong confounding potential, but do not yet identify causal shortcuts or prove clinical label correctness. We outline controlled morphology, source and calibration investigations needed to establish whether quality-controlled generation improves real generalization. **[Replace final sentence after validated intervention experiment.]**

## 1. Introduction

High reported accuracy on a curated medical-image dataset does not by itself demonstrate performance under a different acquisition setting. Models may exploit imaging modality, image dimensions, compression, background or dataset-source conventions correlated with labels. Generative systems have an additional challenge: synthetic images may be internally separable, yet omit clinically relevant variation or introduce patterns that are rare in real data. This motivates evaluating both *directions* of real–synthetic transfer on genuinely frozen held-out data.

Our study concerns six broad **dataset categories** of facial/skin images rather than dermatologist-confirmed clinical diagnoses. We construct a group-aware real dataset, prepare a separate synthetic image collection, and compare six classifier families across real-only, synthetic-only and mixed training. The fixed real and synthetic tests expose differences hidden by single-domain scores. We ask: (i) how large are these differences, (ii) what observable acquisition or synthesis confounds are present, and (iii) which controlled interventions, if any, improve real-world generalization?

The **currently supported contributions** are: (1) a reproducible six-architecture, three-regime, two-test descriptive evaluation; (2) an independently audited frozen real split with exact-hash/group checks; and (3) a source/metadata diagnostic demonstrating shortcut *availability*. These are observations and research infrastructure, **not a demonstrated new CVPR-level method**. A novel source-controlled or morphology-quality method, with matching ablations and external evaluation, would require additional results (Section 6).

## 2. Related work

**Dermatology image recognition.** Architectures evaluated here span conventional CNNs, modern convolutional features, self-supervised vision transformers, visual state-space models and dermatology-pretrained representations. Existing benchmark accuracy is sensitive to dataset shifts, acquisition context, label reliability and disease-specific populations. [Cite validated dermatology datasets, source bias and external validation studies; verify modality, dataset permissions and clinical coverage.]

**Image synthesis and adaptation.** Diffusion systems and low-rank adaptation are established tools for conditional image generation. Although medical-image synthesis can expand training data, intended prompt labels, perceptual plausibility and clinically correct disease morphology are distinct properties. [Cite verified Stable Diffusion 2.1, LoRA, dermatology synthesis and full-face generation references; do not assert that any particular pretrained skin adapter was used in every output.]

**Domain shift and shortcut detection.** Metadata-only controls, background/region restrictions, explicit acquisition-source strata, calibrated confidence and source-discriminator AUROC are diagnostic tools. A classifier distinguishing two domains is **not** proof that a disease model uses the same information. A controlled model intervention and genuine independent-source validation are needed for stronger conclusions. [Cite peer-reviewed shortcut learning and uncertainty-method papers.]

## 3. Dataset construction and preprocessing

### 3.1 Real collection and labels

The recorded collection contains **9,791 raw photographs** in six class folders. The frozen 2026-10-30 processing excluded six images from conflicting-label visual groups, leaving **9,785** eligible files. The source registry declares ACNE04, two vitiligo collections, two hyperpigmentation collections, Dermaicon/Google SCIN, ISIC and a normal-skin Kaggle collection; original-site identity for each individual image is **not** fully verified. The study may include acquisition- or anatomical-modality differences across broad classes. We do **not** treat the original folder label as a medically adjudicated diagnosis. See the public protocol and private source review checklist for future label/copyright approval.

### 3.2 Group-aware real split

We compute file SHA-256 and decoded-pixel hashes and match four orientations of a 64-bit perceptual hash (original, horizontal mirror, vertical flip and 180° rotation; threshold ≤5). Pretrained ResNet-50 embeddings provide another similarity criterion, with union–find connecting related images into visual components. Conflicting-label components are quarantined; a seeded class-aware allocation keeps each detected group within one split. The selected cosine threshold is **0.90**, seed **42**, and the final corpus contains **7,428 groups**. Counts are **6,908 train**, **1,420 validation**, **1,457 test**. Later executed auditing finds 9,785/9,785 historical SHA matches and no identical cross-split files/pixels or originally detected groups. These checks do not establish patient identity independence.

### 3.3 Generated corpus and prompt lineage

The project stores structured per-class generation and LoRA code built around Stable Diffusion 2.1, with older alternate generator pilots preserved. Images are assigned intended class and prompt-family metadata, then merged, reviewed/deduplicated and partitioned under a synthetic split protocol. The **observed final processed synthetic dataset** has **6,282 train**, **1,348 validation**, and **1,350 test** files (225 per class in test). These counts alone do **not** establish that the exact same generator/adapter was used for every file or that an original prompt-family ledger was independently checked. Accordingly, we treat generator-specific causal claims as provisional.

**Table 1 — Fixed evaluation supports**

| Test domain | Total | Acne | Fungal | Hyperpigmentation | Normal | Skin cancer | Vitiligo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Real | 1,457 | 216 | 87 | 148 | 429 | 232 | 345 |
| Synthetic | 1,350 | 225 | 225 | 225 | 225 | 225 | 225 |

## 4. Classification and evaluation protocol

We evaluate **ResNet-50, ConvNeXt V2 Tiny, DINOv2 ViT-B/14, VMamba Tiny S2L5, PanDerm Base and EfficientNet-B0**. For each architecture the saved checkpoint belongs to one of three training regimes: `real_only`, `synthetic_only`, and `mixed` (real + synthetic training partitions only). The repository preserves the corresponding original training notebooks, with architecture-specific progressive fine-tuning and validation-based checkpoint selection. **Actual run-specific optimizer/learning-rate, effective update-budget, seed and checkpoint SHA need to be extracted from private Kaggle run configs** before claiming fully budget-matched comparisons.

All 18 reported checkpoints are evaluated on each of the two fixed test sets, yielding 36 records. The primary metric is macro-F1, with accuracy, balanced accuracy, per-class precision/recall and calibration metrics as secondary reporting. The archived table was checked for unique keys, supports, manifest consistency and arithmetic; twelve of eighteen repeated real-test scores exactly match earlier summaries and six differ by at most 0.002061. The latter are unresolved until per-image prediction and transform checks.

## 5. Results

### 5.1 Cross-domain performance

**Table 2 — Macro-F1 of each checkpoint regime on real and synthetic test images**

| Model | Real→Real | Real→Synth | Synth→Real | Synth→Synth | Mixed→Real | Mixed→Synth |
|---|---:|---:|---:|---:|---:|---:|
| PanDerm Base | **.9851** | .5791 | .7181 | .9742 | .9728 | .9712 |
| DINOv2 ViT-B/14 | .9791 | .5952 | .7084 | .9606 | .9785 | .9673 |
| VMamba Tiny S2L5 | .9594 | .6156 | .6730 | .9519 | **.9604** | .9563 |
| ConvNeXt V2 Tiny | .9593 | .5022 | .6782 | .9470 | .9522 | .9334 |
| ResNet-50 | .9551 | .5575 | .6765 | .9266 | .9522 | .9379 |
| EfficientNet-B0 | .9403 | .5707 | .6410 | .9070 | .9345 | .8985 |

Across architectures, mean real-only macro-F1 is **0.9630 on real** versus **0.5700 on synthetic**, while synthetic-only means are **0.6825 on real** and **0.9445 on synthetic**. Mixed means are **0.9584 on real** and **0.9441 on synthetic**. The mixed real-test point estimate is lower than real-only in five of six architectures; only VMamba is slightly higher. The mean mixed-real minus real-only-real difference is approximately **−0.00463**. The current data are not repeated training seeds and do not establish statistical significance of small real-test changes.

Class-wise behavior is heterogeneous. Synthetic-only→real average F1 is particularly low for **hyperpigmentation (~0.3344)**, whereas real-only→synthetic mean F1 is particularly low for **fungal infection (~0.3444)**. These patterns suggest candidate label, morphology and imaging shifts but do not localize the cause.

### 5.2 Integrity and acquisition shortcuts

An executed four-stage Kaggle audit confirms no exact/pixel cross-split collision in the attached real or synthetic files and no original real visual component reused across splits. A separate alternative pHash screen yields **2,192** cross-split candidates at Hamming distance ≤8, including **77** noted at ≤5; its hashing definition differs from the original preprocessing method, so these are **not confirmed leakage**.

A six-class **metadata-only** real-dataset classifier reaches held-out macro-F1 **0.6898** (accuracy 0.6555; balanced accuracy 0.6904). This reveals label information in nonclinical properties such as dimensions, encoding and image size, making shortcut learning plausible. It does not demonstrate reliance by the six image classifiers.

A binary real-versus-generated metadata classifier reaches AUROC **1.000**, with an obvious format confound: real images are JPEG and synthetic images PNG. A low-resolution pixel source discriminator reaches **0.8439** AUROC and a peripheral-border representation reaches **0.8191**; the border still includes facial anatomy and the experiment does not isolate lesion-free backgrounds. These results establish domain separability under tested features, not the causal source of cross-domain errors.

**Figure placeholders (replace from approved aggregate output):** Fig. 1 reproducibility and domain construction flow; Fig. 2 six-architecture cross-domain paired bars; Fig. 3 class-wise F1 shifts; Fig. 4 controlled confounding/quality panel **TBD**. Keep only figures that fit the eight-page layout.

## 6. Controlled investigation and potential method (PLANNED — NO RESULTS)

Three hypotheses remain: (H1) collection/acquisition cues inflate real held-out performance; (H2) generated images fail to represent clinically meaningful class morphology/diversity; (H3) residual prompt lineage, labels or preprocessing differences contribute. We will recover original source identity where feasible, audit disease regions and synthetic morphology with qualified review, and test saved ResNet-50 and PanDerm checkpoints under controlled source/region transformations. Independently, original matched predictions can support paired visual-group bootstrap intervals and reliability analysis. Where no patient IDs exist, group-based confidence intervals must be reported with that limitation.

If the evidence supports synthetic quality as a limiting factor, we will test a **predeclared, matched-budget quality/morphology-selected augmentation** against real-only, ordinary mixed and quantity-matched random synthetic selection. Only accepted synthetic TRAIN images may enter training; selection must be performed with training/validation criteria alone and no final real-test tuning. A genuinely novel contribution requires a demonstrably new selection/generation rule, matched ablations, repeated seeds and independent-source validation. **All correction-arm results and novelty claims are TBD and must not be written as achieved.**

## 7. Discussion, limitations and conclusion

The principal observation is a large real–synthetic transfer discrepancy, including very strong within-real and within-synthetic performance but substantially weaker cross-domain performance. Nonclinical acquisition metadata can predict disease category surprisingly well in the real collection. These results motivate a careful **source-aware** rather than purely aesthetic assessment of generated medical images. They do not yet establish which six-class models use shortcuts or that low synthetic visual quality is the single explanation.

Limitations include non-adjudicated broad labels, possible non-face/dermoscopic source images, incomplete original-source and patient identities, missing comprehensive prompt-family verification, only one saved seed per regime, unavailable original per-image probabilities, six small reproduction differences, and absent external clinical validation. Images and generated outputs may be subject to consent, licensing and demographic representation constraints. We make **no diagnostic or clinical deployment claims**.

A final paper should replace the provisional method plan with actual controlled results, quality-review rubric and approval details. If no intervention is validated, frame this as a carefully bounded **domain-gap and confounding audit**, not a novel improvement method.

## References and reproducibility

**References to verify and insert:** dataset cards and original upstream licenses; Stable Diffusion 2.1; LoRA; ResNet-50; ConvNeXt V2; DINOv2; VMamba; PanDerm; clinical-domain shifts, synthetic dermatology and shortcut-learning studies. Do not invent bibliography entries. Begin with the existing [paper/manuscript/references.bib](../paper/manuscript/references.bib), then verify each cited result and version. Code, aggregate reports, notebook registry and outstanding evidence are linked from [README.md](README.md). Private per-image paths, faces, weights and identifiers are excluded.

---

**Eight-page layout budget (INCLUDING references):** Title/abstract/intro **1.0**; related work **0.7**; data **1.15**; methods **0.9**; results/figures/tables **2.0**; planned method and discussion **1.0**; conclusion/ethics **0.35**; verified references **0.9** = **8.0 pages**. The final CVPR-style PDF must be compiled and inspected for actual pagination, and prose/figures must be cut if it exceeds eight pages.
