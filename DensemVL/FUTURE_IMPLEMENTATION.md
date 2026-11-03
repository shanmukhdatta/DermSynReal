# Exact remaining implementation plan — no redundant full retraining

## Question to settle

**Why is real-only→real macro-F1 high (six-model mean 0.9630) while synthetic-only→real is 0.6825?** Candidate explanations: original-source shortcut availability; differing acquisition modalities/class balance; synthetic morphology/quality/diversity problems; prompt-family overlap; label ambiguity; model/preprocessing artifacts. Distinguish **association** from **causation** and do not assume a single cause without controlled tests.

## Priority gates and deliverables

| Gate | Work to execute | Input | Required output | Stop/go |
|---|---|---|---|---|
| G0 — archive | Obtain 18 original checkpoint run configs/SHAs, 36 per-image prediction files, actual six class generation/LoRA manifests | Private Kaggle outputs | versioned private evidence ledger and approved aggregates | Do not rerun six backbones just to recreate tables |
| G1 — real confounding (**highest priority**) | Link verified acquisition-source IDs; quantify source×class; apply controlled standardized view to **saved ResNet50 and PanDerm classifiers** (with exact transforms); if clinically justified inspect lesion vs nonlesion regions | Real frozen split, checkpoints, source registry, model transforms | source-class contingency, paired macro-F1 and false-source-cue sensitivity | If strong shortcut reliance, choose source-control intervention; otherwise don't claim no confounding |
| G2 — synthetic quality (**parallel**) | Stratified blinded real/synthetic panels across six classes; measure label-consistent morphology, anatomy, diversity, repeated appearance, source-style; involve qualified reviewer | Private generation images with prompt/adapter/seed lineage | accepted/rejected rates, subtype coverage, inter-rater summary, per-class failure taxonomy | Only select synthetic-quality intervention supported by failures |
| G3 — statistics (**parallel as inputs permit**) | Reconcile six minor reproduced real-test differences, matched per-image errors, grouped CIs, calibration | 36 prediction files, visual-group IDs | paired results/CI and reproducibility ledger | Do not claim meaningful mixed effect without intervals |
| G4 — narrow integrity check (**parallel**) | Recompute 77 pHash candidates using **original** `imagehash.phash` and freeze source family split, verify original synthetic prompt-family ID metadata | Original manifest + private synthetic lineage | candidate disposition table; actual prompt-family overlap | No wholesale resplitting unless actual contamination proved |
| G5 — **one corrective method**, after G1/G2 | E0 real-only vs existing mixed vs one matched controlled correction (e.g. quality-selected, morphology-aware or source-balanced synthetic augmentation) | Frozen real train/val/test, accepted synthetic train, same architectures and budgets | real-test macro-F1 by class, uncertainty, selected ablations, quality/source controls | Run 2 representative backbones first; expand only if meaningful evidence |
| G6 — independent validation | Evaluate best method on new original-source real set with adequate per-class coverage and reviewed labels | External/held-out original source | macro-F1 + failure/clinical limitations | Absence must be disclosed; no source-independent claims |
| G7 — paper | Update [paper.md](paper.md) and existing LaTeX without changing historical evidence; incorporate only measured approved results | G0–G6 reports | ≤8-page main draft, reproducibility/ethics/limits, citations and figures | No asserted CVPR novelty or acceptance until contribution is proven |

## Experiments to avoid

- **No** generic repeated source detector: the overnight binary source probe is already measured; controlled source CNN runs are additional only if their exact new control is needed.
- **No** full six-architecture retraining yet: 18 regimes already exist; start with two candidate backbones and matched budget only if correcting a diagnosed issue.
- **No** unvalidated source-held-out label from folders; site ID is not a disease label.
- **No** surrogate-Phase-7 score presented as what the original six pretrained classifiers learned.
- **No** random mask experiment that destroys disease morphology and claims shortcut causation.
- **No** synthetic test adaptation, post-hoc test-based quality threshold, or leakage of real validation/test images to generator LoRA training.
- **No** paper-level causal language based solely on source classifier AUROC or visually poor synthetic examples.

## Proposed controlled correction arms (provisional until G1/G2)

| Arm | Data | What is isolated |
|---|---|---|
| E0 | Frozen real train only | Baseline |
| E1 | Frozen real train + original synthetic train | Existing mixed baseline |
| E2 | Frozen real + **random synthetic** subset of size N from same candidate pool | Quantity-matched selection control |
| E3 | Frozen real + **quality-selected/morphology-selected** synthetic subset of **same N and class budgets** | Method versus random subset |
| E4 (ablation) | E3 with one component removed or source-balanced correction | Contribution of one proposed step |

Use validation-only choice; real test stays untouched until protocol frozen. If no new method beats E2 on independently held-out real data, report a careful negative result rather than fabricating novelty. Paper writing can proceed simultaneously without filling unmeasured result cells.

### Practical parallel resources

CPU: G0 metadata ledger, G2 contact sheets/aggregation, G3 stats after predictions, G4 pHash reconciliation. GPU T4: G1 checkpoint forward evaluations and later G5 two model correction arms. Separate Kaggle version snapshots; never promise notebook jobs will complete unattended or under a particular time.
