# Real-image preprocessing — canonical frozen Kaggle 069 pipeline

**Executed-route code:** [DermaLens_Real_Dedup_GroupSplit_Kaggle.ipynb](../notebooks/Preprocessing/Real_Data/DermaLens_Real_Dedup_GroupSplit_Kaggle.ipynb). **Historical alternate code (NOT this run):** `notebooks/Preprocessing/Real_Data/00_Facial_Real_V2_Kaggle_Start_Here.ipynb`, `pipeline.py`. Do not swap these split manifests.

| Step | Operation | Scientific purpose | Evidence/output |
|---|---|---|---|
| 1 | Scan six raw class directories | Fix taxonomy and count readable source files | 9,791 images |
| 2 | Decode, validate dimensions/quality, compute file SHA-256 and decoded-pixel SHA | Identify corrupt files, exact duplicates and recompressed identical pixels | 0 automatic quality exclusions in run |
| 3 | Compute 64-bit pHash in **original, horizontal mirror, vertical flip, 180°** orientations; compare Hamming distance ≤5 | Identify visually similar transformed images beyond exact hashes | `03_perceptual_hashes.csv`; `04_phash_candidate_edges.csv` |
| 4 | ImageNet pretrained ResNet-50 embeddings on original/mirrored images and candidate similarity checks | Link near duplicates that pHash may miss | candidate-pair and threshold reports |
| 5 | Union–Find over similarity links, inspect unusually large components | Make indivisible visual-similarity families before splitting | originally 7,430 groups |
| 6 | Quarantine groups with contradictory class labels | Avoid ambiguous duplicate labels across classes | 6 images excluded, final 7,428 groups |
| 7 | Search seed-42 group allocations near a 70/15/15 target | Keep identified similarity groups in one partition | 6,908 train; 1,420 validation; 1,457 test |
| 8 | Assert no cross-split path, exact hash, pixel hash, or identified group reuse | Verify isolation actually enforced | `10_frozen_real_split_manifest.csv`, per-class reports |
| 9 | ZIP original bytes under split/class directories and include reports | Preserve raw dimensions; train-specific resizing later | `dermalens_real_70_15_15.zip` |

**Adaptive embedding cosine threshold selected:** 0.90. **Random seed:** 42. **Large Acne connected group:** 161 images was flagged for manual review. Frozen real-test class supports: **216 / 87 / 148 / 429 / 232 / 345** in the fixed six-class order.

**Independent executed overnight audit:** original historical per-image SHA-256 matches on **9,785/9,785** processed real images; **zero exact-file/pixel cross-split overlaps**, **zero original image groups crossing splits**, all readable. An additional *different* pHash implementation flagged 2,192 cross-split candidate pairs at Hamming ≤8, of which 77 were reported at ≤5. Those candidates are **not proven leakage**: reconcile with original `imagehash.phash` first, then visually review. There is no reason to redo the entire frozen split from this diagnostic alone.

**Limits:** visual component ≠ verified patient identity; source confounding can persist despite non-overlapping image groups; neither file hashes nor test macro-F1 verify clinical diagnosis, consent or cross-source transfer. Keep original image paths and manifests private.

| Open confirmation | Value / proof |
|---|---|
| Recalculation of 77 candidates with *original* pHash | TBD |
| Verified patient/source group metadata | TBD |
| Clinically approved labels | TBD |
