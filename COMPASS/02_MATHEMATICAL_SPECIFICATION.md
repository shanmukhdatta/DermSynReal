# 02 — COMPASS v2: mathematical algorithm and complete derivation

**Full name:** Class-Orthogonal Matrix Pruning for Asymmetric Synthetic Selection.

**Status:** proposed mathematical specification. These equations define a testable algorithm, not proven full-training utility, clinical correctness, novelty or generalization. All quantities are computed **before mixed-model training**, using a separately trained real-only reference model.

## 1. Data, notation and decisions

Let

- \(R=\{(x,y)\}\): frozen real six-class training set;
- \(V_s=\{(v_j,y_j)\}_{j=1}^{m}\): **real** scoring-validation examples, all six classes represented;
- \(V_t\): distinct real tuning-validation subset for method, hyperparameter and checkpoint choices;
- \(T\): existing real test, excluded from new method selection;
- \(P=\{(x_i,a)\}_{i=1}^{n}\): **eligible**, reviewed synthetic Acne images, assigned label \(a\);
- \(\theta_0\): saved **real-only** reference classifier, first ResNet-50;
- \(k\): exact budget of selected candidates, initially 300 if \(n\ge300\);
- \(z\in\{0,1\}^{n}\): selected-image indicator, \(\mathbf1^\top z=k\).

The goal is not to classify images with COMPASS itself. Its output is a **manifest** of selected synthetic image IDs. Downstream training then uses \(R\cup P_z\) to train a new classifier using the existing architecture pipeline.

## 2. Reference classifier: forward propagation

Input \(x\) undergoes deterministic, checkpoint-compatible image decoding, orientation, resize/pad/crop and normalization. **Never apply stochastic augmentation or dropout when scoring utility.**

A standard affine-head reference model is

$$h(x)=f_{\theta_b}(x)\in\mathbb R^d,$$

$$s(x)=Wh(x)+b\in\mathbb R^6,\quad W\in\mathbb R^{6\times d},\ b\in\mathbb R^6,$$

$$p_c(x)=\frac{\exp(s_c(x))}{\sum_{q=1}^{6}\exp(s_q(x))},\quad
\ell(x,y)=-\log p_y(x).$$

Here \(s(x)\) are logits, \(p(x)\) probabilities, and \(\ell\) cross-entropy. The **class order** MUST be the actual checkpoint order: Acne, Fungal_infection, Hyper_Pigmentation, Normal_Skin, Skin_cancer, Vitiligo.

Check the actual saved ResNet head first; if it is multi-layer or uses postprocessing, the simple affine identities below no longer hold without adaptation. In that case use verified head autograd or an explicitly documented affine probe. Do not silently apply a wrong formula.

## 3. Backward propagation: the six-class head gradient

With one-hot label \(e_y\), differentiate the loss w.r.t. each logit:

$$r(x,y)=\frac{\partial\ell}{\partial s}=p(x)-e_y.$$

Because \(\partial s_c/\partial W_{cq}=h_q\) and \(\partial s_c/\partial b_c=1\),

$$\frac{\partial \ell}{\partial W_{cq}}=r_ch_q,\qquad
\nabla_W\ell=rh^\top,\qquad \nabla_b\ell=r.$$

Introduce the augmented feature \(\widetilde h=[h;1]\in\mathbb R^{d+1}\). Then the flattened entire affine-head gradient is

$$\boxed{g(x,y)=\mathrm{vec}(r\widetilde h^\top)\in\mathbb R^{6(d+1)}.}$$

**Scoring versus training:** For COMPASS scoring, use deterministic forward features and this analytic gradient. The generator's SD2.1 LoRA parameter gradients are in a **different parameter space and must not be mixed**. For later mixed classifier training, full model loss/backpropagation/optimizer steps are performed normally according to each model's recorded training recipe.

## 4. Image-level utility: signed first-order approximation

Let \(g_i=g(x_i,a)\) for candidate \(i\), and \(g_j=g(v_j,y_j)\) for real validation image \(j\).

