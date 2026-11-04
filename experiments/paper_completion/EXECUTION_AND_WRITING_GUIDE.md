# How to finish DermSynReal without rewriting the paper again

The paper's completed historical evidence has already been frozen. The current task is to populate **four empty result packages**. Perform these in order where dependencies matter; independent work may run in parallel after proper splits are fixed.

**Do first:** [START_HERE_FINAL_CHECK.md](START_HERE_FINAL_CHECK.md), which lists the genuine evidence required, exact inference-CSV column mismatch, and a tested CPU-only input conversion script. Do not try to run paired bootstrap on the original ZIP prediction CSVs without matching the frozen numeric IDs/groups.

## Step 0 — Freeze the real and synthetic evidence already used

Use the canonical notebook inventory and `reports/experiments/2026-11-cross-domain/`. Record the exact commit SHA, real and synthetic test manifest digests, 18 checkpoint digests, Kaggle input paths, six class-order spellings, software versions and per-image prediction output availability. **Do not run a new split.** Do not change a benchmark after viewing its test metrics.

## Step 1 — Provenance, labels and score differences (01)

Attach private image/source metadata and review export. Create a source→image→class/group graph and class-by-source table. Inspect suspicious 161-image Acne group and the six quarantines; audit Skin cancer, Fungal infection and Normal skin labels. Reconcile the six small original-versus-repeated real-score differences by loading true checkpoint SHA and ordered predictions. Fill source/review/discrepancy CSVs and the blank Table A; otherwise report missing provenance.

## Step 2 — Confounding and source classifier (02)

Create a **new audit split**, isolated by original real similarity/source groups and synthetic prompt families. Build two tasks: binary real-vs-synthetic source classification, and separate six-class disease prediction from metadata/border/background. Standardize encoding and control mask artifacts. Save model configs, ROC-AUC/accuracy/F1, class support, intervals and code version. Insert authentic graphs and numbers in Table B. Do not conclude causal reliance on artifacts solely because images are distinguishable.

## Step 3 — Paired statistics (03)

Retrieve the saved **individual** predictions for each of the 18 checkpoints (6×3) on the *same* 1,457 real images. Run the prewritten notebook scaffold `12_Paired_Cluster_Bootstrap_NOT_RUN.ipynb` only after the private long-form prediction CSV has passed format checks. Compare mixed minus real-only scores with a cluster-paired bootstrap; report CI and whether it includes zero. Recompute Brier/ECE/AUROC using original probabilities, then run actual matched training seeds to measure training variance. Fill Table C and genuine confusion/calibration/training curves. The scaffold contains no fake results and its outputs are private by default.

## Step 4 — Independent-source test (04)

Use a new legally usable external cohort with compatible labels and source provenance. Freeze mapping and denominators before inference. Run the frozen 18 checkpoints without model changes. Fill Table D only for supported medically defensible classes; report missing classes and clinical restrictions.

## Step 5 — Write the final interpretation

| Observation from a future audit | Appropriate interpretation (not pre-written conclusion) |
|---|---|
| Source associated strongly with disease label | Internal class metrics may be confounded by origin; report source-held-out controls |
| Source classifier high AUC, but disease control unchanged | Domains are distinguishable; disease-model reliance on that signal **not established** |
| Metadata/border disease control substantially predictive | Direct evidence of potential shortcut association; test effect of cue removal |
| Paired CI includes zero / seed sign varies | Do not assert consistent improvement or harm for that model |
| Paired CI excludes zero but external result fails | Internal association may not generalize; highlight external shift |
| Independent-source evaluation is robust and labels reviewed | Stronger evidence for transfer; still not automatic clinical diagnostic validation |

After each completed module, record the versioned input/output hashes and reviewer in `EVIDENCE_LEDGER_TEMPLATE.csv`, attach approved aggregate results, fill the associated empty LaTeX table and remove **only that module's** red pending label. Leave all other pending boxes intact. If a module is blocked, document why and state the limitation in the final paper.