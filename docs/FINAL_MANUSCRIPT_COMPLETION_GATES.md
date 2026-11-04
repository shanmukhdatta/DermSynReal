# Final DermSynReal paper: four bounded remaining audit packages

**These are explicitly NOT completed experiments.** They are the shortest defensible route from the existing audited 36-result table to a strong empirical submission. Keep the frozen image splits unchanged. Add only reviewed aggregate outputs, not raw face photos, per-image identifiers, weights or private logs, to public GitHub.

## A. Image integrity, provenance and discrepancy resolution — PENDING
- Resolve the six non-identical original-vs-repeated real-test macro-F1 values (maximum absolute difference approximately 0.0021) using checkpoint identity, transforms, ordered predictions and manifest content.
- Check actual file digests and visually inspect large similarity components; do not translate image groups into unique patient counts.
- Audit rights, original collection source and diagnostic label credibility for all six broad classes; especially Normal skin, Skin cancer and Fungal infection.
- **Pass evidence:** signed/dated review summary, image provenance counts, checkpoint transform comparison, reproducible discrepancy CSV, frozen manifest hash. If impossible, explicitly disclose.

## B. Confounding and source-discriminator audit — PENDING
- Balanced real-vs-synthetic binary source prediction: disjoint prompt families and image groups, class-matched domain sampling, full-pixel and border/background-only inputs.
- Metadata-only disease-label classifier on source, dimensions, image format and compression; disallow disease pixels.
- Optional controlled skin-region vs border-only prediction with matched masking artifacts; compare per class.
- **Pass evidence:** fixed train/validation/test IDs (kept private), protocol, model configs, balanced accuracy, source AUC, sensitivity analyses, bootstrap CIs and reproducible charts. A source classifier's high accuracy does not automatically establish what the disease classifier learned.

## C. Statistical and calibration analysis — PENDING
- Download original per-image predictions and class probabilities for all 18 checkpoints in real test; retain in controlled storage.
- Perform grouped **paired** bootstrap macro-F1 contrasts for real-only versus mixed and synthetic-only, aligned to the same real test IDs; compute per-class changes.
- Recompute calibration/ECE/Brier/AUROC from genuine stored probabilities and compare against reported aggregate JSON. Repeat selected training regimes with multiple fixed seeds if feasible. Correct multiple confirmatory comparisons as appropriate.
- **Pass evidence:** script, seed plan, original files' hashes, CI tables, plot source. Do not call repeated test resampling independent training-seed evidence.

## D. Independent-source review / external evaluation — PENDING
- Obtain a legally usable, independently sourced and medically reviewed real-image cohort with a compatible six-class mapping.
- Pre-register exclusions and label mapping before looking at predictions; report denominators and unsupported classes.
- **Pass evidence:** source-independent manifest and evaluation audit. If the data cannot be sourced, state that external validation is absent rather than using a new random split from the same corpus.

## Manuscript acceptance gates
- [x] Six architecture × three regime × two domain *reported* macro-F1 matrix and internal arithmetic/structure audit.
- [x] Recorded real-data group split, Kaggle 069 counts and committed code; not patient/clinical validation.
- [ ] A: source/labels/reproduction reconciled.
- [ ] B: shortcut and source-discriminator controls evaluated.
- [ ] C: group-aware uncertainty and ideally repeated-seed evaluation.
- [ ] D: independent-source validation or explicit limitation.
- [ ] Permission-reviewed synthetic sample montage and original training curves; **never fabricate** these as experiment results.
- [ ] Authors, affiliations, acknowledgments, ethics/license checks, bibliography details and venue formatting verified.

**Decisions:** The current paper may already be circulated as an *evidence-aware draft*; it must not assert source shortcuts were proven, label validity established, or synthetic augmentation causally harmful.


## Ready-to-fill manuscript and experiment templates
The [revised LaTeX manuscripts](../paper/compiled_sources/README.md) reserve visibly blank tables and figure panels for audits A-D. The [paper completion workspace](../experiments/paper_completion/README.md) provides exact execution order, input contracts, empty CSV schemas and a [paired-statistics notebook scaffold](../experiments/paper_completion/03_paired_statistics/12_Paired_Cluster_Bootstrap_NOT_RUN.ipynb). All are explicitly **NOT RUN**. Read the [section gap audit](MANUSCRIPT_GAP_AUDIT_2026-11-04.md) before inserting results.
