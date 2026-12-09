# P01 — Integrity and shortcuts

[Extension results index](../README.md) · [Source notebook](../../../notebooks/08_Research_Extensions/01_Integrity_Shortcuts.ipynb)

## Available files

| File | Contents |
| --- | --- |
| [artifact_hashes.json](artifact_hashes.json) | Checksum manifest for the scope of the committed or original producer files; see provenance note. |
| [convnextv2_tiny__mixed_shortcut_results.csv](convnextv2_tiny__mixed_shortcut_results.csv) | Frozen-checkpoint full/center/border/standardized view results and deltas where recorded. |
| [convnextv2_tiny__real_only_shortcut_results.csv](convnextv2_tiny__real_only_shortcut_results.csv) | Frozen-checkpoint full/center/border/standardized view results and deltas where recorded. |
| [dinov2_vitb14__mixed_shortcut_results.csv](dinov2_vitb14__mixed_shortcut_results.csv) | Frozen-checkpoint full/center/border/standardized view results and deltas where recorded. |
| [dinov2_vitb14__real_only_shortcut_results.csv](dinov2_vitb14__real_only_shortcut_results.csv) | Frozen-checkpoint full/center/border/standardized view results and deltas where recorded. |
| [duplicate_screen_summary.csv](duplicate_screen_summary.csv) | Aggregate exact-hash and pHash candidate screen. |
| [historical_metadata_audit.csv](historical_metadata_audit.csv) | Historical reported metadata-only score; not a newly trained probe. |
| [status.csv](status.csv) | Recorded experiment-level EXECUTED/BLOCKED/PARTIAL/NOT_RUN statuses. |

## Recorded scope

The source audits provenance, duplicate candidates and frozen-model perturbations. The committed run is scoped to DINOv2 and ConvNeXt V2. Source-class association is BLOCKED. Real-only/mixed shortcut views are available; other checkpoint/feature exports are recorded in status but private feature banks are not published. The candidate screen reports zero cross-split exact-hash groups, 518 pHash candidates at distance ≤8 and zero at ≤5. Candidates are not confirmed patient matches.

See [status.csv](status.csv) for the exact execution states and [artifact_hashes.json](artifact_hashes.json) for the recorded checksum manifest. Original result files are not changed by this documentation. No private predictions, embeddings, image-level records or weights are published; source presence is not proof of all optional experiments executing.
