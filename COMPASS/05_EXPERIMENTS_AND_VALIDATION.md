# 05 — Experiments, validation, ablations, metrics and scientific decision rules

**Aim:** distinguish whether COMPASS's *utility estimator* is informative from whether COMPASS's *selected set* actually improves downstream real-image classification. The two must be tested independently.

## 1. Research goals and endpoints

**RQ1, estimator fidelity:** does predicted local validation-loss benefit from synthetic image i correspond to measured benefit under a controlled training intervention?

**RQ2, subset selection:** does fixed-budget matrix-aware selection improve real-domain generalization beyond random, scalar top-k and published-method-inspired selectors?

**RQ3, class protection:** does the beta non-Acne harm term help against negative class effects?

**RQ4, orthogonality:** does gamma's class-orthogonal Acne benefit improve over harm-only?

**RQ5, transfer:** does a ResNet-selected image set remain useful across other classifier families?

**Primary downstream metric:** six-class macro-F1 evaluated on **real** validation/tuning groups and, after method freeze, real final test. Secondary: per-class F1, precision, recall, cross-entropy, balanced accuracy, confusion matrix, calibration if probabilities are retained, and generalization on independent-source images. No invented improvement threshold or requirement for positive results.

## 2. Split and contamination protocol

| Set | What may be done | What is forbidden |
| --- | --- | --- |
| R (real train) | train reference, generator adapter, downstream models | sourcing labels from V/T |
| P (synthetic candidates) | train-prompt-family-only, source-reviewed, eligible selection | validation/test prompt families, synthetic published test images |
| V_score | estimate A, non-Acne mean gradient span, b, score-dependent caps | model weight training or final test replacement |
| V_tune | choose beta/gamma/alpha/caps, downstream checkpoint/early stop, compare methods | adding its images to training or reporting it as untouched test |
| T (historical real test) | exactly one locked evaluation after method/selection freeze | selecting method, coefficients, prompts, image set, checkpoints |
| T_external (if obtained) | source-independent confirmation | repeated tuning, unsupported identity/diagnosis claims |
| Synthetic held-out test | optional final cross-domain evaluation | COMPASS selection or training |

**Known historical leakage of knowledge:** prior real-test aggregate scores are available in this repo. Do not use them to choose COMPASS parameters; disclose historical exposure and seek independent source-held-out data if possible.

**Existing reference checkpoint dependency:** original real-only checkpoint may have been chosen via the same old validation split. For an initial pilot disclose this; for stronger final validation select/train a reference without access to either decision pool or implement a prespecified cross-fit protocol. Patient/source grouping cannot be assumed from visual cluster IDs alone.

**Candidate provenance rule:** only train-family generations with reviewed source, rights and image integrity can enter P. Prompt families, exact images, near-copies and generator descendants cannot cross disallowed partitions. The 300-prompt bank has 210 train/45 val/45 test; do not assume ~1,500 images means ~1,500 eligible candidates.

## 3. Track A — estimator validity: measured interventions

A gradient dot product is *not* full-training utility. Separate three checks:

**A0, algebraic correctness (unit test, not research evidence):**
For random candidate i and real validation j, perturb the **affine head** by theta_h - eta*g_i for several small eta values and measure \(\ell_j(\theta_h)-\ell_j(\theta_h-\eta g_i)\). Compare the small-step loss difference divided by eta to D_ij, noting O(eta) approximation error.

**A1, fixed-feature training probe (first empirical test):**
On a preregistered stratified sample of ~30–100 synthetic candidates, train or update the same linear/frozen-feature probe under controlled seeds. Define measured utility by held-out real validation **loss difference** with and without candidate insertion, using identical optimizer/update counts and data sampling. Avoid calling it full-network causal contribution.

**A2, limited full-model insertion/retraining check (stronger but costly):**
For representative high/median/low predicted candidates and a few seeds, compare the frozen real-only starting state followed by controlled extra training with/without the candidate; evaluate on real V_tune with the same compute budget. State explicitly that this is one training recipe and does not establish universal Shapley values.

Metrics for A1/A2: Spearman rho, Kendall tau, sign agreement and bin calibration (high versus low predicted utility), class-conditioned mean loss changes, bootstrap uncertainty over independent real groups, seed variability, correlations with prompt phenotype/family and generation source. Compare against simple confidence/entropy/feature-distance utility controls. Include zero/negative results.

**Do not evaluate A1/A2 on T to decide if COMPASS is good.**

## 4. Track B — subset effectiveness

Use the identical eligible candidate pool P, the same budget k, the same real training set, initial-state strategy, optimizer-step schedule, augmentation transforms, mixture sampling policy, validation partition and training seed policy.

### Fixed k=300 primary pilot controls

| Method | Selection logic | Role |
| --- | --- | --- |
| Real-only | no synthetic image | Reference training control (different image count, matched updates) |
| Full eligible pool | all eligible synthetic images | Historical contextual large-budget condition; NOT an equal-budget comparator |
| Random-k | uniform sample of P, repeated seeds | Essential baseline |
| Dedup-random-k | random after same eligible duplicate gate | Tests whether plain QA explains results |
| Scalar top-k | rank candidate mean signed A over real validation | Individual utility without matrix selection |
| Unweighted CDVM-gradient | source upper-cap LP structure on same gradient A | Published objective structural control |
| Class-balanced CDVM-gradient | balanced U and C, beta=gamma=0 | **Exact COMPASS ablation anchor** |
| Harm-only COMPASS | beta>0, gamma=0 | Increment from class-harm |
| Orth-only COMPASS | beta=0, gamma>0 | Increment from genuine orthogonal score |
| Full COMPASS | beta>0, gamma>0 | Proposed method |
| Ho-He curation | published post-generation homogeneous/heterogeneous selection | Competing post-generation method, when reproducibly implementable |

