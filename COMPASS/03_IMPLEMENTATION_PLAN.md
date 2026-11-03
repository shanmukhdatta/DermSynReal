# 03 — Complete implementation plan: from generated images to final evidence

**Project:** COMPASS v2; initial study is synthetic Acne selection for six-class facial image classification. **Status:** planning only; no new COMPASS experiment marked complete.

## 0. Non-negotiable experiment design

- Existing synthetic generation stays unchanged initially. Reuse already-produced images **only when eligible**.
- Utility is scored **before** mixed training, with the real-only ResNet-50 checkpoint; final mixed training is a **separate run after selecting images**.
- Frozen real train/validation/test are preserved. Split validation appropriately into V_score and V_tune; explicitly disclose reference-checkpoint dependencies.
- No selection on old test results or synthetic held-out prompt/test images.
- Retain all six classifier labels and model-specific preprocessing.
- One primary pilot: **k=300** if n_eligible>=300. Larger budgets require verifying n_eligible and passing earlier gates.
- Exact method is [COMPASS mathematical v2](02_MATHEMATICAL_SPECIFICATION.md). Changes after results must become v3 with recorded rationale.

## 1. Proposed code layout (future, not yet created)

~~~text
COMPASS/
  README.md
  01_RESEARCH_CONTEXT_AND_INPUTS.md
  02_MATHEMATICAL_SPECIFICATION.md
  03_IMPLEMENTATION_PLAN.md
  04_KAGGLE_NOTEBOOK_BLUEPRINT.md
  05_EXPERIMENTS_AND_VALIDATION.md
  06_TESTS_AND_DATA_CONTRACTS.md
  07_IMPLEMENTATION_CHECKLIST.md
  08_SOURCES_AND_LIMITATIONS.md
  notebooks/                         # future, cells designed in 04
    00_Preflight.ipynb
    01_Reference_Features_And_Attribution.ipynb
    02_CDVM_And_COMPASS_Select.ipynb
    03_Utility_Validity.ipynb
    04_ResNet300_Matched_Pilot.ipynb
    05_Ablations_And_Budgets.ipynb
    06_CrossArchitecture_And_Final_Evaluation.ipynb
  configs/compass_v2.yaml            # future
  manifests/README.md                # future, public schemas only
  results/README.md                  # future, non-sensitive exports only
src/dermsynreal/compass/             # future reusable code
  preflight.py
  features.py
  gradient_attribution.py
  orthogonal.py
  objectives.py
  selectors.py
  discrete_repair.py
  manifests.py
tests/test_compass_*.py              # future
~~~

Keep actual face image files, model weights, patient/source identifiers, private logs, Kaggle tokens and prohibited data **out of Git**. Public manifests contain pseudonymous IDs and safe relative paths only.

## 2. Work packages in exact execution order

### WP0 — Freeze the scientific and code contract

**Read:** this folder, [current research protocol](../docs/RESEARCH_PROTOCOL.md), [research status](../docs/RESEARCH_STATUS_2026-11.md).

**Do:** set model class order, primary macro-F1 metric, first k, scoring checkpoint candidate, intended validation separation, seed plan, train schedule and fair baseline list. Draft COMPASS/configs/compass_v2.yaml and log Git commit / dependency versions. Define alpha, cap and beta/gamma tuning policy *before* looking at downstream comparison.

**Output:** frozen config and registry. **PASS:** another person can identify every intended dataset, class index, scoring method, run seed and metric without guessing.

### WP1 — Audit candidate data, splits and checkpoints

**Do:** mount processed real Kaggle dataset and generated Acne image dataset(s); count actual image files; map each image to SHA256, generator checkpoint, LoRA/base type, seed, prompt_id, prompt_group_id, prompt split, accepted QA decision, rights and source. Exclude nontrain prompt families; perform duplicate / visual near-copy review across P and real R/V/T. Detect generator exposure to real validation/test. Verify R/V/T split manifests and image groups. Confirm real-only ResNet FULL checkpoint has six-class labels, known transforms and an extractable head.

**Critical:** 300 Acne prompts comprise **210 train, 45 val and 45 test**; a nominal five generated images for all prompts gives at most **1,050 train-family images**. Never silently take all approximately 1,500. The previously published 1,350-image six-class synthetic test is not P.

