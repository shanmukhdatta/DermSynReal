# 06 — Input/output schemas, mathematical unit tests and error prevention

All paths below are **proposed future outputs**, not committed datasets, confirmed Kaggle mounts or completed experimental artifacts.

## 1. Eligible synthetic-candidate manifest (private Kaggle input)

Required fields, one row per candidate:

| Column | Meaning / validation |
| --- | --- |
| candidate_id | globally unique stable pseudonymous string |
| relative_image_path | must resolve under approved mounted image root; no public patient data |
| sha256 | actual current image bytes; recalculate and compare |
| assigned_label | Acne only for first COMPASS experiment |
| prompt_id | link to [Acne prompt bank](../prompts/Acne/01_Acne/) |
| prompt_group_id | entire family stays in its assigned partition |
| prompt_partition | must be train |
| generation_seed | actual generation seed, not inferred from filename |
| generator_model_id / revision | original SD 2.1 source and exact revision |
| lora_id / revision | particular adapter, or explicit base-only arm |
| generation_run_id | disambiguate multiple runs of same prompt/seed |
| qa_accepted | true only with documented image review |
| license_status | permitted or explicitly verified; unknown excluded pending audit |
| duplicate_group_id | hash/near-copy group; preserve group policy |
| source_training_split_verified | check generator LoRA did not use V/T |

Never replace missing values with fabricated defaults. If the existing generator export lacks a field, flag it missing and recover provenance from real saved logs or quarantine the sample.

## 2. Real-data scoring manifests

Fields: image_id, relative_image_path, sha256, class_name, class_index, frozen_split, group_id, group_id_kind, source_id (if available), label_provenance and license_status. group_id_kind must distinguish verified patient identity from inferred visual similarity and unknown.

**V_score and V_tune cannot overlap by image or trusted group.** Every class must have nonzero count in V_score. Label indices must match ResNet checkpoint index order and downstream notebooks.

## 3. Attribution cache contract

Store:

~~~text
reference_checkpoint_sha256
real_split_manifest_sha256
candidate_manifest_sha256
V_score_manifest_sha256
preprocessing_config_sha256
git_commit_sha
class_names_in_checkpoint_order
candidate_ids [n], validation_ids [m]
candidate_embeddings [n,d]
validation_embeddings [m,d]
candidate_residuals [n,6]
validation_residuals [m,6]
D_raw [n,m], A_scaled [n,m], positive_scale_s
non_acne_basis_Q [6(d+1),r], basis_rank_r
orthogonal_b_scores [n]
dtype, ordering, software_versions, generated_timestamp
~~~

**Never** load an A from a different candidate order, V_score ID order, checkpoint, class mapping, preprocessing or normalization scale. Metadata must be part of the cache key.

## 4. Selection manifest contract

Columns: selection_run_id, method_name, method_version, candidate_id, rank, selected (bool), k, alpha, beta, gamma, cap_rule_id, fraction_z, candidate_sha256, score_scale_s, A_hash, code_git_sha, seed, solver_status, LP_objective, rounded_binary_objective, repaired_binary_objective, elapsed_seconds, all corresponding input manifest hashes.

For a public version, omit internal/private image paths and personally identifying data. Save a separate private path resolver in Kaggle.

## 5. Mandatory analytic tests

### Head gradients

- Manually build r=p-onehot(y) and analytical gradW=r outer h, gradb=r.
- Compare sampled entries with torch.autograd on the **exact** loaded head and logits.
- Verify pairwise D against both flattened autograd dot products and factored formula.
- For tiny eta (multiple magnitudes), compare measured validation loss difference with eta*D to verify first-order behavior.
- Test a confidently wrong label, saturated logits, exact ties, zero features and finite values.
- Never treat this as full-training attribution correctness.

### Class-orthogonal projection

- Q.T@Q approximately identity on retained rank.
- For every tested g, g_perp=g-Q(Q.T@g).
- H.T@g_perp approximately zero **relative to the scale of H and g**.
- Identity/decomposition: g approximately Q(Q.T@g)+g_perp.
- Orthogonal rank 0, rank-deficient H and vanishing Acne residual must behave predictably.
- No dense projector p×p allocation.

### LP and objective

- Test CDVM with upper cap **t >= v-kappa**, not Gemini's mistaken lower coverage constraint.
- Verify q_c>=-mean_v_c and q_c>=0; harm penalty activates ONLY for negative class means.
- Verify beta=gamma=0 yields exact same balanced CDVM control, with same A, weights, caps, solver and rounding.
- Test alpha=0/0.5/1, different kappa regimes, beta=0, gamma=0 and positive values.
- Confirm minimization sign when using scipy.optimize.linprog; compare computed objective to explicitly evaluated objective.
- Verify all candidate z in [0,1], sum z=k, slack residuals and solver success.
- Tiny n<=12: exhaustive subset enumeration and LP upper-bound comparison.
- Large sparse/dense objective must give matching values on a small test.

### Discrete selection

- Exactly k unique IDs and IDs subset of eligible approved manifest.
- Stable sorted-ID tie breaking, stable reorder/permutation tests.
- Positive swap acceptance must **never** reduce the true binary objective.
- Optional duplicate-group cap or prompt-family cap must be enforced consistently across every baseline if active; a same-family prompt is NOT automatically an exact duplicate.
- Check k<=eligible n; raise clear error if k=1000 but only 800 eligible.
- Record LP-bound vs rounded vs repaired objectives; never report rounded solution as globally optimal.

## 6. Research-integrity tests

1. No duplicate image SHA or near-copy group crossing frozen real splits; log unresolved unknown identities.
2. No candidate from prompt split val/test, published synthetic held-out test, or generator trained on real V/T.
3. Class mapping same in R, P, logits, utility, training and metrics.
4. No model selection or hyperparameter tuning using historical or future real T.
5. No random training from loaded state that differs between baseline methods without disclosure.
6. Match training step budget, preprocessing, mix ratio and class sampling.
7. Do not equate three validation uses with independent evidence: V_score calculates selector, V_tune chooses it, final locked T confirms.
8. Save per-image predictions/probabilities and group IDs privately for valid paired/grouped uncertainty.
9. Do not claim license consent or clinician ground truth from dataset title alone.
10. Preserve negative results, failed solver statuses and excluded candidate counts.

## 7. Common failure conditions and remedies

| Failure | What to check first |
| --- | --- |
| Candidate n unexpectedly 1050 vs 1500 | prompt split, accepted QA, generated file count, duplicated runs |
| No eligible candidate | invalid image paths, generator provenance, rights/QA flags, held-out prompt partitions |
| Checkpoint cannot load | architecture variant, head shape, checkpoint key prefixes, device/PyTorch versions |
| Attribution all near zero | checkpoint saturation, wrong class order, probability rounding/half precision |
| Orthogonal score near zero | class-mean rank/dependence, Acne residual after non-Acne span |
| LP wrong sign/poor objective | SciPy is minimizer; test negative objective conversion |
| Fractional weights but 298 chosen | ensure deterministic **exact k** rounding not arbitrary threshold |
| Local swaps take too long | cached deltas/shortlists, log time budget and approximation |
| Validation macro-F1 unusually high | original source/class confounds, patient overlap, data leakage, unsupported labels |
| Mixed outcome worse than random | report accurately; inspect utility estimate and class-wise negatives first |

**Gate to begin full training:** all mathematical tests, data lineage checks and selected-manifest assertions pass.