**Do not call the CDVM-gradient structural baseline a full paper reproduction**: the original paper computes a different attribution matrix.

### Required training controls

- Reinitialize from the **same checkpoint/base weights** for a given architecture and training seed across method arms.
- Preserve actual six-class label map, model preprocessing and identical image augmentation.
- Define the training class sampler and synthetic-to-real ratio explicitly; fix optimizer steps and scheduler, not only epochs.
- Keep validation checkpoint-selection rules identical, using V_tune only. No methods may receive extra tuning or compute without disclosure.
- Match batch size, optimizer, LR schedule and progressive head/backbone unfreezing as closely as the existing FinalRuns code supports.
- Log real and synthetic exposures per class. Report how real-only differs in dataset size and composition.
- Record checkpoint SHA, manifest SHA, exact method coefficients, seed, environment, measured GPU usage and stop reason.

## 5. Controlled parameter tuning

Propose alpha in [0,1], nonnegative beta/gamma and nonnegative caps kappa_j; **no parameters are known to be optimal**. Start by examining score scales/rank and solving small LP examples. Define a *small preregistered* grid, e.g.:

- alpha: {0.1, 0.25, 0.5};
- kappa: fixed percentiles of random-subset per-validation attribution scores **from P and V_score only**;
- beta: {0, 0.5, 1.0} after objective normalization check;
- gamma: {0, 0.1, 0.5} after b nondegeneracy check.

These are examples, not empirically validated settings. Compare baseline tuning fairly; do not run every Cartesian product on full six models. Use V_tune and a documented small search, then lock the method. Because V_tune is used for multiple choices, final confirmation requires T or external source **after freeze**, not uncorrected V_tune significance claims.

## 6. Ablations that isolate the actual research contribution

At fixed k and model:

1. U only (scalar) vs matrix-aware CDVM;
2. unweighted CDVM vs class-balanced CDVM;
3. balanced CDVM vs harm-only (beta);
4. balanced CDVM vs orth-only (gamma);
5. harm-only vs full COMPASS (incremental gamma);
6. orth-only vs full COMPASS (incremental beta);
7. before vs after duplicate-aware eligibility filter;
8. LP top-k rounded vs same LP with positive-improvement swaps;
9. earlier versus saturated reference scoring checkpoints if gradients degenerate;
10. different k and, later, subset transfer to other architectures.

If a term contributes no robust benefit, report it and consider removing it in an explicitly versioned new hypothesis rather than secretly changing COMPASS v2.

## 7. Budget and architecture sequence

**Initial:** k=300, reference scorer real-only ResNet-50, downstream ResNet-50.

**Only after positive/meaningful pilot:** k=100 and 600, optionally 1000 if n_eligible>=1000; no val/test synthetic substitution. Use separate optimized subsets for each budget; do not assume k=100 is nested in k=300.

**Cross-architecture:** hold one ResNet-selected manifest fixed and train DINOv2, ConvNeXt and/or EfficientNet first; expand to PanDerm and VMamba only after their own checkpoint and CUDA/dependency preflights. All six architectures are available as prior work, but six fresh full runs are NOT prerequisite to initial method screening.

Distinguish:
- transfer of one ResNet-selected set across architectures; and
- model-specific rescoring/reselection, which is a distinct, more expensive secondary experiment.

## 8. Statistical analysis

- Use **paired comparisons** on the same real examples and identical seeds where possible.
- Separate variability from **training initialization** versus test-sample/group bootstrap uncertainty.
- Prefer grouped/patient-level bootstrap only when group provenance is reliable; label inferred visual groups appropriately.
- Report per-class confusion matrices and subgroup/source checks; with one augmented class, non-Acne harm is central.
- Acknowledge class imbalance and uneven real test supports; macro-F1 and cross-entropy answer different questions.
- For a prespecified family of multiple formal comparisons, declare adjustment (e.g. Holm), confidence interval procedure and number of independent replications. Single-run deltas of 0.001 are not significance.
- Provide runtime/VRAM and actual selected-image diversity/morphology audit as diagnostics, not proof of clinical realism.

## 9. Stop / go rules

**GO to subset experiments** only if signed D is nondegenerate, head mathematics correct and Track A shows useful empirical signal or a carefully justified alternate proxy is documented.

**GO to all six models** only after fair ResNet pilot, key ablations, source/label audits and uncertainty suggest a reproducible scientific effect. Negative outcomes are publishable knowledge but do not justify claiming superiority.

**GO to final evaluation** only when code, coefficients, selected images, checkpoint initialization and analyses are *frozen and hash-recorded*. Never tune after reading final test results.

**GO to writing a claims-based research paper** only when there are genuine measured results, close prior-work comparison, reproducibility, data/license audits, limitations and trustworthy independent evaluation. Do not claim clinical diagnostic performance based on dataset labels alone.
