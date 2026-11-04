# DermSynReal manuscript audit and correction record

**Audit date:** 4 November 2026. **Scope:** The previous compiled 6-page/13-page DermSynReal manuscript, the canonical repository notebook inventories, and the existing Kaggle 069 preprocessing / 36 aggregate cross-domain evaluation reports. This document audits research writing and evidence coverage, **not** clinical correctness or a new GPU replication.

## Main assessment

The prior papers captured the historical 36-record experiment, but did not yet offer a publication-ready methods-to-results narrative. Gaps were not merely missing numbers: several important methods had no section-level falsifiable protocol, source confounding was presented too generically, classwise evidence was underused, generator acceptance counts and per-run hyperparameters were not tracked in paper tables, and the statistics section provided no explicit result cells for later insertion.

| Component | Prior deficiency | Revision implemented | Evidence still needed |
|---|---|---|---|
| Abstract and contribution | Strong descriptive numbers risk being mistaken for general causal findings | Evidence-aware abstract and explicit distinction between experiment, hypothesis and validation | Final wording after controlled audits |
| Closest work | Only short literature paragraph; bibliographic venue error for Khosravi et al. | Compare Derm-T2IM, DermaFlux, Marini et al. filtering, Ktena and review literature; corrected *eBioMedicine* venue | Complete related-work and reference check against target venue |
| Dataset | No concrete source–class association plan | Graph model: source→image→class/visual group, rights and label review, oversized-component inspection | True source IDs, clinical label provenance, distribution heatmap |
| Generation | Intended 1,500/class could be misread as completed accepted production | Generator/adapter provenance schema and deliberately empty actual accepted counts | Six verified manifests, LoRA hashes, QC, training-only images |
| Classifier configurations | Six architectures identified, but actual run hyperparameters not reconstructed | Backbone-choice rationale, blank optimizer/mix/seed table, exact provenance requirements | Run config and checkpoint digests for 18 saved checkpoints |
| Cross-domain results | Aggregate table only | Retained full 36 evaluation table; added six-class averaged real-test F1 table | Original per-image scores for further checks |
| Validity and statistics | No result-ready input/output contracts | Four explicit pending study protocols and empty result tables/figures, group-paired CI estimator, seed separation | New actual experiment outputs |
| Figure provenance | Risk of decorative synthetic examples or imaginary loss curves | Only actual metrics chart retained; empty red figure panels reserved | Real logs, permission-reviewed generated images, confusion/ROC data |
| Reproducibility | No single post-results handoff | Four module workspaces, empty CSV schemas, notebook scaffold, evidence ledger | Execute and audit each experiment |

## Observed measurements (already exist)

- Real-data Kaggle 069 processing reports 9,791 raw files, 6 conflicting-label quarantines, 9,785 eligible images, 7,428 groups, frozen 6,908/1,420/1,457 split, cosine threshold 0.90, seed 42. This is visually grouped, **not** patient-identity proof.
- Six architectures × real-only, synthetic-only, mixed × real and synthetic tests = 36 internally arithmetic-checked aggregate reports.
- Descriptive mean macro-F1 over six architectures: real test 0.9630 (R-only), 0.6825 (S-only), 0.9584 (mixed); synthetic test 0.5700, 0.9445 and 0.9441 respectively.
- New paper classwise table is derived from `per_class_metrics.csv` on real test only. For hyperpigmentation, mean across the six models is 0.9184 (R-only) versus 0.3344 (S-only); this is **not** a causal inference or clinician-confirmed accuracy.
- The earlier 12/18 exact real-score reproductions and six small discrepancies remain unresolved.

## Unfinished validation, never asserted completed

1. **A — Source graph and label integrity:** reconstruct source lineage and class association, inspect large groups, verify licensing and resolve six score discrepancies.
2. **B — Source/domain and shortcut controls:** class-balanced real/synthetic source detector, image-encoding control, metadata-only and border/background-only six-class disease controls, group/prompt-disjoint holdout.
3. **C — Statistics and reliability:** original per-image predictions, same-group paired bootstrap intervals, probability-level calibration, genuine matched training seeds.
4. **D — Independent real cohort:** source-independent and class-compatible real photographs, permissions and expert-supported label mapping.

## Paper-editing rules

- The revised **short** paper is intended as a 7-page compact version of the same study. The **extended** paper contains 20 pages of method, appendix and empty future-evidence tables. They are two forms of one research project, not separately publishable independent findings.
- The red-marked result tables and figure panels are blank by design. When a module passes review, replace only the linked cells, cite its archived aggregate CSV and update the Discussion to distinguish correlation from cause.
- The historical metrics and fixed split cannot be silently changed to make future results look stronger. If a discrepancy is resolved, preserve both the original and corrected report with a versioned explanation.
- Do not paste generated dermatology faces from an unrelated image model into this paper and call them LoRA results; do not fabricate training curves.
- Manuscripts are compile-tested research drafts, **not** guaranteed acceptable for publication. Target venue, authors, ethical approvals, rights, clinician review and external evaluation need final review.