# DermSynReal — FINAL execution handoff (4 November 2026)

**Canonical entry point.** Read this first. This project is the cross-domain empirical DermSynReal study, **not** the separate synthetic utility-selection research. No additional research result is claimed by this file.

## What is already done (do not redo)

- Kaggle 069 real-image preprocessing: 9,791 raw; 6 quarantined conflicts; 9,785 eligible; 7,428 similarity groups; frozen real train/val/test = **6,908 / 1,420 / 1,457**. Visual groups are **not verified patient IDs**.
- Six architectures × three training regimes × two evaluation domains = **36 aggregate reported records**, structurally/arithmetic checked. Fixed real test N=1,457; synthetic test N=1,350.
- The original corrected six class-specific generation/LoRA notebooks, 12 final-run training notebooks, six cross-domain inference notebooks, summary CSVs, and manuscript source are retained. **Do not rerun training without a compelling audit reason.**
- Two current LaTeX versions compile, with reserved blank result tables. Red-marked empty rows represent work that is **NOT RUN**.

## First action: evidence availability gate (before any Kaggle GPU)

Open [input access checklist](00_INPUT_AVAILABILITY_TEMPLATE.csv) and record actual verified locations and SHA-256; never fill with guessed paths:

1. Frozen `10_frozen_real_split_manifest.csv` from Kaggle 069, particularly `image_id,group_id,class,split` (private).
2. The six **original** `DermSynReal_<model>_EVALUATION_ONLY.zip` outputs (or extracted output folders), each containing `real_only__real_test_predictions.csv`, `synthetic_only__real_test_predictions.csv` and `mixed__real_test_predictions.csv`, **plus** the existing `metrics_36_evaluations.csv`. The actual ZIP filenames/model names may differ: inspect contents instead of assuming names. The inference exports use `relative_path,true_label,pred_label`, not `image_id,group_id,y_true,y_pred`.
3. Real and synthetic dataset/source manifests plus source-provenance mapping and documented image rights. Some original web source metadata may be missing; mark `BLOCKED`, never invent source IDs.
4. All eighteen exact checkpoint identities and hashes; per-run history/probabilities for calibration or training curves when available.
5. External source cohort with permissions and defensible label mappings, if such a cohort can actually be obtained.

**Critical alignment fact.** Kaggle 069 wrote frozen split image filenames as `test/<class>/<six-digit-original-image-id>_<original-filename>`. The six cross-domain notebooks saved `relative_path = <class>/<six-digit-id>_<original-filename>`. The original manifest contains the `image_id`→visual `group_id` mapping. Join through that encoded numeric ID and check class labels; **never** guess an ID from row order or an unprefixed image filename.

## First executable command after files are verified

The [private prediction adapter](00_prepare_real_prediction_rows.py) turns the original six inference outputs into the precise long-form input expected by the [paired bootstrap scaffold](03_paired_statistics/12_Paired_Cluster_Bootstrap_NOT_RUN.ipynb). It **aborts** on missing artifacts, incorrect ID/class alignment or disagreement with published macro-F1. Requires Python with pandas and scikit-learn; no GPU is necessary.

```bash
python experiments/paper_completion/00_prepare_real_prediction_rows.py \
  --frozen-real-manifest /PRIVATE/10_frozen_real_split_manifest.csv \
  --metrics-csv reports/experiments/2026-11-cross-domain/metrics_36_evaluations.csv \
  --output-private /PRIVATE/dermsynreal_aligned_predictions \
  --eval resnet50=/PRIVATE/RESNET_EVALUATION_ONLY.zip \
  --eval efficientnet_b0=/PRIVATE/EFFICIENTNET_EVALUATION_ONLY.zip \
  --eval convnextv2_tiny=/PRIVATE/CONVNEXT_EVALUATION_ONLY.zip \
  --eval dinov2_vitb14=/PRIVATE/DINOV2_EVALUATION_ONLY.zip \
  --eval vmamba_tiny_s2l5=/PRIVATE/VMAMBA_EVALUATION_ONLY.zip \
  --eval panderm_base=/PRIVATE/PANDERM_EVALUATION_ONLY.zip
```

All `/PRIVATE/...` paths are **placeholders for verified mounted sources**, not actual locations. Use existing original Kaggle ZIPs; do not construct replacement labels. Successful output: private `real_predictions_long.csv` with **26,226 rows**, one record per frozen real image × six models × three regimes, plus a SHA-256/metric consistency report. **Do not commit this private image-level file**. Set the notebook `PREDICTIONS` path to that file and run only after verifying output and digests.

If there is any mismatch, **STOP and reconcile** the original evaluation run and checkpoint version with `real_test_reproduction_check.csv` before calculating confidence intervals. The adapter was locally tested on artificial structural fixtures only, not on the actual private Kaggle files.

## Remaining scientific packages and exact paper destinations

| Order | Workspace / actions | Output to verify | Fill in the compiled paper |
|---|---|---|---|
| A — provenance | `01_provenance_graph/README.md`: original source→image→class/group graph, label/rights review, six score discrepancies | Reviewed source counts, graph, reconciliation log; unknowns retained | `pending_results.tex`, extended Table A |
| B — confounding | `02_source_shortcut/README.md`: balanced real/synthetic binary source detector; metadata/border/background-only six-class controls; group- and prompt-disjoint partitions | Binary ROC-AUC; disease macro-F1; source-controlled curves; no leakage | `pending_results.tex`, extended Table B |
| C — statistics | `03_paired_statistics/README.md`: aligned real-test predictions, grouped paired bootstrap, class-wise F1, probability calibration, true repeated seeds if feasible | Bootstrap CIs, valid resample count, calibration, variance; distinguish exploratory post-test analysis | `pending_results.tex`, extended Table C |
| D — external | `04_external_validation/README.md`: independent and legally usable real source, diagnosis audit, fixed class map, unchanged checkpoints | Support and F1 of medically compatible classes; or explicit `BLOCKED` | `pending_results.tex`, extended Table D |

A/B/C can proceed in parallel *after* input availability is resolved, but source-provenance conclusions must precede causal claims. D is a separate external-evidence gate. For every new experiment, store a versioned private run, public aggregate result, input and output hashes, methodological changes, and an entry in `EVIDENCE_LEDGER_TEMPLATE.csv`. Mark **one** red pending status complete only when that exact evidence has passed review.

## Not yet turnkey: do not overstate

- A, B and D have **protocols and empty result schemas**, not ready-to-run end-to-end Kaggle notebooks.
- The paired-bootstrap notebook has source code, but real original predictions, image IDs and group assignments have **not** been verified available in this conversation.
- Results from independent seeds, original training histories, source metadata and clinician-reviewed labels **have not** been independently retrieved or generated.
- Independent-source validation may remain impossible if there is no licensed compatible cohort: report that limitation honestly.
- Very high internal test F1 should not be called clinical diagnostic validity.

## Final writing gate

Once the new outputs are reviewed: update only the blank cells and figure captions in `paper/compiled_sources/pending_results.tex`; update `shared.tex` abstract, Discussion and Conclusion to match observed outcomes; compile both `short/main.tex` and `extended/main.tex` and check bibliography, figures, authors/affiliations, ethics, rights and publication scope. Do **not** submit the short and extended versions as two independent original papers based on the same evidence.