# Next audits: real confounding and real-versus-synthetic source discrimination

**Goal:** test whether unusually high held-out real accuracy (real-only macro-F1 0.9403–0.9851 across architectures) might partly reflect nonclinical shortcuts, and characterize cross-domain discrepancies without prematurely assuming a causal explanation.

## Phase A — Real-image confounding and dataset integrity

1. Build a provenance inventory mapping image to original collection/site, known patient/group, acquisition modality, label source, data permissions and split assignment. Do not invent missing identities.
2. Re-run exact/near-duplicate and patient/group checks across all frozen splits; investigate related portraits, multiple views and web-scraped repeats that embedding grouping might miss.
3. Quantify source–disease label dependence and acquisition differences (format, dimensions, EXIF, compression, blur, lighting, dermoscopy vs facial photograph).
4. Train a metadata-only six-class disease classifier using nonclinical inputs with **group-disjoint** partitions; fit all preprocessing only on training data, select on validation, touch held-out test once.
5. Evaluate background-only/border-only controls and appropriately matched skin-region predictions; audit masking artifacts, content removal and poor segmentation rather than attributing every drop to confounding.
6. If authentic source identity exists, train on some sources and evaluate on truly independent sources. Otherwise document inability to establish external-source independence.

## Phase B — Real-versus-synthetic source classifier

1. Create source labels: real=0, synthetic=1. Stratify/match by all six disease classes rather than allowing class balance to reveal source.
2. Split by real image groups/patients and synthetic prompts, generations and near-duplicate clusters; keep matched groups or generated descendants together.
3. Train and report an image-based source classifier; report ROC-AUC and class-conditional AUROC, plus independent source test.
4. Run metadata-only, border-only, low-frequency/background and class-controlled analyses. Avoid confounding source with the preprocessing pipeline.
5. Compare with the 18 disease-classifier predictions to test whether source predictability correlates with real/synthetic misclassification; this remains association unless controlled interventions support causation.

## Phase C — Statistical and reproducibility checks

1. Compare the six non-identical repeated real-test macro-F1 values against original per-image prediction CSVs, checkpoint hashes and preprocessing (including interpolation and EXIF).
2. Bootstrap over **independent patient/near-duplicate groups** (not treating repeated images as unrelated); report paired deltas and intervals.
3. Inspect class imbalance differences (real test imbalanced; synthetic balanced) before drawing conclusions from aggregate metrics.
4. Validate AUROC/Brier/ECE from original probability arrays and review overconfidence under domain shift.
5. Select interesting failures for blinded clinical-review protocols, subject to privacy/rights constraints.

**Scientific rule:** a strong metadata or source classifier is evidence of predictive shortcut *availability*, not proof that any particular disease classifier used that feature. External validation and controlled perturbations are necessary for stronger claims.
