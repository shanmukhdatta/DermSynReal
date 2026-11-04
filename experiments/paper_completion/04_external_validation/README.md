# 04 External Validation — NOT RUN

**Objective.** Independently verify external-source real-image performance using medically defensible, nonoverlapping label mapping.

## Required private inputs
- Licensed source-independent real-image cohort and metadata (private)
- Independent expert review or defensible published diagnosis evidence
- External label map fixed before scoring
- Frozen original checkpoints and inference transforms

## Exact execution order
1. Check external source independence from the web collection and generator adaptation inputs.
2. Predefine class compatibility, unknown/excluded categories and any clinical review process.
3. Freeze the external image-level cohort and hash its manifest before inference.
4. Run R-only, S-only and mixed original checkpoints without threshold adaptation or training.
5. Report per-class support, macro-F1, uncertainty and failure modes; note any unsupported class or inability to source data.

## Public artifact contracts
- `results/external_class_f1_TEMPLATE.csv`
- `results/EXTERNAL_FIGURES_PENDING.md`

**Exit condition:** All external provenance and label mapping documented, or marked BLOCKED if suitable rights/labels are unavailable.

**Results:** Not run. All templates are intentionally empty. Do not promote this protocol to an empirical finding.