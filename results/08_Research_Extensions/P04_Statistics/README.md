# P04 — Statistical analysis

[Extension results index](../README.md) · [Source notebook](../../../notebooks/08_Research_Extensions/04_Statistical_Analysis.ipynb)

## Available files

| File | Contents |
| --- | --- |
| [artifact_hashes.json](artifact_hashes.json) | Checksum manifest for the scope of the committed or original producer files; see provenance note. |
| [bootstrap_contrasts.csv](bootstrap_contrasts.csv) | 30 group-aware macro-F1 contrasts, confidence intervals and exploratory adjusted p-values. |
| [confusion_matrices_long.csv](confusion_matrices_long.csv) | Long-form confusion-matrix counts. |
| [group_bootstrap_CI.csv](group_bootstrap_CI.csv) | 36 grouped macro-F1 confidence-interval rows. |
| [prediction_checks.csv](prediction_checks.csv) | Original export consistency checks by model, regime and domain. |
| [reported_domain_summary.csv](reported_domain_summary.csv) | Descriptive original reported domain summaries. |
| [reported_rank_summary.csv](reported_rank_summary.csv) | Reported architecture/regime rankings. |
| [reported_spearman.csv](reported_spearman.csv) | Reported rank-association summaries. |
| [risk_coverage.csv](risk_coverage.csv) | Risk-versus-coverage values. |
| [status.csv](status.csv) | Recorded experiment-level EXECUTED/BLOCKED/PARTIAL/NOT_RUN statuses. |
| [validation_fitted_temperature_scaling.csv](validation_fitted_temperature_scaling.csv) | Available validation-fitted temperature-scaling results. |
| [verified_calibration.csv](verified_calibration.csv) | Recomputed prediction-based calibration and performance metrics. |
| [verified_per_class.csv](verified_per_class.csv) | Verified class-level metrics. |

## Recorded scope

The source performs original-export identity checks, descriptive ranking, calibration/error/risk analysis and paired group bootstrap. Committed tables contain 36 group-bootstrap rows and 30 contrasts with 5,000 valid resamples in the recorded contrasts; temperature scaling executed only for ConvNeXt V2 and DINOv2 (all regimes, both test domains). Other temperature rows are BLOCKED; ITA is NOT_RUN. Four original PNGs are absent from the reviewed Git tree.

See [status.csv](status.csv) for the exact execution states and [artifact_hashes.json](artifact_hashes.json) for the recorded checksum manifest. Original result files are not changed by this documentation. No private predictions, embeddings, image-level records or weights are published; source presence is not proof of all optional experiments executing.
