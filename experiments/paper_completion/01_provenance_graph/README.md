# 01 Provenance Graph — NOT RUN

**Objective.** Establish original source/class associations, source-image group lineage, rights/label status, and reconcile the six prior real-test metric discrepancies.

## Required private inputs
- Frozen real-image manifest + original source references (private)
- image SHA and similarity-group exports from Kaggle 069
- checkpoint metadata and aligned old/new real predictions for 18 checkpoints (private)
- label review and permission decisions

## Exact execution order
1. Freeze raw inputs and compute hashes; do not resplit the 9,785 eligible images.
2. Join source_id → image_id → class → similarity group into a provenance graph; retain missing values explicitly.
3. Summarize class proportions for each independently verified source and inspect source-dominated classes.
4. Recheck conflicting-label and suspiciously large groups; retain reviewer notes privately.
5. Resolve six mismatched historical scores by checking checkpoint, transforms, file order and exact predictions.
6. Export approved aggregate provenance and discrepancy tables, including unknown-source counts.

## Public artifact contracts
- `results/source_class_counts_TEMPLATE.csv`
- `results/label_review_summary_TEMPLATE.csv`
- `results/reproduction_discrepancy_TEMPLATE.csv`
- `results/GRAPH_FIGURE_PENDING.md`

**Exit condition:** Document source completeness; all archived predicted-value differences either explained or clearly unresolved. No clinical proof claimed absent adjudication.

**Results:** Not run. All templates are intentionally empty. Do not promote this protocol to an empirical finding.