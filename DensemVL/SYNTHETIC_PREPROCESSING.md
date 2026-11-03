# Synthetic pool, QC, deduplication and held-out prompt splits

This stage is separate from image synthesis and separate from real-data preprocessing.

## Canonical repository code

- [00_Combine_Reviewed_Base_And_LoRA_Generations.ipynb](../notebooks/Preprocessing/Synthetic_Data/00_Combine_Reviewed_Base_And_LoRA_Generations.ipynb) or [scripts/combine_reviewed_synthetic_manifests.py](../scripts/combine_reviewed_synthetic_manifests.py): join class-specific generation manifests, resolve moved Kaggle output paths, check original SHA and reviewer acceptance; preserve generator/base/adapter identity separately.
- [01_Merge_Six_Generation_Outputs_FIXED.ipynb](../notebooks/Preprocessing/Synthetic_Data/01_Merge_Six_Generation_Outputs_FIXED.ipynb): merge six generated class outputs, validate output images/metadata and export.
- [02_Synthetic_Lightweight_QC.ipynb](../notebooks/Preprocessing/Synthetic_Data/02_Synthetic_Lightweight_QC.ipynb): inspect file-level and lightweight quality measures; **not** proof of correct clinical morphology.
- [DermaLens_Synthetic_Prompt_Split_Kaggle.ipynb](../notebooks/Preprocessing/Synthetic_Data/DermaLens_Synthetic_Prompt_Split_Kaggle.ipynb): split by authored prompt families; exact file SHA and canonical RGB/pixel hashes, quarantine conflicts, export split manifests/ZIP. Read [its README](../notebooks/Preprocessing/Synthetic_Data/DermaLens_Synthetic_Split_README.md).

## Processing contract

1. Record each image's intended six-class label, generator revision, base/LoRA mode, adapter ID, seed, structured `prompt_id`, **`prompt_family_id`**, authored partition and original image SHA.
2. Do not silently turn unreviewed images into accepted examples. Preserve human-acceptance flags where the approved workflow uses them.
3. Merge six source pools without losing which generator or adapter produced each image.
4. Remove exact duplicates/pixel duplicates and cross-class conflicts; do not assume pHash/embedding dedup was performed on the final synthetic pool.
5. Keep all descendant generations and paraphrase variants of the **same prompt family** in one split. The prompt-ID string is insufficient unless family metadata is complete.
6. Preserve fixed `train/val/test` exports and avoid any synthetic validation/test image in downstream classifier training. Train-only accepted generations may be used for mixed augmentation.
7. Export manifests, per-class counts, original SHA, and split ZIP; keep image-level records in private Kaggle outputs.

**Observed processed synthetic counts in executed overnight audit:** train **6,282**, val **1,348**, test **1,350**, total **8,980**. Six synthetic test supports: 225 each. Cross-split identical SHA/pixel overlap: zero. **Synthetic pHash cross-split was NOT RUN in the overnight audit**, and the full original prompt-family independence **was UNVERIFIED**, because its manifest was unavailable.

The old 210/45/45 **prompt targets** or 1,500 accepted images per class were planning targets, *not demonstrated final output counts*. Synthetic labels are prompt-intended, not clinically confirmed.

| Missing item | Value |
|---|---|
| Exact final prompt-family ledger and family-disjoint split confirmation | TBD |
| Per-generator/base-vs-LoRA accepted counts | TBD |
| Per-class quality review/clinical agreement | TBD |
| Per-class exact generation run parameters | TBD |
