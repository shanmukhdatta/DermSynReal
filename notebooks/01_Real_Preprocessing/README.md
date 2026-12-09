# 01 — Real-image preprocessing

[Notebook index](../README.md) · [Results](../../results/01_Real_Preprocessing/README.md) · [Dataset access](../../data/README.md)

## Files

| File | Purpose |
| --- | --- |
| [DermaLens_Real_Dedup_GroupSplit_Kaggle.ipynb](DermaLens_Real_Dedup_GroupSplit_Kaggle.ipynb) | Standalone Kaggle 069 preprocessing implementation. |
| [WORKFLOW_OVERVIEW.md](WORKFLOW_OVERVIEW.md) | Detailed procedure, input/output paths and observed historical run. |

## Code navigation

The notebook inventory and integrity cells calculate file/pixel SHA-256; the next cells link exact and four-orientation pHash matches (Hamming threshold 5). ResNet-50 ImageNet embeddings and cosine similarity provide additional candidate edges. Union-Find joins the edges, conflicting-label groups are quarantined, and the class-aware group split targets 70/15/15 with seed 42. The final cells export audit reports and the frozen ZIP. See the workflow overview for settings and report definitions.

The input is the raw collection linked in [data](../../data/README.md). The notebook writes `dermalens_real_split/` and `dermalens_real_70_15_15.zip` under Kaggle working storage. The frozen dataset and private per-image manifest are reused downstream; neither is duplicated here.

## Available evidence

See the [four recovered reports](../../results/01_Real_Preprocessing/README.md), especially [final summary](../../results/01_Real_Preprocessing/12_final_summary.json), [per-class split counts](../../results/01_Real_Preprocessing/11_per_class_split_counts.csv) and [P00 split checks](../../results/08_Research_Extensions/P00_Preflight/real_split_counts.csv). The observed run records 9,785 eligible images in 7,428 visual groups. Do not confuse similarity grouping with verified patient independence; no new run is implied by this README.