**Output:** private eligible candidate manifest and summary JSON including accepted/rejected counts and reasons, checkpoint SHA, class map and dataset manifest hashes. **PASS:** every selected candidate can be resolved and is authorized/eligible, k<=n_eligible, no known train-to-test contamination.

### WP2 — Reference ResNet-50 forward-pass preflight

**Do:** load real-only checkpoint, verify exact architecture and classifier head, transforms and saved class mapping; run a small real validation batch and a few candidate examples. Use evaluation mode and deterministic transforms; collect penultimate feature h, logits, probabilities, CE residual r. Measure T4 batch memory and timing; reduce batch size if needed. Save feature/ID maps.

**Output:** reference metadata, feature arrays, logit/prob arrays and SHA-protected run manifest. **PASS:** reproducible logits, finite features, correct six classes, no hidden stochasticity or preprocessing mismatch.

### WP3 — Candidate-to-real attribution matrix

**Do:** implement analytic affine-head gradients, A_ij=(r_i dot r_j)(h_i_tilde dot h_j_tilde)/s. Check sampled exact per-example autograd and small-step finite differences, save raw D and normalized A, class-wise distributions and hashes. If reference head is non-affine, implement correct autograd fallback and update spec. Examine saturation and score rank stability.

**Output:** A matrix n×m, stable row/column image IDs, residuals, scale and signed diagnostics. **PASS:** gradient equalities hold numerically; no NaNs; class mapping correct; measured scores nondegenerate or limitation recorded.

### WP4 — Implement a faithful CDVM optimization control

**Do:** reproduce the published **upper-cap** LP structure on the shared gradient-attribution matrix; separately implement the transparently adapted **class-balanced** CDVM objective. For each, solve with SciPy HiGHS, round to exactly k and optionally run declared one-for-one swaps. Keep unweighted and balanced outputs distinct. Compare tiny instances to enumeration/MILP.

**Output:** benchmark selector module and manifests. **PASS:** objective, cap slack sign, upper bound, k, and baseline reproducibility verified; no invented coverage theorem.

### WP5 — Add proposed COMPASS mechanisms

**Do:** compute six real class-mean head gradients, five non-Acne orthonormal basis Q by rank-revealing SVD; compute g_perp=g-Q(Q.Tg), orthogonal Acne b_i. Build negative **non-Acne mean harm** hinges; implement full COMPASS LP objective, rounding and swap repair. Log orthogonal rank, residual norms, whether scores vanish, LP diagnostics.

**Output:** COMPASS scoring+selection module, source hashes and exactly-k manifests. **PASS:** projector property, sign, beta=gamma=0 baseline equivalence, cardinality, determinism, and tiny-optimum checks all pass.

### WP6 — Track A: prove whether scores are empirically useful

**Do:** test 30–100 eligible candidates sampled across score quantiles, negatives, positives, generator variants and prompt groups. Compare predicted signed utility with measured *frozen-head* one-step loss deltas; extend to small controlled frozen-feature retraining with matched seed/steps, and a very limited full-model check if affordable. Use real validation only. Report sign agreement, rank correlations with uncertainty, class-wise errors, seed/checkpoint stability. Never equate toy finite differences with full-retraining attribution.

**Output:** utility-fidelity CSV, scatterplots and failure analysis. **PASS:** interpretable association under a prespecified criterion; otherwise change estimator version before training full pilots.

### WP7 — Produce matched subset-selection controls

**Methods:** random k (multiple seeds); duplicate-aware random k; scalar mean signed utility top-k; unweighted CDVM-gradient; class-balanced CDVM-gradient; harm-only, orth-only, full COMPASS; full eligible pool as *different-budget* context; faithful Ho-He if reproducible.

**Do:** run every selector on the **same eligible P** and scoring split, freeze k, source checker, preprocessing, seed/tie rules and subset manifest columns. Select all groups once per method and save immutable manifests.

**Output:** private fixed-subset CSVs, public registry with IDs/hashes/counts and selector configuration. **PASS:** equal k, no forbidden IDs and repeatable selection.

### WP8 — First matched downstream classifier pilot

