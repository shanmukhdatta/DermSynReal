# P02 — Domain discrimination

[Extension results index](../README.md) · [Source notebook](../../../notebooks/08_Research_Extensions/02_Domain_Discrimination.ipynb)

## Available files

| File | Contents |
| --- | --- |
| [artifact_hashes.json](artifact_hashes.json) | Checksum manifest for the scope of the committed or original producer files; see provenance note. |
| [c2st_class_transfer_correlations.csv](c2st_class_transfer_correlations.csv) | Descriptive six-class Spearman correlations with transfer contrasts. |
| [c2st_matched_counts.csv](c2st_matched_counts.csv) | Matched source-probe cohort counts. |
| [pixels_border_c2st_metrics.csv](pixels_border_c2st_metrics.csv) | Overall and classwise binary source-classification results for the named pixel view. |
| [pixels_center_c2st_metrics.csv](pixels_center_c2st_metrics.csv) | Overall and classwise binary source-classification results for the named pixel view. |
| [pixels_full_c2st_metrics.csv](pixels_full_c2st_metrics.csv) | Overall and classwise binary source-classification results for the named pixel view. |
| [prediction_checks.csv](prediction_checks.csv) | Original export consistency checks by model, regime and domain. |
| [status.csv](status.csv) | Recorded experiment-level EXECUTED/BLOCKED/PARTIAL/NOT_RUN statuses. |

## Recorded scope

The source runs class/group-matched real-versus-synthetic pixel C2ST probes. Full, center and border views and classwise correlations executed. The P02 status marks independent DINO and PanDerm feature probes BLOCKED; the later P03-B DINO source probe is a distinct executed analysis. Correlations across six disease labels are descriptive, not causal or significance claims.

See [status.csv](status.csv) for the exact execution states and [artifact_hashes.json](artifact_hashes.json) for the recorded checksum manifest. Original result files are not changed by this documentation. No private predictions, embeddings, image-level records or weights are published; source presence is not proof of all optional experiments executing.
