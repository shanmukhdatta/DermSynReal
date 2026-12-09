# 04 — Synthetic preprocessing: evidence

[Results index](../README.md) · [Implementation](../../notebooks/04_Synthetic_Preprocessing/README.md)

## Available evidence

The original merge and lightweight QC reports are not committed in this folder. Use the [P00 frozen synthetic split counts](../08_Research_Extensions/P00_Preflight/synthetic_split_counts.csv) for the final dataset counts.

| Recorded class label | Train | Validation | Test | Total |
| --- | ---: | ---: | ---: | ---: |
| Acne | 1040 | 225 | 225 | 1490 |
| Fungal_infection | 1049 | 225 | 225 | 1499 |
| Hyper_Pigmentation | 1049 | 224 | 225 | 1498 |
| Normal_Skin | 1050 | 225 | 225 | 1500 |
| Skin_cancer | 1045 | 224 | 225 | 1494 |
| Vitiligo | 1049 | 225 | 225 | 1499 |
| Total | 6282 | 1348 | 1350 | 8980 |

The totals above are sums of the committed P00 count rows. The [P00 page](../08_Research_Extensions/P00_Preflight/README.md) also links group counts and asset checks.

## Original reports not present in the reviewed tree

- Merge: `summary.json`, `class_split_counts.csv`.
- QC: `qc_summary.json`, `final_class_split_counts.csv`.

These names are recorded in the existing stage documentation. They are expected saved-run artifacts, not links to files that exist here. The merger and QC source match the final image-manifest schema, but their exact saved execution versions have not been established. Do not infer reasons for individual removals from the final counts alone. Keep private per-image records outside Git; no rerun is implied.
