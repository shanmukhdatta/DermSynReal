# Instructions for a future LLM/agent writing the final paper

Read [README.md](README.md), [STATUS_AND_REPOSITORY_AUDIT.md](STATUS_AND_REPOSITORY_AUDIT.md), [DATA_COLLECTION.md](DATA_COLLECTION.md), [REAL_PREPROCESSING.md](REAL_PREPROCESSING.md), [SYNTHETIC_PREPROCESSING.md](SYNTHETIC_PREPROCESSING.md), [GENERATION.md](GENERATION.md), [LORA_TRAINING.md](LORA_TRAINING.md), [CLASSIFIER_TRAINING.md](CLASSIFIER_TRAINING.md), [EVALUATION.md](EVALUATION.md), [RESULTS.md](RESULTS.md), [SOURCE_CONFOUNDING.md](SOURCE_CONFOUNDING.md), [STATISTICAL_ANALYSIS.md](STATISTICAL_ANALYSIS.md), [FUTURE_IMPLEMENTATION.md](FUTURE_IMPLEMENTATION.md), and [OPEN_EVIDENCE.md](OPEN_EVIDENCE.md) before revising [paper.md](paper.md).

## Non-negotiable safeguards

1. Use **only** source-supported numbers. All 36 evaluation entries come from [metrics CSV](../reports/experiments/2026-11-cross-domain/metrics_36_evaluations.csv). Do not invent paired p-values, FID, clinical grades, training seeds or new results.
2. Distinguish an **executed Kaggle audit** from **notebook code present**, and source-site classifier from binary real-vs-synthetic classifier. External source provenance remains incomplete.
3. Specify 6 classes, 6 architectures, 3 regimes, **18 checkpoints and 36 evaluations**, fixed test supports, and 12/18 reproducibility matches.
4. Preserve that original image-hash/group isolation checks passed; 77 pHash candidates come from a **different hash implementation** and are **not confirmed leakage**.
5. Treat metadata-only real-disease F1 ~0.690 as evidence of shortcut availability, *not proof of exploitation*. Treat binary metadata source AUROC 1.000 as likely trivial JPEG/PNG format cue, *not diffusion artifact proof*.
6. Distinguish synthetic prompt-intended class labels from verified disease morphology. Ensure no clinical claims, patient-independent claims or source-held-out result without supporting evidence.
7. Do not describe a proposed quality/morphology selection method as developed or evaluated until implementation and matched results exist. CVPR-level novelty is not established.
8. Keep original private image hashes, source paths/IDs, face photos, patient info and run secrets out of public artifacts.
9. Use the user's **eight-page maximum** including tables, figures and references. Markdown cannot certify pages: compile in target LaTeX template and inspect PDF.
10. Bibliographic claims must have vetted, matching references; placeholder citations are not final sources.

## Suggested exact figures/tables

- Table 1 dataset sizes and class supports; Table 2 six-backbone 36-evaluation macro-F1; Table 3 audit evidence and scientific interpretation; Table 4 new controlled correction only when measured.
- Figure 1 study protocol flow with frozen splits; Figure 2 real-vs-synthetic domain gap; Figure 3 per-class transfer; Figure 4 source/quality controlled ablations only after execution.
- Move large training configs and image-level provenance to private supplements or privacy-cleared appendix rather than padding the eight-page manuscript.

## Reproducibility update procedure

Check [OPEN_EVIDENCE.md](OPEN_EVIDENCE.md); for every TBD, request exact Kaggle version/run/config/approved aggregate file if the user has it. Update [KAGGLE_EXECUTION.md](KAGGLE_EXECUTION.md) and [RESULTS.md](RESULTS.md) first; then revise manuscript and original `paper/manuscript/` with the *same* validated values. Never overwrite historic results silently.
