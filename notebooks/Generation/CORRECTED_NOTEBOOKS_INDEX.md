# Corrected six-class SD2.1 / LoRA generation notebook index

The earlier generation notebooks remain for provenance. These newly added files preserve **later corrected** Kaggle generation and per-class LoRA variants. "Corrected" refers to known import, prompt, discovery or export fixes; it does not establish clinical realism or a verified, uniformly generated pool.

| Class | Generation | LoRA adaptation |
|---|---|---|
| Acne | [generation](Acne/03_SD21_Acne_Generation_AUDITED.ipynb) | [LoRA](Acne/04_SD21_Acne_LoRA_FULL_FIXED.ipynb) |
| Fungal infection | [generation](Fungal_Infection/03_SD21_Fungal_Generation_FULL.ipynb) | [LoRA](Fungal_Infection/04_SD21_Fungal_LoRA_FULL.ipynb) |
| Hyperpigmentation | [generation](Hyperpigmentation/03_SD21_Hyperpigmentation_Generation_FULL.ipynb) | [LoRA](Hyperpigmentation/04_SD21_Hyperpigmentation_LoRA_FULL.ipynb) |
| Normal skin | [generation](Normal_Skin/03_SD21_Normal_Skin_Generation_FULL.ipynb) | [LoRA](Normal_Skin/04_SD21_Normal_Skin_LoRA_FULL.ipynb) |
| Skin cancer | [generation](Skin_Cancer/03_SD21_Skin_Cancer_Generation_FULL.ipynb) | [LoRA](Skin_Cancer/04_SD21_Skin_Cancer_LoRA_FULL.ipynb) |
| Vitiligo | [generation](Vitiligo/03_SD21_Vitiligo_Generation_FULL.ipynb) | [LoRA](Vitiligo/04_SD21_Vitiligo_LoRA_FULL.ipynb) |

Also see [synthetic output merge](../Preprocessing/Synthetic_Data/01_Merge_Six_Generation_Outputs_FIXED.ipynb), [lightweight generated-image QC](../Preprocessing/Synthetic_Data/02_Synthetic_Lightweight_QC.ipynb), [existing synthetic split preparation](../Preprocessing/Synthetic_Data/DermaLens_Synthetic_Prompt_Split_Kaggle.ipynb), and the [prompt library](../../prompts/).

**Boundaries:** use only frozen real-training images for LoRA updates; review real clinical labels before interpreting generated outputs; keep test images out of generator adaptation, tuning and screening; preserve prompt lineage, seeds and source metadata. Generated labels are not clinician-verified diagnoses.
