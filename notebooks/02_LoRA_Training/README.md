# 02 — Class-specific LoRA training

[Notebook index](../README.md) · [Stage results](../../results/02_LoRA_Training/README.md) · [Frozen real data](../../data/README.md)

Six corrected SD2.1 training notebooks use class-specific real training images and the official Diffusers UNet-LoRA script. Saved FULL run records are separate from notebook defaults.

| Class | Source notebook | Recovered reports |
| --- | --- | --- |
| [Acne](Acne/README.md) | [04_SD21_Acne_LoRA_FULL_FIXED.ipynb](Acne/04_SD21_Acne_LoRA_FULL_FIXED.ipynb) | [Evidence](../../results/02_LoRA_Training/Acne/README.md) |
| [Fungal Infection](Fungal_Infection/README.md) | [04_SD21_Fungal_LoRA_FULL.ipynb](Fungal_Infection/04_SD21_Fungal_LoRA_FULL.ipynb) | [Evidence](../../results/02_LoRA_Training/Fungal_Infection/README.md) |
| [Hyperpigmentation](Hyperpigmentation/README.md) | [04_SD21_Hyperpigmentation_LoRA_FULL.ipynb](Hyperpigmentation/04_SD21_Hyperpigmentation_LoRA_FULL.ipynb) | [Evidence](../../results/02_LoRA_Training/Hyperpigmentation/README.md) |
| [Normal Skin](Normal_Skin/README.md) | [04_SD21_Normal_Skin_LoRA_FULL.ipynb](Normal_Skin/04_SD21_Normal_Skin_LoRA_FULL.ipynb) | [Evidence](../../results/02_LoRA_Training/Normal_Skin/README.md) |
| [Skin Cancer](Skin_Cancer/README.md) | [04_SD21_Skin_Cancer_LoRA_FULL.ipynb](Skin_Cancer/04_SD21_Skin_Cancer_LoRA_FULL.ipynb) | [Evidence](../../results/02_LoRA_Training/Skin_Cancer/README.md) |
| [Vitiligo](Vitiligo/README.md) | [04_SD21_Vitiligo_LoRA_FULL.ipynb](Vitiligo/04_SD21_Vitiligo_LoRA_FULL.ipynb) | [Evidence](../../results/02_LoRA_Training/Vitiligo/README.md) |

The source pages document the runtime, input audit, captioned staging, training command, logging and adapter export. The [consolidated training summary](../../results/02_LoRA_Training/training_summary.csv) is the evidence source for the six saved runs. See [Stage 03](../03_Synthetic_Generation/README.md) for generation implementations and [reproducibility](../../REPRODUCIBILITY.md) for evidence boundaries. Reuse verified private adapters instead of retraining for documentation.
