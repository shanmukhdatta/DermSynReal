# Statistical methods and reproducibility checklist

**Current status:** the 36 cross-domain aggregate results are internally verified; **original paired predictions are not yet available** for valid confidence intervals or independent probability calibration. Six model families are **not six random training seeds**.

## Phase 1 — data-level and numerical integrity

- Assert 36 unique `(model,experiment,test_domain)` reports, n=1,457 real / 1,350 synthetic; class support exact; real/synthetic fingerprints stable.
- Verify per-class F1 arithmetic and recompute macro-F1, weighted F1, balanced accuracy and accuracy where confusion/count data permit.
- Compare original vs newer 18 real-test reports: six discrepancies (absolute difference ≤**0.002061**). Keep list and compare checkpoint SHA, preprocessing/resizing/interpolation/EXIF, class order, predict CSV and model seed.
- Preserve real and synthetic class-prior differences; macro-F1 is class-balanced in averaging, but per-class support and uncertainty are not.

## Phase 2 — original matched predictions (requires Kaggle ZIPs)

Required PRIVATE schema for each checkpoint and test domain: `image_id,group_id,true_label,predicted_label,prob_Acne,prob_Fungal_infection,prob_Hyper_Pigmentation,prob_Normal_Skin,prob_Skin_cancer,prob_Vitiligo,checkpoint_sha256,test_manifest_sha256` (map each notebook's real output schema explicitly). Verify unique IDs and **identical IDs, labels and group mappings** across paired regimes; fail rather than silently join subsets or invent probabilities.

## Phase 3 — uncertainty and calibration

1. For same backbone and same frozen real-test samples, compute paired change `F1(mixed)−F1(real_only)`, and `F1(synthetic_only)−F1(real_only)`, plus per-class changes and paired error transition counts.
2. Use **cluster bootstrap** over supported independent patient groups; when only visual image groups exist, report *visual-group bootstrap* and the limitation. Resample whole groups, not individual photos from the same group; 2,000+ bootstrap draws and 95% percentile or BCa interval as predeclared. Do not equate these intervals to multi-seed training variability.
3. Inspect reliability diagrams, macro one-vs-rest AUROC, NLL, Brier, and ECE from actual probability arrays. Any temperature calibration must be fitted on validation only, then applied once to test.
4. Repeat only selected correction experiments at independent training seeds (recommend ≥3 when feasible); report seed mean and distribution separately from sample uncertainty.
5. Stratify by disease, original source, imaging modality, source-acquisition metadata and synthetic prompt family **only where verified**; avoid six-class source-held-out metrics when source has missing disease coverage.
6. For quality interventions, predeclare image budget, training steps, source-balanced sampling and selection criteria before looking at final test labels; use independent external real source if possible.

## Output files (private/public)

PRIVATE: per-image prediction logs, paired error examples, group IDs, unredacted source manifests. PUBLIC aggregate-only: `paired_real_test.csv`, `per_class_test.csv`, `calibration_summary.csv`, `bootstrap_real_test.csv`, `seed_sensitivity.csv`, and methods/limitations JSON with explicit group unit and test N.

| Requested statistic | Value | Status |
|---|---|---|
| Real-only real-test mean macro-F1 | **0.9630472** | REPORTED |
| Synthetic-only real-test mean macro-F1 | **0.6825415** | REPORTED |
| Mixed real-test mean macro-F1 | **0.9584151** | REPORTED |
| Mixed vs real-only group-bootstrap CI | TBD | Missing per-image + group arrays |
| ECE/AUROC independently recalculated | TBD | Missing probabilities |
| Six discrepancies resolved by exact per-image comparison | TBD | Missing original prediction ZIPs |
| Independent source-held-out macro-F1 | TBD | Missing site identity/class coverage |

**Never publish fictional p-values or treat aggregate F1 changes as statistically significant.**
