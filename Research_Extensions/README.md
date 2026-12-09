# DermSynReal research extensions — v2 evidence snapshot

**9 December 2026.** This snapshot consolidates completed extensions on the original frozen six-class benchmark. P03 is still pending; no placeholder metrics are reported. The original training, inference, generation, datasets, and paper directories are unchanged.

## Evidence index

| Phase | Scope and status | Original aggregate results |
|---|---|---|
| P00 | Complete: 18/18 checkpoints verified, 36/36 evaluations, 50,526 prediction records | [Preflight](results/00_Assets_Preflight/) |
| P01 | Complete within two-architecture scope: 48 executed ledger entries, one blocked provenance analysis | [Integrity and shortcuts](results/01_Integrity_Shortcuts/) |
| P02 | Pixel probes and descriptive classwise transfer correlations complete; independent encoder probes pending | [Domain discrimination](results/02_Domain_Discrimination/) |
| P03 | No verified results yet | [Representation quality](results/03_Representation_Quality/) |
| P04 | 36 evaluation runs, 30 grouped contrasts; raw calibration and error analysis complete; temperature scaling partial | [Statistical analysis](results/04_Statistical_Analysis/) |
| P05 | 20 fixed ensemble evaluations complete; validation weighting and curation partial; external and clinician validation unavailable | [Applications and validation](results/05_Applications_Validation/) |

All six [original v2 notebook templates](notebooks/) are archived without execution outputs. [Setup guide](START_HERE.md) and [source-only QA report](QA_REPORT.md) are retained as historical development documents. [Run notes](RUN_NOTES.md) distinguish actual completed configurations from remaining optional experiments.

## Manuscript-facing findings

Mean macro-F1 across the six fixed architectures:

| Training | Real test | Synthetic test |
|---|---:|---:|
| Real only | 0.9630 | 0.5700 |
| Synthetic only | 0.6825 | 0.9445 |
| Mixed | 0.9584 | 0.9441 |

Source: [verified calibration and evaluation table](results/04_Statistical_Analysis/verified_calibration.csv), [domain summary](results/04_Statistical_Analysis/reported_domain_summary.csv).

- **Domain shift:** real-versus-synthetic binary probes on disease-balanced, group-separated test samples (1,126 images per domain) achieved AUROC 0.8357 for full images, 0.7838 for center-only images, and 0.8195 for border-only images. This indicates residual domain detectability after standardization, not a proven causal explanation for classifier errors. [Full](results/02_Domain_Discrimination/pixels_full_c2st_metrics.csv), [center](results/02_Domain_Discrimination/pixels_center_c2st_metrics.csv), [border](results/02_Domain_Discrimination/pixels_border_c2st_metrics.csv).
- **Mixed training:** all six mixed-versus-real-only synthetic-test contrasts were positive (32.78–43.13 percentage points), with Holm-adjusted p about 0.006 under the exploratory centered group-bootstrap procedure. No real-test mixed-versus-real-only contrast was significant after correction. Absence of statistical significance is not evidence of equivalence. The directional synthetic-to-real versus real-to-synthetic transfer contrast was positive for all six architectures and significant for four. [All 30 contrasts](results/04_Statistical_Analysis/bootstrap_contrasts.csv); [36 confidence intervals](results/04_Statistical_Analysis/group_bootstrap_CI.csv).
- **Calibration:** mean ECE was 0.0180/0.3334 (real-only), 0.2207/0.0334 (synthetic-only), and 0.0207/0.0359 (mixed), on real/synthetic tests respectively. Validation-fitted temperature scaling is restricted to DINOv2 and ConvNeXt V2. [Calibration](results/04_Statistical_Analysis/verified_calibration.csv); [temperature scaling](results/04_Statistical_Analysis/validation_fitted_temperature_scaling.csv); [per-class errors](results/04_Statistical_Analysis/verified_per_class.csv); [confusion matrices](results/04_Statistical_Analysis/confusion_matrices_long.csv); [risk coverage](results/04_Statistical_Analysis/risk_coverage.csv).
- **Integrity and spatial perturbations:** zero exact cross-split hash groups and 518 perceptual-hash candidates at distance at most 8 in the processed real dataset. Candidates require review. Two architectures retained substantial performance after masking the image center; border regions may still contain genuine disease information. These are not patient-level leakage or causal shortcut findings. [Duplicate screen](results/01_Integrity_Shortcuts/duplicate_screen_summary.csv); [P01 tables](results/01_Integrity_Shortcuts/).
- **Ensembling:** among evaluated fixed mixed-model ensembles, PanDerm + DINOv2 had observed macro-F1 0.97736 real and 0.98368 synthetic. Joint mixed training outperformed equal-weight fusion of separately trained real and synthetic models across all six architectures on both test domains. No claim of statistically demonstrated superiority or prospective model selection is made. [Fixed ensembles](results/05_Applications_Validation/fixed_ensemble_results.csv).
- **Recognizability:** on the 1,350 synthetic test images, both real-trained PanDerm and DINOv2 agreed with assigned labels for 638 images (47.26%). This is model agreement with generation-assigned labels, not clinician-confirmed correctness or a dataset filtering rule. [Classwise summary](results/05_Applications_Validation/curation_diagnostic_summary.csv).

## Data and interpretation

The real processed dataset (6,908 train, 1,420 validation, 1,457 test) and synthetic processed dataset (6,282 train, 1,348 validation, 1,350 test) are linked in the [repository README](../README.md). All six disease classes and original checkpoint regimes are retained. Visual groups and prompt families, not patient identity, are used for grouped analyses. No principal classifier was retrained for these extensions.

The 39 original CSVs and five original checksum manifests are retained byte-for-byte. The four original P04 aggregate PNG plots are preserved in the complete local aggregate backup, not in this GitHub snapshot; all underlying CSV data are present. The original P04 checksum manifest intentionally still lists the PNGs. See [figure notes](results/04_Statistical_Analysis/README.md).

This repository stores aggregate evidence only. Private prediction records, individual paths/IDs, image-level groups, images, embeddings, model weights and review keys are not published here. The failed first P04 run is excluded from the results folder. No original source metadata, skin-tone subgroup audit, clinical-panel ratings or independent external evaluation is available in this snapshot.

**Verification:** run `python Research_Extensions/verify_aggregates.py --allow-missing-original-figures` from the repository root. The strict form without the flag is intended for a complete backup containing the original four PNGs. Verify the original manifest digests before adding any new results; a checksum match proves preservation, not clinical validity or independent experimental replication.
