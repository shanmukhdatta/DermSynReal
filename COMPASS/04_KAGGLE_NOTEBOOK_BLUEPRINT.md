# 04 — Kaggle notebook blueprint: cells, inputs, outputs, and troubleshooting

This is a **cell-by-cell implementation specification**, not a claim that these notebooks exist or have executed. Add actual notebooks under COMPASS/notebooks/ only after WP0–WP1 preflight.

## Shared Kaggle rules

- Add processed real dataset and the **eligible train-only generated Acne pool** as separate inputs. Check exact Kaggle mount names with directory listing; avoid hardcoded assumed roots.
- Attach **real-only ResNet-50 FULL** checkpoint and metadata separately (weights live in Kaggle artifacts, not on GitHub). In notebook startup, verify file SHA and class order.
- Use Kaggle T4 for feature forward passes and model training; SciPy HiGHS LP runs on CPU. Set mixed precision only where numerically appropriate; compute LP matrices/objective in float64.
- Each notebook starts with one markdown cell describing purpose, inputs, outputs and the previous notebook required. Each computational step gets its own titled Markdown + code cell.
- Do not automatically install arbitrary floating packages. Pin compatible PyTorch/torchvision/timm/SciPy versions only after the actual saved checkpoint compatibility preflight.
- Save a reproducible output ZIP with explicit JSON run metadata, hashes, code commit and logs; Kaggle notebook output is ephemeral unless exported to a persistent dataset.
- Never upload licensed/private faces, raw patient IDs, access tokens or full confidential per-image metadata to public GitHub.

## Notebook 00 — COMPASS_Preflight

1. Markdown: research question and irreversible safeguards.
2. Code: imports + environment introspection (Python, torch, CUDA, GPU memory, NumPy/SciPy).
3. Code: discover mounted datasets/checkpoint files; print candidate mount names and file counts.
4. Code: read frozen real split manifests; verify unique image IDs and group separation across train/val/test.
5. Code: read synthetic generation/combined reviewed manifest; verify required columns and prompt split.
6. Code: compare prompt-family membership to repository train/val/test assignments; explicitly disallow val/test families.
7. Code: verify image SHA-256 and exact/near-copy audit outputs against real R/V/T; quarantine uncertain matches pending review.
8. Code: verify reviewed QA, available image files, generator/LoRA identity, license status and prompt generator parentage.
9. Code: calculate n_eligible; enforce 1<=k<=n_eligible and all six V_score classes nonempty.
10. Code: load/check checkpoint metadata; output SHA, expected model/head, six labels, transforms, seed plan.
11. Code: save immutable private eligible_candidates.csv, real IDs, preflight.json, rejection manifest and checksum table.

**Stop notebook on:** missing manifests, wrong label map, unresolved split collisions, invalid paths, no eligible images, or missing FULL checkpoint. Do not fall back to synthetic held-out test images.

## Notebook 01 — COMPASS_Reference_Features_And_Attribution

1. Markdown: exact affine-head scoring identity.
2. Code: import deterministic ResNet reference loader and the verified real-only FULL weights; set eval mode.
3. Code: run a few real images and candidate images; compare logits with existing cross-domain inference preflight.
4. Code: hook actual penultimate features; confirm head is affine; inspect shapes (n,d), (m,d), (n,6), (m,6).
5. Code: cache h, logits, p, true labels and r=p-one_hot(y), with IDs in stable sorted order.
6. Code: evaluate raw D=(R_P R_V.T) elementwise (H_P H_V.T) using augmented features.
7. Code: compare sampled D values to per-example torch.autograd; check tiny-eta validation-loss changes.
8. Code: compute fixed positive s, A=D/s; inspect finite values, signs, class distribution and numerical saturation.
9. Code: compute mean gradients for six real classes and non-Acne orthogonal Q using thin SVD.
10. Code: compute b and projector residual/orthogonality statistics; report degeneracy.
11. Code: save attribution.npz or Parquet, features metadata, ID maps, scale, hashes and plots.

**Stop on:** affine-head mismatch without implemented fallback, reversed label indices, broken autograd check, over/underflow, or near-constant scores.

## Notebook 02 — COMPASS_CDVM_And_Selection

1. Markdown: source CDVM upper-cap vs proposed COMPASS.
2. Code: load A, b, class IDs and all frozen metadata; assert exact matching row/column hashes.
3. Code: build unweighted CDVM-gradient and class-balanced CDVM-gradient objectives.
4. Code: select caps and coefficient candidates using declared pre-test rules, with fixed V_score and V_tune separation.
5. Code: construct LP sparse constraints: cardinality, cap slack, five non-Acne negative-mean slacks.
6. Code: solve with scipy.optimize.linprog(method=highs); inspect status, residuals, objective and solver logs.
7. Code: calculate beta=gamma=0 equivalence to balanced control.
8. Code: deterministic exact-k top weights; compute true rounded binary objective.
9. Code: positive-improvement local swaps, preserving k, unique IDs and allowed groups.
10. Code: generate random, dedup-random, scalar top-k, CDVM and full/ablated COMPASS subsets on same pool.
11. Code: export per-method selection CSV (private image paths), public ID registry, objective history, solver summary.