Consider a hypothetical small **head-only** SGD update \(\theta_h'=\theta_h-\eta g_i\). Taylor expansion around the real-only checkpoint gives

$$\ell_j(\theta_h-\eta g_i)
=\ell_j(\theta_h)-\eta\,g_j^\top g_i+
\frac{\eta^2}{2}g_i^\top H_j(\theta_h^*)g_i.$$

Thus the local real validation **loss improvement** is

$$\Delta_{ij}(\eta)=\ell_j(\theta_h)-\ell_j(\theta_h')
=\eta g_i^\top g_j+O(\eta^2\|g_i\|^2).$$

Define

$$\boxed{D_{ij}=g_i^\top g_j.}$$

- Positive \(D_{ij}\) predicts local **loss reduction** on real image \(j\).
- Negative \(D_{ij}\) predicts local **loss increase**.
- Near-zero \(D_{ij}\) can mean weak effect or gradient saturation.

This is **not an exact Leave-One-Out effect**, not the utility of an example under full-network Adam fine-tuning, and not a direct estimate of macro-F1. It requires empirical verification (Track A).

### 4.1 Exact identity for efficient all-to-all scoring

The Frobenius dot product of two rank-one head-gradient matrices factorizes:

$$\begin{aligned}
D_{ij}
&=\langle r_i\widetilde h_i^\top,r_j\widetilde h_j^\top\rangle_F\\
&=\mathrm{tr}\big((r_i\widetilde h_i^\top)^\top(r_j\widetilde h_j^\top)\big)\\
&=\boxed{(r_i^\top r_j)(\widetilde h_i^\top\widetilde h_j)}.
\end{aligned}$$

Therefore, with candidate residuals \(R_P\in\mathbb R^{n\times6}\), real residuals \(R_V\in\mathbb R^{m\times6}\), augmented features \(H_P\in\mathbb R^{n\times(d+1)}\) and \(H_V\in\mathbb R^{m\times(d+1)}\),

$$\boxed{D=(R_PR_V^\top)\odot(H_PH_V^\top)\in\mathbb R^{n\times m}.}$$

This **avoids per-candidate backbone backward passes**. Compute matrix products in batches; cache image IDs and model/checkpoint hashes with features. For \(n=1500,m=1420\), \(D\) contains 2.13 million entries (~8.52 MB float32 before solver buffers).

### 4.2 Normalization

Keep raw \(D\) for finite-difference checks. Choose a single positive scale \(s\), computed by a fixed documented rule from the **candidate-to-\(V_s\)** scoring matrix only, e.g. median nonzero \(|D_{ij}|\); never use \(V_t\) or \(T\) performance to set \(s\). If all scores are tiny/nonfinite, fail the gate instead of inflating noise.

$$\boxed{A_{ij}=D_{ij}/s.}$$

Record \(s\), dtype, min/max, percentiles, sign distribution and fraction of tiny entries. Use the same \(s\) in all methods and the orthogonal score.

## 5. Class-mean gradients and orthogonal decomposition

For each real validation class \(c\),

$$\bar g_c=\frac1{m_c}\sum_{j:y_j=c}g_j,\qquad m_c>0.$$

Build the **five non-Acne** mean-gradient matrix

$$H=[\bar g_{c_1},\ldots,\bar g_{c_5}]\in\mathbb R^{6(d+1)\times5}.$$

Compute rank-revealing thin SVD \(H=U\Sigma V^\top\). Retain singular vectors above a prespecified numerical tolerance. Let \(Q\in\mathbb R^{6(d+1)\times r}\), \(Q^\top Q=I_r\), \(r\le5\), span the retained column space. Define the orthogonal complement action

$$\boxed{g_i^\perp=g_i-Q(Q^\top g_i)}$$

and the **class-orthogonal Acne-benefit score**

$$\boxed{b_i=\bar g_a^\top g_i^\perp/s.}$$

Never allocate a dense \(p\times p\) projector; use the rank-\(r\) matrix \(Q\).

### 5.1 Proof of claimed orthogonality

Since \(\mathrm{col}(H)\subseteq\mathrm{col}(Q)\), \(H=QB\) for some \(B\). Then

$$\begin{aligned}
H^\top g_i^\perp
&=B^\top Q^\top(g_i-QQ^\top g_i)\\
&=B^\top(Q^\top g_i-Q^\top QQ^\top g_i)=0.
\end{aligned}$$

Thus \(g_i^\perp\) is orthogonal **only to the five real non-Acne class-average head-gradient directions**, in exact arithmetic. Numerical tests must check tolerance-scaled residuals.

**This does not prove that training with the original synthetic image leaves non-Acne gradients/precision/recall unchanged.** Final training uses original images and gradients, NOT a projected update.

Degeneracy checks: record rank \(r\), mean-gradient norms, \(\|\bar g_a-Q Q^\top\bar g_a\|\), percentiles of \(b_i\). A vanishing residual means the orthogonal score carries no measurable signal.

## 6. Published CDVM mechanism: precise baseline distinction

**Published method:** Brajovic et al., IJCAI 2026, *Constraint-Data-Value-Maximization*. It builds train-to-evaluation attribution and rewards total attribution while **penalizing excessive attribution on each evaluation example above a soft upper cap**. It is NOT a guaranteed lower-bound coverage optimization.

For our gradient A and **unnormalized** \(u_j(z)=\sum_i z_iA_{ij}\), define the published **optimization structure** baseline

$$\boxed{
F_{\mathrm{CDVM\text{-}grad}}(z)=
\alpha\sum_j u_j(z)-(1-\alpha)\sum_j[u_j(z)-\kappa]_+.
}$$

Its LP relaxation has \(0\le z_i\le1,\sum_i z_i=k\). We **replace the paper's original MSR/subset-trained attribution estimator** with our gradient proxy. Therefore, call this **CDVM-gradient optimization transfer**, not a reproduction of the paper's complete valuation method or original results. A faithful implementation of the source estimator on a small control is optional for stronger comparison.

### 6.1 Class-balanced CDVM anchor

We next define a **separate, transparently adapted** baseline which is the exact \(\beta=\gamma=0\) COMPASS ablation.

Let the per-selected-sample average attribution for validation image \(j\) be

$$v_j(z)=\frac1k\sum_i z_iA_{ij}.$$

Set weights \(w_j=1/(6m_{y_j})\), so each class receives total weight \(1/6\) and \(\sum_jw_j=1\).

Define

$$\bar v_c(z)=\frac1{m_c}\sum_{j:y_j=c}v_j(z),$$

$$U(z)=\sum_jw_jv_j(z)=\frac16\sum_c\bar v_c(z),$$

$$C(z)=\sum_jw_j[v_j(z)-\kappa_j]_+.$$

The **class-balanced CDVM-gradient control** is

$$\boxed{F_B(z)=\alpha U(z)-(1-\alpha)C(z).}$$

Caps \(\kappa_j\ge0\) must be chosen by a predeclared rule (e.g. from score-pool random-budget attribution quantiles) and locked for each comparison. Different normalization from published unweighted CDVM **must be disclosed**.

**Cap derivative:** For scalar \(v\), \(\alpha v-(1-\alpha)[v-\kappa]_+\) has slope \(\alpha\) below \(\kappa\) and \(2\alpha-1\) above. So alpha above 0.5 still rewards extra concentration at reduced rate. There is **no universal diversity or morphological coverage guarantee**.

## 7. COMPASS: asymmetry, non-target harm and full objective

Generated candidates are assigned to target class \(a=\) Acne; the five remaining classes are **protected targets**.

Predict mean class effect:

$$\bar v_c(z)=\frac1{m_c}\sum_{j:y_j=c}v_j(z).$$

Define a penalty ONLY for *predicted negative* mean effect on each non-Acne class:

$$\boxed{R(z)=\frac15\sum_{c\ne a}[-\bar v_c(z)]_+.}$$

Here \([x]_+=\max(0,x)\). A candidate predicted to improve a non-Acne class is **not penalized** merely because it affects that class.

The proposed discrete objective is

$$\boxed{\begin{aligned}
\max_{\substack{z\in\{0,1\}^{n}\\\mathbf1^\top z=k}}\quad
&\alpha U(z)-(1-\alpha)C(z)\\
&-\beta R(z)+\frac{\gamma}{k}\sum_i b_i z_i.
\end{aligned}}$$

Parameters \(0\le\alpha\le1,\beta,\gamma\ge0,\kappa_j\ge0\). All terms use the same A scale; dimensionless weights are **hyperparameters**, not universal constants.

**Four exact ablations:**

- \(\beta=\gamma=0\): balanced CDVM-gradient baseline.
- \(\beta>0,\gamma=0\): harm-only.
- \(\beta=0,\gamma>0\): class-orthogonal-only.
- \(\beta>0,\gamma>0\): full COMPASS.

Test all four with the same data, A, alpha, caps, solver, budget, tie policy and seed. Preserve the **unweighted CDVM-gradient** as an additional source-structure comparison.

**Novelty boundary:** using signed class-mean harm and class-orthogonal target gradients inside a CDVM-style selection objective is a *proposal*, NOT automatically new compared with class-aware sample selection, gradient surgery, robust coreset methods, or multiobjective learning. A targeted closest-work novelty audit remains necessary.

## 8. Exact LP relaxation

Relax selection variables to \(0\le z_i\le1\). Introduce \(t_j\ge0\) for positive cap excess and \(q_c\ge0\) for negative mean class contribution. Solve

$$\boxed{\begin{aligned}
\max_{z,t,q}\quad&
\alpha\sum_jw_jv_j(z)
-(1-\alpha)\sum_jw_jt_j
-\frac\beta5\sum_{c\ne a}q_c
+\frac\gamma k\sum_i b_i z_i\\
\text{s.t.}\quad&
t_j\ge v_j(z)-\kappa_j,\quad t_j\ge0,\\
&q_c\ge-\bar v_c(z),\quad q_c\ge0\quad(c\ne a),\\
&\mathbf1^\top z=k,\quad 0\le z_i\le1.
\end{aligned}}$$

Because \(v_j(z)\) and each class mean are **linear in z**, this is a linear program.

Implementation: SciPy HiGHS minimizes, so negate the objective; build appropriate sparse constraint rows; use float64 and verify primal feasibility, cardinality, bounds and objective sign. For positive coefficients, optimal slacks equal hinge values. If a coefficient is zero, the corresponding slack can be nonunique without affecting objective.

**Feasibility:** with \(1\le k\le n\), fractional z of sum k exists; unbounded-above nonnegative slacks can satisfy all inequalities, so a cap or harm penalty does **not** make the displayed LP infeasible. Numerical/coding errors can still cause solver failure.

**Upper bound:** every binary feasible z is included in the LP feasible region. Therefore the *best* relaxed objective is \(\ge\) the globally best integer objective. This does **not** guarantee that a rounded LP solution is close to optimum.

## 9. Exactly-k final selection after LP

1. Require solver success, finite z/t/q and constraint residuals within tolerance.
2. Rank fractional z descending; break ties by stable candidate ID. Take exactly k **distinct eligible IDs**.
3. Re-evaluate the **binary COMPASS objective** on the selected IDs, not the fractional LP objective.
4. Attempt positive-improvement one-for-one swaps between selected and unselected eligible candidates, updating v and class means; preserve all eligibility/dedup constraints, exact cardinality and a declared compute budget.
5. Save final objective, LP bound, rounded objective, repaired objective and gaps; run tiny exact enumeration / trusted MILP unit tests.

**No claim of global optimality** after local swaps. The paper's LP + top-k and our optional swap repair must be clearly distinguished as procedures.

## 10. Algorithm pseudocode (complete order)

~~~text
Inputs: frozen R, V_score, V_tune, T (never for selection), eligible P,
        real-only theta0, class order, budget k, alpha, kappa, beta, gamma.
Assertions: 1<=k<=|P|; V_score has all classes; P train-family-only and QA-approved;
            hashes and group IDs valid; checkpoint weights and preprocessing match.

1. Load theta0; scoring model in eval mode; verify 6-logit affine head.
2. For P and V_score: forward backbone -> h, affine head -> logits, softmax -> p.
3. Compute one-hot labels, residuals r=p-onehot(y).
4. Build D=(R_P @ R_V.T) elementwise (H_P @ H_V.T).
5. Verify sampled gradient dot products vs autograd; check tiny-step loss differences.
6. Determine positive fixed s from scoring data; A=D/s; save original D.
7. Compute six class-mean real head gradients, non-Acne Q, per-candidate b.
8. Build class weights w_j=1/(6*m_class(j)), class means, soft caps.
9. Solve unweighted CDVM-gradient, balanced CDVM-gradient and COMPASS LPs.
10. Verify solver output; deterministic exact-k top weights; improve with swaps.
11. Save manifest IDs, ranks, scores, hashes, origin prompt, checkpoint SHA, solver diagnostics.
12. For each downstream control, train R + chosen P from MATCHED initialization
    and training schedule; evaluation uses V_tune only.
13. Compare utility-estimator validity, macro-F1, class-wise effects,
    ablations and seeds; lock a method before using final real T.
Output: selected synthetic ID manifest, audit logs and experimental evidence.
~~~

## 11. Runtime/memory estimates: what is and is not known

- Deterministic feature forward passes: \(O((n+m)\cdot\text{reference forward cost})\), GPU batching according to real T4 profiling.
- Matrix multiplication: \(O(nm(d+6))\) arithmetic, cache features/residuals.
- Non-Acne orthogonality: thin SVD of p×5 matrix, **no p×p projection allocated**.
- LP: roughly \(n+m+5\) variables plus constraints; actual CPU time/peak RAM must be benchmarked. Do not assert millisecond runtime.
- Naive complete swap pass: \(O(k(n-k)m)\) objective work, reducible with cached v and vectorized deltas; log approximations.
- Final classifier FULL fine-tune: use original training notebooks, checkpoint formats, GPU and genuine backprop; **not** captured by scoring-runtime estimates.

## 12. Required mathematical validation

- Autograd comparison: independently compute head gradients for sampled images and compare D identities with tight relative/absolute tolerance.
- First-order sign and magnitude: evaluate real validation loss for tiny \(\eta>0\) and compare loss differences with \(\eta D_{ij}\), allowing second-order residual.
- Orthogonality: \(Q^\top Q\approx I\), \(H^\top g_i^\perp\approx0\), degenerate/rank-deficient tests.
- LP: unit-test objective sign, cap/harm hinge values, alpha boundary, beta=gamma=0 equality, finite solution, \(\sum z=k\), all inequalities, upper-bound property on tiny exhaustive problems.
- Rounding: exactly k unique eligible IDs, permutation-stable ties, no decrease from accepted swaps, no train/val/test prompt crossing.
- Scientific: utility estimates must correlate with *measured interventions* and class-wise downstream outcomes before claiming they work.

See [06_TESTS_AND_DATA_CONTRACTS.md](06_TESTS_AND_DATA_CONTRACTS.md) for implementable assertions and [05_EXPERIMENTS_AND_VALIDATION.md](05_EXPERIMENTS_AND_VALIDATION.md) for validation design.

## 13. Limits of claims

There is **no theorem here** that COMPASS maximizes real macro-F1, guarantees morphological coverage, removes all artifacts, preserves every class boundary, or produces medically correct images. Orthogonality is only against five mean **head** gradients at one checkpoint. The score is only a local proxy; real classifier training with Adam/progressive fine-tuning is nonlinear. Clinical label/source confounding and independent patient/source splits remain under audit.

The method is ready for **implementation and falsifiable experiments**, not ready for a publication novelty claim.
