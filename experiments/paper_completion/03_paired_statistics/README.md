# 03 Paired Statistics — NOT RUN

**Objective.** Compute within-checkpoint paired grouped CIs, calibration, classwise errors, and training-seed variability from actual predictions.

## Required private inputs
- Per-image predictions for 18 model×training checkpoints on the same frozen 1,457-image real test
- Per-image y_true, image_id, similarity_group_id, model, regime, y_pred, and optional class probabilities
- Saved exact checkpoint and test manifest hashes
- Original history logs and multiple matched training seeds (if available)

## Exact execution order
1. Freeze long-form prediction CSV and verify 1457 unique image IDs/model/regime, six class order, and group mapping.
2. Use the same resampled similarity groups for R-only and mixed predictions; compute paired bootstrap Δmacro-F1 and 95% interval.
3. Report bootstrap invalid-support replicates, classwise F1 effects and true label/prediction confusion matrices.
4. Recompute ECE, Brier, macro-AUROC and NLL from real per-image class probabilities with an explicit binning scheme.
5. Repeat selected training conditions using matched initialization/seeds and equal update budgets; report run variability separately from test resampling.
6. Make no p-value claim based solely on six architecture-average scores; prespecify multiplicity correction if testing.

## Public artifact contracts
- `results/paired_bootstrap_TEMPLATE.csv`
- `results/training_seed_TEMPLATE.csv`
- `results/calibration_TEMPLATE.csv`
- `results/FIGURES_PENDING.md`

**Exit condition:** Real aligned predictions and their digests verified; no synthetic or imputed per-image predictions; clear separation of checkpoint CIs vs seed variability.

**Results:** Not run. All templates are intentionally empty. Do not promote this protocol to an empirical finding.