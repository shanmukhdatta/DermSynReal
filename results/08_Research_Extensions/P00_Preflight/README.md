# P00 — Assets and preflight

[Extension results index](../README.md) · [Source notebook](../../../notebooks/08_Research_Extensions/00_Assets_Preflight.ipynb)

## Available files

| File | Contents |
| --- | --- |
| [artifact_hashes.json](artifact_hashes.json) | Checksum manifest for the scope of the committed or original producer files; see provenance note. |
| [checkpoint_availability.csv](checkpoint_availability.csv) | Checkpoint availability by model and regime (18 rows). |
| [prediction_checks.csv](prediction_checks.csv) | Original export consistency checks by model, regime and domain. |
| [real_group_counts.csv](real_group_counts.csv) | Frozen real visual group counts. |
| [real_split_counts.csv](real_split_counts.csv) | Frozen real class/split counts. |
| [status.csv](status.csv) | Recorded experiment-level EXECUTED/BLOCKED/PARTIAL/NOT_RUN statuses. |
| [synthetic_group_counts.csv](synthetic_group_counts.csv) | Recorded synthetic prompt-group counts. |
| [synthetic_split_counts.csv](synthetic_split_counts.csv) | Frozen synthetic class/split counts. |

## Recorded scope

The source verifies frozen data, manifests, original prediction exports and checkpoint identities; CPU, no training. The status file records six EXECUTED checks; checkpoint availability has 18 PASS records and prediction checks has 36 rows.

See [status.csv](status.csv) for the exact execution states and [artifact_hashes.json](artifact_hashes.json) for the recorded checksum manifest. Original result files are not changed by this documentation. No private predictions, embeddings, image-level records or weights are published; source presence is not proof of all optional experiments executing.
