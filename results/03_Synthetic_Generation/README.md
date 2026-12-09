# 03 — Synthetic generation: production evidence

[Results index](../README.md) · [Notebook index for this stage](../../notebooks/03_Synthetic_Generation/README.md)

| Class | Evidence page | Committed run reports |
| --- | --- | --- |
| Acne | [Evidence](Acne/README.md) | README only |
| Fungal Infection | [Evidence](Fungal_Infection/README.md) | Three original reports and derived verification |
| Hyperpigmentation | [Evidence](Hyperpigmentation/README.md) | README only |
| Normal Skin | [Evidence](Normal_Skin/README.md) | README only |
| Skin Cancer | [Evidence](Skin_Cancer/README.md) | README only |
| Vitiligo | [Evidence](Vitiligo/README.md) | Three original reports and derived verification |

## Evidence scope

[Fungal Infection](Fungal_Infection/) and [Vitiligo](Vitiligo/): three production reports each recovered. Each reports 1,500 images across all splits; prompt-bank and trained adapter linkage verified. Supplied manifests are truncated: 466 and 325 complete train rows checked, respectively. Full manifests remain pending. Four remaining classes' reports and configurations await recovery.

[Implementation](../../notebooks/03_Synthetic_Generation/). Retain original reports, checksums and derived aggregate checks. Keep image-level records and weights private. Distinguish generation success from clinical correctness and final post-QC dataset membership.

The downstream [frozen synthetic counts](../08_Research_Extensions/P00_Preflight/synthetic_split_counts.csv) are not production-generation counts. See [Stage 04](../04_Synthetic_Preprocessing/README.md).
