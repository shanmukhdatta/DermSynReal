# Missing evidence ledger — fill from actual Kaggle artifacts, never guess

These cells are intentionally **TBD** until an owner-supplied run report, manifest or approved clinical annotation exists. Keep the private artifacts private.

| Area | Required source evidence | Verified result / URL or SHA | State |
|---|---|---|---|
| Raw acquisition | Dataset version, source-level licenses, source URLs, image-level provenance | TBD | PENDING |
| Real preprocessing | Full Kaggle 069 version URL, frozen raw-to-group manifest archive SHA | TBD | Counts/hashes corroborated, link missing |
| Real 77 pHash candidates | Recompute exact original hash and visual review disposition | TBD | PENDING |
| Clinical labels | Reviewer credentials, sampling rubric, decision audit for all six broad labels | TBD | PENDING |
| Synthetic families | Full prompt_id/family/seed/adapter review manifest from final 8,980 images | TBD | PENDING |
| Six generation runs | Class, base/LoRA mode, prompts, steps/CFG, seed and actual generation ZIP SHA | TBD | PENDING |
| Six LoRA runs | Base revision, rank/alpha/steps, optimizer, real-train IDs digest and adapter SHA | TBD | PENDING |
| 18 classifier checkpoints | Model version, train config, best validation, Kaggle run URL, weights SHA | TBD | REPORTED RESULTS; raw files missing |
| 36 inference artifacts | Original image-level CSV/probabilities/logits, eval transforms and pipeline hash | TBD | Aggregate metrics present; private arrays missing |
| Overnight four-audit suite | User-supplied executed notebook and private 37-entry results ZIP | Completed (held outside GitHub) | EXECUTED AUDIT |
| Binary controlled CNN source training | `DermSynReal_Controlled_Source_Training_RESULTS.zip` | TBD | Code supplied, no actual result |
| Source-of-origin within real | Per-image original source identities and executed multi-source classifier notebook result | TBD | Registry declared, experiment not verified |
| Synthetic morphology | Disease-specific qualified reviewer acceptance/label checks and inter-rater reliability | TBD | PENDING |
| Paired uncertainty | Group-bootstrap real/mixed/synthetic contrast intervals with original per-image arrays | TBD | PENDING |
| External source-held-out | Independent acquisition source with all clinically comparable target classes | TBD | PENDING |
| New proposed method | Frozen corrected arm and ablations, matched budgets and seeds | TBD | NOT RUN |
| References / bibliography | Verified peer-reviewed source list, BibTeX and license citations | TBD | NEED LITERATURE VERIFICATION |

### Evidence submission procedure

1. Upload actual private Kaggle output ZIPs (or safe aggregate reports) to the research conversation; do not publish private face image paths/hashes or patients in public GitHub.
2. Check exact dataset versions, class mapping, split hash and checkpoint identities before merging results.
3. Update only fields with verified run evidence, date and URL/SHA; leave others explicitly TBD.
4. Update [RESULTS.md](RESULTS.md), [KAGGLE_EXECUTION.md](KAGGLE_EXECUTION.md) and [paper.md](paper.md) from same accepted values. Record reproduction disagreements rather than silently replacing older evidence.
