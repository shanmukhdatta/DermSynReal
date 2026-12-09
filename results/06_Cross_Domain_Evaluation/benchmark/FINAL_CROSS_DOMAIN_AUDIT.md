# DermaLens / DermSynReal — six-model cross-domain evaluation audit

**Scope:** All six model architectures, three checkpoint training regimes (real-only, synthetic-only, mixed), each evaluated on two held-out image domains. **36/36 reported evaluation records received.**

**Verification status:** All 36 JSON records passed structural and numerical consistency checks. This is **reported-metric verification**, not independent rerunning of original checkpoint files or image files. Statistical conclusions about significance, leakage, domain identity, clinical utility, and shortcut causation are not established by these files.

## Verification gates

- 36 unique `(model, experiment, test_domain)` combinations exist, with no missing or repeated combination.
- Each real-test evaluation reports **1,457** images and class counts `[216,87,148,429,232,345]` in the six-class order.
- Each synthetic-test evaluation reports **1,350** images, **225 per class**.
- All 36 reports declare the same real-domain or synthetic-domain manifest hash, respectively.
- Each model declares three distinct checkpoint SHA-256 strings, with the matching experiment checksum unchanged across real and synthetic tests.
- Per-class F1 is consistent with precision/recall; macro-F1, balanced accuracy, weighted F1, and accuracy were independently recomputed from reported per-class metrics and support counts.
- VMamba reports `selective_scan_backend=official_cuda_oflex_forward_only` for all six evaluations, PyTorch `2.11.0+cu130`, CUDA `13.0`.
- Calibration, log loss, AUROC and Brier scores are **reported but not independently recalculated**, because per-image probabilities were not uploaded.

### Manifest identifiers (reported)

Real: `88ed3b65795a8e24a9c63e37c06d29a82545419925dae7f618cf8a271eac7d8d`  
Synthetic: `d7feb38b92e6830d7d44e2c2da17e51f0a267815524057d68d56f8d8c48c8df7`

These are manifest digests; they are **not** substitutes for checking actual file SHA-256, patient identity, source provenance, and train/test image independence. In the earlier notebook `VERIFY_IMAGE_SHA256=False`.

## Full macro-F1 cross-domain matrix

| Model | Real-only → Real | Real-only → Synthetic | Synthetic-only → Real | Synthetic-only → Synthetic | Mixed → Real | Mixed → Synthetic |
|---|---:|---:|---:|---:|---:|---:|
| PanDerm Base | 0.9851 | 0.5791 | 0.7181 | 0.9742 | 0.9728 | 0.9712 |
| DINOv2 ViT-B/14 | 0.9791 | 0.5952 | 0.7084 | 0.9606 | 0.9785 | 0.9673 |
| VMamba Tiny S2L5 | 0.9594 | 0.6156 | 0.6730 | 0.9519 | 0.9604 | 0.9563 |
| ConvNeXt V2 Tiny | 0.9593 | 0.5022 | 0.6782 | 0.9470 | 0.9522 | 0.9334 |
| ResNet-50 | 0.9551 | 0.5575 | 0.6765 | 0.9266 | 0.9522 | 0.9379 |
| EfficientNet-B0 | 0.9403 | 0.5707 | 0.6410 | 0.9070 | 0.9345 | 0.8985 |

### Descriptive averages across six architectures

| Training | Real-test mean macro-F1 | Synthetic-test mean macro-F1 |
|---|---:|---:|
| Real-only | 0.9630 | 0.5700 |
| Synthetic-only | 0.6825 | 0.9445 |
| Mixed | 0.9584 | 0.9441 |

Note: The averages summarize six distinct architectures and one saved checkpoint per training regime. They are not confidence intervals, repeated seeds, or independent replicated trials.

## Prior real-test result reproduction

**12/18 exact matches.** Six checkpoint–real-test reports differ slightly from the previously recorded summaries:

| Model | Training | Earlier real macro-F1 | Current real macro-F1 | Current − Earlier |
|---|---|---:|---:|---:|
| ConvNeXt V2 Tiny | mixed | 0.951158 | 0.952155 | +0.000997 |
| ConvNeXt V2 Tiny | synthetic_only | 0.677700 | 0.678239 | +0.000539 |
| EfficientNet-B0 | synthetic_only | 0.643095 | 0.641034 | -0.002061 |
| ResNet-50 | real_only | 0.956535 | 0.955110 | -0.001425 |
| ResNet-50 | synthetic_only | 0.675670 | 0.676492 | +0.000822 |
| VMamba Tiny S2L5 | synthetic_only | 0.673931 | 0.672995 | -0.000936 |

These differences are small but should not be silently labeled exact reproduction. Resolve by comparing original and inference preprocessing (including resize behavior and interpolation), checkpoint hashes and per-image prediction CSVs. No inference/training rerun is necessary before investigating metadata and prediction differences.

## Observations supported by supplied metrics

- The mean real-only macro-F1 is **0.9630 on real test** and **0.5700 on synthetic test** (difference **0.3930**).
- The mean synthetic-only macro-F1 is **0.9445 on synthetic test** and **0.6825 on real test** (difference **0.2620**).
- Mixed training achieves **0.9584** mean real-test macro-F1 and **0.9441** mean synthetic-test macro-F1.
- Mixed training improves real-test macro-F1 versus real-only **only for VMamba** (∆=+0.000958); all other five show negative point-estimate changes.
- High performance of synthetic-trained models on synthetic holdout, combined with substantially weaker performance on real holdout, is evidence of cross-domain limitations; **it is not proof** that identifiable generation artifacts caused the gap.
- Differences between real and synthetic test sets also incorporate different class distributions. Real support is imbalanced; synthetic support is balanced. Classwise analysis and class-prior adjustment should precede strong causal conclusions.

## Source and real-data confounding audit (next step)

1. **Real-test integrity and acquisition provenance**: cross-split identity/near-duplicate audits and source-versus-label correlations; specifically verify the collection origins for skin cancer and normal-skin images.
2. **Metadata-only disease-class audit**: predict six disease classes from nonclinical metadata without seeing pixels, using grouped train/validation/test partitions and the real test reserved for final evaluation.
3. **Border/background-only and appropriately masked skin-region controls**: distinguish background shortcuts from genuine morphology without relying on obvious mask artifacts.
4. **Real-vs-synthetic binary source classifier**: stratify by disease label, control source and image content, group related images and prompts to prevent leakage, and evaluate on independent test groups.
5. **Paired error review and statistical uncertainty**: use original 36 prediction CSVs and probabilities for clustered/paired bootstrap uncertainty, per-class comparison, calibration checking and failure case galleries.
6. **Independent-source validation**: if source provenance exists, perform genuinely source-held-out evaluation. If unavailable, report the limitation and do not label random held-out images source-independent.

## Important reporting constraints

- The labels of synthetic data are generation prompt labels, not clinically adjudicated diagnoses.
- High real-test macro-F1 cannot by itself establish absence of shortcut learning or patient leakage.
- Do not claim that the source audit has been completed; only cross-domain evaluation is complete at the reported-metric level.
- Do not claim statistical significance, clinical diagnostic reliability, or publication-grade novelty before controlled audits and independent validation.

## Deliverables

- `DermaLens_6Models_36Evaluations_VERIFIED.csv`
- `DermaLens_6Models_CrossDomain_Matrix.csv`
- `DermaLens_6Models_PerClass_Metrics.csv`
- `DermaLens_6Models_Reproduction_Check.csv`
- `DermaLens_6Models_Full_Source_Results.json`
