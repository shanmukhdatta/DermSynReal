# 07 — COMPASS execution tracker: check everything yourself

**Use this file as the one source of progress.** All steps below begin unchecked because documentation does NOT mean they were executed. For every completed step, record evidence: Kaggle notebook link/run ID, manifest SHA, checkpoint SHA, Git commit and validation result. Change state from TODO -> RUNNING -> PASS/FAIL, and avoid marking a smoke test as a FULL experiment.

## WP0 — Research contract

- [ ] Record reference branch commit SHA and mathematical COMPASS-v2 version.
- [ ] Read [02 mathematics](02_MATHEMATICAL_SPECIFICATION.md) and [03 complete plan](03_IMPLEMENTATION_PLAN.md).
- [ ] Fix label order, primary metric, k=300 (subject to eligible n), scorer checkpoint and training initialization.
- [ ] Freeze V_score/V_tune allocation and explain checkpoint-selection dependence.
- [ ] Define seed list, matched optimizer-step schedule, class sampler, mix fraction, early-stopping policy.
- [ ] Save configuration and environment/version registry.
- [ ] **G0 PASS:** another researcher can reproduce the design from the saved contract.

## WP1 — Dataset, prompts and reference checkpoint

- [ ] Attach actual processed real dataset and verify R/V/T manifests.
- [ ] Attach actual generated Acne image dataset(s); count bytes/files, not only prompts.
- [ ] Verify 210/45/45 Acne prompt split and per-image prompt family.
- [ ] Exclude validation/test prompt families and all published synthetic held-out test images.
- [ ] Verify generator/LoRA checkpoint and origin real-train-only provenance.
- [ ] Verify image hashes, source permissions, manual QA accepted status, duplicate/near-copy groups.
- [ ] Reject unresolved real-source/identity overlap and document original dataset confound risks.
- [ ] Compute **n_eligible**. Require n_eligible>=k; if not, freeze a new valid k.
- [ ] Find/load valid real-only ResNet-50 FULL checkpoint from Kaggle artifact; record SHA.
- [ ] Verify correct six classes, exact transforms, head type, deterministic real inference.
- [ ] **G1 PASS:** approved candidate manifest + reference checkpoint + split audit exported.

## WP2–WP3 — Forward and gradient utility

- [ ] Create actual COMPASS notebooks 00 and 01 from [04 blueprint](04_KAGGLE_NOTEBOOK_BLUEPRINT.md).
- [ ] Feature/forward hook and six-logit output checked on sample images.
- [ ] Save candidate and real V_score features, logits, residuals, image ID maps.
- [ ] Compute D raw and A scaled, preserve positive scale s.
- [ ] Compare analytical head gradients against autograd on random samples.
- [ ] Compare first-order sign with small head-only finite-difference loss.
- [ ] Compute Q orthogonal basis, per-image b, rank and degeneracy diagnostics.
- [ ] Check finite values, score distribution, ordering and cache SHA integrity.
- [ ] **G2 PASS:** math tests and nondegenerate scoring evidence.

## WP4–WP5 — Selection algorithm

- [ ] Implement **source upper-cap CDVM-gradient**, not a lower-bound coverage constraint.
- [ ] Implement separately **balanced CDVM-gradient** baseline.
- [ ] Implement COMPASS non-Acne harmful-mean hinge and class-orthogonal b term.
- [ ] Test alpha/beta/gamma/caps and conversion of maximization to HiGHS minimization.
- [ ] Verify beta=gamma=0 **exactly** matches balanced control.
- [ ] Compare tiny LP to exhaustive/oracle binary optimum.
- [ ] Round to **exact k** unique IDs; one-for-one improving swaps with logged limits.
- [ ] Save solver upper bound, rounded and repaired binary objective; all run/manifest hashes.
- [ ] **G3 PASS:** signed objective, constraints, valid exact-k manifests, no forbidden candidates.

## WP6–WP7 — Utility validity and fixed subsets

- [ ] Run controlled score-validity protocol on preregistered score quantiles/prompt groups.
- [ ] Record actual frozen-probe/classwise loss effects against predictions.
- [ ] Report Spearman/Kendall/sign agreement, uncertainty and failure cases.
- [ ] Produce matched random, dedup-random, scalar top-k, unweighted/balanced CDVM manifests.
- [ ] Produce harm-only, orth-only, full COMPASS manifests with same exact k and input P.
- [ ] Implement Ho-He (if feasible) using paper-faithful protocol.
- [ ] **G4 PASS:** estimator informative enough for the intended pilot or revised with explicit version.

## WP8 — ResNet-50 first downstream pilot

- [ ] Create real-only matched training control.
- [ ] For each k=300 selection method, reset same intended initialization/seed.
- [ ] Match preprocessing, optimizer, LR, progressive fine-tuning, sampling and optimizer-step budget.
- [ ] Train only using R + selected approved synthetic images.
- [ ] Select checkpoint by V_tune only.
- [ ] Export per-image predictions, classwise metrics, macro-F1, CE and confusion matrix.
- [ ] Log successful/failed runs and actual resource usage.
- [ ] **G5 PASS:** valid comparison against strong baselines, not just a single high score.

## WP9–WP10 — Stronger evidence

- [ ] Isolate balanced CDVM, beta-only, gamma-only and full objective.
- [ ] Repeat seeds, estimate paired/grouped uncertainty and avoid unsupported significance claims.
- [ ] Compare LP rounding with swap repair, duplicate gate, source variation and references.
- [ ] Test k=100,300,600, optionally 1000 only if eligible.
- [ ] Transfer fixed ResNet-selected subset to selected other model architectures first.
- [ ] Expand to all six models only if pilot and audit justify costs.
- [ ] Save full metrics, seed registry, selected-image overlap and negative results.
- [ ] **G6 PASS:** reproducible effects or transparent negative conclusion.

## WP11–WP12 — Final locked evaluation and research package

- [ ] Resolve original reported checkpoint/test reproduction discrepancies where possible.
- [ ] Complete real class/source and real-versus-synthetic source-confounding checks.
- [ ] Freeze method Git SHA, all inputs, image IDs, coefficients, seed policy and evaluation plan.
- [ ] Evaluate locked real final T without method/parameter changes.
- [ ] Seek external licensed source-held-out test and qualified independent label review if feasible.
- [ ] Export proper class-wise uncertainty, metrics, limits, selected-subset/solver evidence.
- [ ] Conduct targeted novelty check against CDVM, Ho-He, gradient alignment/projection and class-aware data selection.
- [ ] Update README, final paper methods/results, table captions and transparent limitations.
- [ ] **G7 PASS:** reproducible research results (positive or negative), supported by real evidence.

## Execution log (append rows, do not invent outcomes)

| Date | WP | Kaggle run / repo commit | Input manifest SHA | Checkpoint SHA | Result PASS/FAIL | Notes / blocker |
| --- | --- | --- | --- | --- | --- | --- |
| Pending | WP0 | — | — | — | TODO | Protocol document created; not executed |

**Research integrity:** no COMPASS macro-F1, selected-image count, Kaggle runtime, medical validity or novel publication claim should be entered as completed until an actual artifact/log supports it.
