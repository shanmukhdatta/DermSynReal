# DermaLens research status — 3 November 2026

## Complete at the level supported by supplied evidence

- Dataset preparation: six-class real and synthetic Kaggle datasets with fixed splits; reported real test 1,457 images, synthetic test 1,350 images. Original source provenance and full clinical labeling remain under audit.
- Model training: six architectures and three training configurations have resulting checkpoint metrics. Clean notebook copies are under `notebooks/Training/FinalRuns/`.
- Cross-domain checkpoint evaluation: 36/36 reports received and arithmetically verified. Code under `notebooks/Inference/CrossDomain/`, output tables under `reports/experiments/2026-11-cross-domain/`.
- 12/18 exact real-test reproduction matches; six small discrepancies require examination before claiming bitwise/exact replication.

## What has NOT been established

- Clinical-grade correctness of skin disease labels or medical diagnostic validity.
- Patient-independent or source-held-out real-world generalization.
- Absence of real train/test near duplicates, provenance leakage, or class-specific photographic shortcuts.
- Statistical significance of mixed-vs-real changes; independent training seed variability.
- Causal attribution of synthetic domain gaps to generator artifacts.
- Clinical realism or morphology fidelity of synthetic images.
- CVPR-level novelty or paper acceptance.

## Next milestones (in order)

1. Recheck manifest/checkpoint SHA, run environment, exact eval transforms and six reproduction discrepancies; retain original per-image predictions/probabilities privately.
2. Audit **real-image confounding**: source/class correlation, metadata-only disease classifier, background and border controls, multimodal/image acquisition differences, group/identity leakage.
3. Audit **source classification**: real-vs-generated disease-balanced, group-/prompt-disjoint source detection, metadata-only and border-only controls, class-controlled tests.
4. Analyze per-class and paired errors; compute bootstrap intervals with correct grouping, calibration and source/domain differences; add genuine independent-source validation where possible.
5. Write the final paper using qualified measured results and negative findings, with an appropriately scoped contribution and explicit limitations.

See [the full audit](../reports/experiments/2026-11-cross-domain/FINAL_CROSS_DOMAIN_AUDIT.md) and [next audit protocol](NEXT_AUDITS.md).


## Manuscript completion track (4 November 2026)
The final empirical DermSynReal paper is drafted in [short](../paper/2026_cross_domain/SHORT_MANUSCRIPT.md) and [extended](../paper/2026_cross_domain/EXTENDED_METHODOLOGY.md) textual forms using the **already reported** 36-evaluation results. They are evidence-aware drafts, not verified medical diagnosis claims. The four remaining audits and their exact status are in [FINAL_MANUSCRIPT_COMPLETION_GATES.md](FINAL_MANUSCRIPT_COMPLETION_GATES.md). Existing model and generation notebooks are preserved unchanged; a source notebook without saved outputs does not equal an independently rerun experiment.
