# 01 — Real-image preprocessing: evidence

[Results index](../README.md) · [Notebook source](../../notebooks/01_Real_Preprocessing/README.md) · [Workflow overview](../../notebooks/01_Real_Preprocessing/WORKFLOW_OVERVIEW.md)

Four aggregate reports from the original Kaggle 069 workflow were supplied as complete pasted CSV/JSON text on 9 December 2026. Their reported values have been preserved without alteration (line-ending/byte-level identity with the original downloaded files is not established).

| Report | Evidence |
|---|---|
| [07_adaptive_threshold_audit.csv](07_adaptive_threshold_audit.csv) | Cosine threshold 0.90, 7,430 components, largest component 161 images (reported share 0.01644). |
| [11_per_class_split_counts.csv](11_per_class_split_counts.csv) | All six classes and three partitions; all 18 counts agree with P00. |
| [12_pipeline_stage_counts.csv](12_pipeline_stage_counts.csv) | 9,791 images passed integrity; 874 exact, 1,610 pHash, 2,988 ResNet candidate edges; two conflicting-label components containing six images quarantined. |
| [12_final_summary.json](12_final_summary.json) | 9,785 eligible images, 7,428 final visual groups, seed 42, frozen split 6,908/1,420/1,457. |

Candidate edge counts are not counts of unique duplicate images. The final group count agrees with [P00 group counts](../08_Research_Extensions/P00_Preflight/real_group_counts.csv), and all class/split counts agree with [P00 split counts](../08_Research_Extensions/P00_Preflight/real_split_counts.csv). Reported percentages are retained as supplied; they are not used as the count source. These aggregate checks do not establish patient independence, clinical label validity, source licenses, or independent replay of the original preprocessing.

[Implementation](../../notebooks/01_Real_Preprocessing/). The original run's exact version and original file SHA-256 digests remain to be recorded if available. Keep image-level records private. No new preprocessing run required.
