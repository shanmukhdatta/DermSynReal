# Synthetic preprocessing — evidence

Merger and lightweight QC match the final image_manifest.csv schema; exact saved execution versions need confirmation. Final dataset: 8,980 images.

[Implementation](../../notebooks/04_Synthetic_Preprocessing/). Retain actual aggregate reports and original checksums; do not invent placeholder measurements. Keep image-level records and weights private.

Verified counts: [P00](../08_Research_Extensions/P00_Preflight/). Recover original merge `summary.json`, `class_split_counts.csv`, QC `qc_summary.json`, `final_class_split_counts.csv`. Keep private per-image records outside Git.
