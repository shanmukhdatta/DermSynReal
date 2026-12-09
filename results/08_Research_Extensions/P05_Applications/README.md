# P05 — Applications and validation

[Extension results index](../README.md) · [Source notebook](../../../notebooks/08_Research_Extensions/05_Applications_Validation.ipynb)

## Available files

| File | Contents |
| --- | --- |
| [artifact_hashes.json](artifact_hashes.json) | Checksum manifest for the scope of the committed or original producer files; see provenance note. |
| [curation_diagnostic_summary.csv](curation_diagnostic_summary.csv) | Recognizability/curation diagnostic aggregate, not downstream retraining evidence. |
| [fixed_ensemble_results.csv](fixed_ensemble_results.csv) | 20 fixed-ensemble/domain result rows. |
| [prediction_checks.csv](prediction_checks.csv) | Original export consistency checks by model, regime and domain. |
| [status.csv](status.csv) | Recorded experiment-level EXECUTED/BLOCKED/PARTIAL/NOT_RUN statuses. |
| [validation_ensemble_weights.csv](validation_ensemble_weights.csv) | Available validation-fitted ensemble weights. |
| [validation_weighted_ensemble_results.csv](validation_weighted_ensemble_results.csv) | Available validation-weighted ensemble metrics. |

## Recorded scope

The source evaluates fixed and validation-weighted ensembles, recognizability and curation diagnostics. The committed fixed-ensemble table contains 20 model/domain result rows; validation weighting and curation are PARTIAL. The status records four executed validation-weighted ConvNeXt V2/DINOv2 real/synthetic average rows, other requested weight fits BLOCKED, clinician panel BLOCKED and external cohort NOT_RUN. No clinical or external validation claim.

See [status.csv](status.csv) for the exact execution states and [artifact_hashes.json](artifact_hashes.json) for the recorded checksum manifest. Original result files are not changed by this documentation. No private predictions, embeddings, image-level records or weights are published; source presence is not proof of all optional experiments executing.
