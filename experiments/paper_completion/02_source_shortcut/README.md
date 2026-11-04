# 02 Source Shortcut — NOT RUN

**Objective.** Measure domain distinguishability and whether restricted metadata/background cues predict the six folder classes.

## Required private inputs
- Real and synthetic image-root/manifest paths (private)
- Group/prompt-family identifiers and class order
- Image-size, file-format and source metadata (reviewed, without target tokens)
- Frozen independent audit train/validation/test group definitions

## Exact execution order
1. Prespecify disease-balanced binary domain detector and six-class disease shortcut tasks separately.
2. Split real images by similarity/source groups and synthetic images by prompt families; avoid reusing original test for model tuning.
3. Train binary real/synthetic classifier on standardized RGB pixels, standardized-format images, metadata-only and border/background-only inputs.
4. Train six-class disease metadata-only, border/background-only and skin-region-only controls with matching data budgets.
5. Report exact class/group counts, AUROC/balanced accuracy, six-class macro-F1, paired ablation effects and appropriate intervals.
6. Test whether resizing/compression and mask artifacts alone explain results before claiming morphology shortcut dependence.

## Public artifact contracts
- `results/source_detector_TEMPLATE.csv`
- `results/disease_shortcut_TEMPLATE.csv`
- `results/FIGURES_PENDING.md`

**Exit condition:** Holdout provenance verifiable and both domain-vs-disease claims distinguished; a high source AUC alone is not proof of disease-model shortcut reliance.

**Results:** Not run. All templates are intentionally empty. Do not promote this protocol to an empirical finding.