**Do:** use the real training images R plus each selected subset; start each ResNet-50 training run from **identical chosen initialization**, not from the scorer checkpoint unless that is explicitly the fixed training protocol across all methods. Match optimizer, learning rate schedule, progressive fine-tuning stages, training transforms, class sampling/real-synthetic ratio, **optimizer update budget**, early stopping and validation. Baseline: real-only with the same update budget and sampling conventions. Do not allow duplicated synthetic images to dominate from a dataloader error.

**Output:** models/checkpoint IDs (private), per-image V_tune predictions, confusion matrices, macro-F1, class-wise F1/recall/CE, GPU usage, errors. **PASS:** every comparison is fair and runs to its stated completion.

### WP9 — Ablations and uncertainty

**Do:** compare beta=gamma=0; beta>0 only; gamma>0 only; full beta>0,gamma>0. Test unbalanced vs balanced CDVM, scalar top-k, dedup, LP rounding vs swap repair. Repeat seeds and report both training-seed and group-sampling uncertainty. Keep hyperparameter exploration isolated to V_tune.

**Output:** ablation matrix, seed-wise metrics, corrected confidence intervals, selected-image overlaps and negative results. **PASS:** each claimed mechanism contributes an observable effect or is discarded.

### WP10 — Additional budgets and cross-architecture transfer

**Do:** if k<=n_eligible, test k in {100,300,600,1000}; do not add forbidden images to fill 1000. Evaluate fixed ResNet-selected images on a lightweight other model, then DINOv2/ConvNeXt/VMamba/PanDerm/EfficientNet when warranted. Keep architecture-specific training recipes controlled; distinguish *transfer of one subset* from *model-specific re-selection*. Log checkpoint dependencies (e.g. VMamba CUDA extension).

**Output:** budget curves, six-class metrics and architecture-transfer table. **PASS:** claims are qualified by architecture, seed, source and budget.

### WP11 — Method freeze and locked final evaluation

**Do:** freeze code commit + manifest SHA + coefficients and seed policy; run once on real T and, preferably, truly independent source-held-out data if rights and labels permit. Reconcile prior six small evaluation reproduction discrepancies. Report paired/grouped confidence intervals, per-class effects, source confounding, near-duplicate and clinical-label limitations. Do not tune after final-test results.

**Output:** immutable final report; redaction/publication-approved result tables and per-image predictions where permissible. **PASS:** no test-driven method changes and no unsupported clinical statements.

### WP12 — Reproducible release and writing readiness

**Do:** package complete equations, limitations, pseudocode, code, pinned dependency list, public non-sensitive manifests, exact selection budgets, evaluation code, baseline definitions, run registry, ablations, uncertainty and failure cases. Perform a targeted closest-work novelty check; compare to published CDVM, Ho-He, gradient selection and class-aware optimizers.

**Output:** auditable experimental package and paper-ready methods/results. **PASS:** all relevant claims supported by independent evidence; do not assert acceptance or publication readiness prematurely.

## 3. Parallelism without leakage or duplicated work

- Parallel once WP1 is complete: reproducibility audits and code/unit tests; don't issue many mixed-training runs while feature extraction/selection still changes.
- Parallel after WP3: independent LP control testing and Track A probes, **only if shared A and checkpoint hashes are locked**.
- Parallel after WP7: independent same-config downstream runs for different selectors/seeds on separate Kaggle sessions; record exact dataset version, config and manifest, never share mutable outputs.
- Wait for Track A and first ResNet pilot to pass before training all six architectures. No arbitrary time promises.

## 4. Deliverable and decision summary

| Gate | Required before next stage |
| --- | --- |
| G0 | Frozen research contract and source references |
| G1 | Real/candidate/checkpoint provenance and eligible image count |
| G2 | Correct scorer forward/gradient identities and finite A |
| G3 | Source-CDVM and COMPASS solver tests; exact-k manifests |
| G4 | Utility-fidelity controlled interventions |
| G5 | Matched ResNet pilot with strong baseline comparisons |
| G6 | Replicated ablations, budgets and architecture transfer |
| G7 | Locked final evaluation, independent-source checks and novelty audit |

**Failure is a research outcome:** if COMPASS does not outperform a stronger simple baseline, document that, improve the research question through a versioned change, or stop claiming a new utility method. Do not add unjustified components merely to obtain a positive number.
