# COMPASS — Class-Orthogonal Matrix Pruning for Asymmetric Synthetic Selection

**DermaLens-U research extension to [DermSynReal](../README.md)** | Protocol v2 | 3 November 2026

**Status:** specification and execution plan. The COMPASS algorithm has **not** been executed on the real image pool; downstream gains and novelty are not established.

COMPASS runs **after** generating candidate Acne images but **before** training the final real-plus-synthetic classifier. It (1) estimates a signed local contribution of each candidate to real validation examples, and (2) selects **exactly k** eligible candidates using matrix-aware optimization with class-orthogonal and other-class-harm terms.

## End-to-end picture

~~~text
Existing real train R ---------------------------------> Real-only ResNet-50 reference checkpoint
            |                                                          |
            +--> existing Acne LoRA -> SD 2.1 + prompts -> candidate pool P
                                                |                       |
                               provenance / prompt-split / QA gate       |
                                                +----------+------------+
                                                           |
                                       Forward features, logits, residuals
                                                           |
                              Per-image attribution matrix A and gradient class means
                                                           |
                                       COMPASS LP + top-k + swap repair
                                                           |
                                        Selected exactly-k synthetic IDs
                                                           |
                                  REAL training R + selected synthetic P
                                                           |
                       Train matched classifier from fixed initialization/schedule
                                                           |
                             Validation / ablations / locked final evaluation
~~~

**Existing synthetic test images, real validation images and real test images are NEVER selection candidates.** The real-only checkpoint helps score utility; the final mixed classifier is trained only after selection.

## Documents: read in this order

| File | Contents |
| --- | --- |
| [01_RESEARCH_CONTEXT_AND_INPUTS.md](01_RESEARCH_CONTEXT_AND_INPUTS.md) | Existing datasets, prompt bank, six architectures, historical evidence, exact input contract |
| [02_MATHEMATICAL_SPECIFICATION.md](02_MATHEMATICAL_SPECIFICATION.md) | Forward pass, backward gradient, utility, orthogonal projection, CDVM baseline, COMPASS LP and rounding |
| [03_IMPLEMENTATION_PLAN.md](03_IMPLEMENTATION_PLAN.md) | Work packages WP0–WP12 with dependencies, acceptance criteria and code locations |
| [04_KAGGLE_NOTEBOOK_BLUEPRINT.md](04_KAGGLE_NOTEBOOK_BLUEPRINT.md) | Notebook-by-notebook cell tasks, inputs, outputs, errors and run order |
| [05_EXPERIMENTS_AND_VALIDATION.md](05_EXPERIMENTS_AND_VALIDATION.md) | Track A utility validity, Track B downstream performance, baselines, seeds and class-wise metrics |
| [06_TESTS_AND_DATA_CONTRACTS.md](06_TESTS_AND_DATA_CONTRACTS.md) | Manifests, hashes, mathematical tests, exact-k and reproducibility assertions |
| [07_IMPLEMENTATION_CHECKLIST.md](07_IMPLEMENTATION_CHECKLIST.md) | User-run checklists: mark complete only with evidence |
| [08_SOURCES_AND_LIMITATIONS.md](08_SOURCES_AND_LIMITATIONS.md) | Related work and what COMPASS does / does not prove |

## Existing repo: authoritative entry points

- [Acne prompt bank](../prompts/Acne/01_Acne/acne_all_300.jsonl)
- [Acne SD2.1 and LoRA generation](../notebooks/Generation/Acne/README.md)
- [Real preprocessing](../notebooks/Preprocessing/Real_Data/README.md)
- [Synthetic QC and prompt partitioning](../notebooks/Preprocessing/Synthetic_Data/README.md)
- [Six training pipelines](../notebooks/Training/FinalRuns/README.md)
- [Six cross-domain inference pipelines](../notebooks/Inference/README.md)
- [Historical 36-evaluation audit](../reports/experiments/2026-11-cross-domain/FINAL_CROSS_DOMAIN_AUDIT.md)
- [Outstanding research audits](../docs/NEXT_AUDITS.md)

**Critical pool-size preflight:** the checked Acne prompt bank contains **210 train, 45 validation and 45 test prompts**, nominally five generations each. If exactly one run of all 300 prompts produced 1,500 images, only **1,050** would belong to train prompts. The actual image count is *not established by prompt metadata*. COMPASS must read an image-level approved manifest and count **eligible, train-only, deduplicated images**; never assume all 1,500 are allowed.

**First task:** complete WP0 and WP1; verify Kaggle image files, manifest, frozen real splits, real-only reference checkpoint, label order and provenance. Do not rerun the generator or start full classifier retraining first.

**Scope:** research on six-class facial photos. These labels are not clinician-validated diagnoses, and this is not a clinical diagnostic system.