**Stop on:** k mismatch, infeasible input k>n, any nontrain prompt, mixed generator arms without explicit protocol, NaNs, negative objective-sign mistakes, or LP baseline inconsistency.

## Notebook 03 — COMPASS_Utility_Validity

1. Markdown: distinguish one-step gradient agreement from full-training contribution.
2. Code: choose bounded sample of score quantiles and prompt groups, preregistered; no cherry-picked beneficial examples.
3. Code: calculate predicted per-candidate signed effect per class and across real V_score.
4. Code: check tiny-eta head update finite differences on selected real images.
5. Code: run matched frozen-feature probe retraining / controlled candidate insertion, using protected validation only.
6. Code: compute signed agreement, Spearman/Kendall with uncertainty, ranking stability, class-wise loss impacts.
7. Code: visualize false positives: highly scored images with negative measured effects and inverse cases.
8. Code: save estimates, actual pilot effects, seed and per-class error CSVs.

**Stop:** estimator has no measurable ranking signal; do not proceed to expensive full classifier retraining without diagnosis.

## Notebook 04 — COMPASS_ResNet300_Matched_Pilot

1. Markdown: training fairness; selection is COMPLETE before this notebook starts.
2. Code: attach real training images and one frozen selected manifest; verify all IDs/SHA and k=300.
3. Code: load reusable ResNet architecture and training transforms from FinalRuns (not cross-domain eval-only paths).
4. Code: reset identical initialization for each selector and seed; fix optimizer, LR schedule, progressive fine-tuning settings.
5. Code: build R + selected P dataloaders, actual class and synthetic mixture sampling; keep **same optimizer-step budget** across methods.
6. Code: train with normal forward -> CE -> backward -> optimizer.step; log real/synthetic minibatch counts.
7. Code: save best checkpoint by V_tune only under identical rules for controls.
8. Code: output per-image V_tune probabilities/predictions, macro-F1, per-class F1/precision/recall, CE and confusion matrix.
9. Code: repeat for random, scalar, balanced CDVM, harm-only, orth-only, full COMPASS; save separate versioned outputs.
10. Code: compare runs fairly; no real test used here.

## Notebook 05 — COMPASS_Ablations_And_Budgets

- Fixed k=300 primary comparison: source-CDVM, class-balanced CDVM, harm-only, orth-only, full COMPASS.
- Repeat at least several predetermined training seeds where feasible; random baselines use several subset draws.
- Tune coefficient grid using V_tune only with separate exploratory and confirmatory interpretations.
- Compare dedup/QA controls, top-k, selection overlap, objective values, LP rounding/swap gains.
- After gate passes, optional k=100/600/1000 only if n_eligible>=k.
- Export seed-level CSV, paired differences and group-resampled uncertainty; do not claim significance from one checkpoint.

## Notebook 06 — COMPASS_CrossArchitecture_And_Final_Evaluation

- Use fixed selected subset from ResNet scorer; **do not recompute a different subset per model unless explicitly a second experiment**.
- Train additional model architectures using their matching FinalRuns code and verified CUDA/software dependencies.
- Freeze algorithm, hyperparameters, candidate IDs and protocol **before** real final-test evaluation.
- Evaluate locked real T and independent-source T_external if available; report per-class/source metrics and uncertainty. Historical test observations must be disclosed as a limitation.
- For optional synthetic domain evaluation, use **held-out synthetic test** strictly as an evaluation domain, never selection or training.
- Export complete run registry and paper-ready tables with candid negative findings.

## Planned output artifact contract

~~~text
/kaggle/working/COMPASS_RUN/
  run.json                   # method, git SHA, dataset/checkpoint SHAs, seed, versions
  preflight.json             # input checks and exclusion counts
  eligible_candidates.csv    # private absolute/relative paths, IDs and provenance
  attribution.npz            # numeric A, D, b with ordered image ID maps
  selected_<method>_k300.csv # exact k IDs + ranking/solver provenance
  solver_diagnostics.json    # bound, rounding and swap objectives, status, timings
  validation_metrics.csv     # one row per model/method/seed/partition
  per_class_metrics.csv      # all six real classes
  confusion_matrices/
  figures/
~~~

A file's presence alone does not imply validity: check size, checksum, schema and experiment provenance. Never publish confidential image paths or private faces.

## What NOT to do

Do not train LoRA again merely to run selection; do not train from V_score or V_tune; do not download checkpoint weight files from unrelated architectures and silently substitute; do not use the old 1,350-image synthetic test pool as candidates; do not claim exact GP/LP runtime before profiling; do not copy historical test metrics as COMPASS results.
