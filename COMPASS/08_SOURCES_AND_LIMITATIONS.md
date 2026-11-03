# 08 — Sources, source attribution, mathematical verification, and limitations

## Primary research foundations (not originally invented by COMPASS)

**Constraint-Data-Value-Maximization (CDVM)** — Danilo Brajovic, David A. Kreplin and Marco F. Huber, IJCAI 2026: [primary proceedings](https://ijcai.org/proceedings/2026/271), [extended arXiv](https://arxiv.org/abs/2605.11312). The source paper penalizes **excessively concentrated attribution above an upper cap** and optimizes a fixed retained budget. It computes its attribution matrix with sampled training subsets / a maximum-sample-reuse mechanism. COMPASS uses the *selection optimization structure* on **new candidate-to-real gradients**, a substitution we must evaluate independently. Do not claim CDVM's original benchmark results validate our gradient-proxy transfer. Do not copy Gemini's incorrect lower-bound coverage constraint.

**Post-Generation Curation of Synthetic Images via Homogeneous-Heterogeneous Splitting** — 2026 paper: [arXiv:2607.02637](https://arxiv.org/abs/2607.02637). A relevant strong baseline for selecting generated images after synthesis, not an invented new concept.

**TRAK: Attributing Model Behavior at Scale** — Park et al., ICML 2023: [arXiv:2303.14186](https://arxiv.org/abs/2303.14186). Attribution is an existing research field; our simple head-gradient dot product is **not** full TRAK.

**GLISTER: Generalization based Data Subset Selection** — Killamsetty et al., AAAI 2021: [arXiv:2012.10630](https://arxiv.org/abs/2012.10630). Using validation gradient alignment for subset choice predates COMPASS.

**SIMILAR: Submodular Information Measures Based Active Learning** — Kothawade et al., NeurIPS 2021: [NeurIPS paper](https://proceedings.neurips.cc/paper/2021/file/9af08cda54faea9adf40a201794183cf-Paper.pdf). This is a comparison/different possible future approach, not part of current COMPASS v2.

**DataInf: Efficiently Estimating Data Influence in LoRA-tuned LLMs** — Kwon et al., ICLR 2024: [arXiv search](https://arxiv.org/search/?query=DataInf%3A+Efficiently+Estimating+Data+Influence+in+LoRA-tuned+LLMs&searchtype=all). It inspired *thinking about class effects*, but **COMPASS does not implement DataInf's swapped-inverse formula**, and generator-side LoRA gradients are not a proxy for classifier-head gradients.

**Data-OOB: Out-of-bag Estimate as a Simple and Efficient Data Value** — Kwon and Zou, ICML 2023: [PMLR](https://proceedings.mlr.press/v202/kwon23e.html). Useful baseline family, not part of the new COMPASS optimization.

## Existing project data and code (source of factual project status)

- [Main repo research README](../README.md).
- [Acne prompt definitions](../prompts/Acne/01_Acne/acne_all_300.jsonl) and per-split CSVs.
- [Generation/Acne README](../notebooks/Generation/Acne/README.md): what smoke logging actually supports.
- [Synthetic preprocessing README](../notebooks/Preprocessing/Synthetic_Data/README.md): review, prompt split and approved train pool.
- [Training FinalRuns](../notebooks/Training/FinalRuns/README.md): six architectures and checkpoint caveats.
- [Cross-domain audit](../reports/experiments/2026-11-cross-domain/FINAL_CROSS_DOMAIN_AUDIT.md): 36 records, arithmetic verification and unresolved integrity issues.
- [Research status](../docs/RESEARCH_STATUS_2026-11.md) and [outstanding audits](../docs/NEXT_AUDITS.md).

## What mathematics COMPASS actually derives

1. For an affine CE head, \(\nabla_W\ell=(p-e_y)h^\top\), \(\nabla_b\ell=p-e_y\). These are straightforward calculus identities.
2. A small SGD head update predicts a signed validation-loss change to first order, with second-order error. This is **local Taylor approximation**, not an empirical full-training utility theorem.
3. Head-gradient dot products factorize as \((r_i^\top r_j)(\widetilde h_i^\top\widetilde h_j)\), which is **algebraically exact** for the affine head.
4. A thin-QR/SVD projector \(g_i^\perp=g_i-Q(Q^\top g_i)\) is orthogonal to the **span of five non-Acne validation class-mean head gradients**. Not to every image or pathology.
5. Upper-cap and non-Acne-harm hinges are linearizable with nonnegative slacks, producing an LP relaxation. The relaxed optimum is an **upper bound** for binary exact-k optimization; top-k rounding/local swaps have **no general global optimality guarantee**.
6. A positive signed dot product is predicted *loss benefit*, so a protected-class penalty must target **negative average benefit**, not all alignment with other-class gradients.

## What is NOT mathematically or empirically established

- Improvement over published CDVM, Ho-He, random selection or top-k.
- Exact attribution of a synthetic image to multi-epoch Adam/full-backbone classifier training.
- Guaranteed performance on all six architectures; class-average harm penalty might conceal adverse subgroups.
- Automatic discovery of true clinical lesions, elimination of hallucinations, skin-tone fairness or absence of generation memorization.
- Proven morphological coverage or hard protection of Fungal Infection, Hyperpigmentation, Vitiligo, Normal and Skin Cancer boundaries.
- An original algorithmic theorem or CVPR-level novelty; closest-work search is still needed.
- Independent patient/source disjointness, label correctness, licensing and source-confounding freedom in the existing real collection.
- Full Kaggle execution of COMPASS, saved selected-image manifests or any COMPASS-specific macro-F1 results.

## Why the chosen method remains a worthwhile test

The main repo reports real-only training beating mixed on real test for five of six architectures; those are preliminary descriptive results, not causal evidence of bad synthetic data. Selecting a small **train-origin-only** synthetic subset with signed real-validation effects is therefore a concrete, falsifiable investigation. Matrix-aware selection may behave differently from scalar ranking; a class-aware term may or may not help. The orthogonal score is the experimentally optional, explicitly ablated third component.

## Research integrity and ethical requirements

- Dataset labels and prompt categories are **not clinician-confirmed diagnoses**.
- Photographs of faces may have privacy/rights/consent constraints. Do not publish identifiable originals, original URL tracebacks, unauthorized images or biometric metadata.
- Avoid medical-device or clinical-deployment claims.
- Do not infer age, demographic fairness or individual patient medical status from image appearance without a justified, appropriate audit protocol.
- The previously reported real test is not fully pristine to exploratory knowledge; lock COMPASS first and seek genuinely independent source-held-out evidence.
- Any revision to methods or budget after experimental feedback gets a new version with an auditable change log.
- Report null outcomes and failure modes rather than asserting success by design.

**Recommendation:** Build and verify implementation according to [the mathematical specification](02_MATHEMATICAL_SPECIFICATION.md) and [the experimental protocol](05_EXPERIMENTS_AND_VALIDATION.md); use this file to prevent accidental misattribution of existing methods as the project's own innovation.
