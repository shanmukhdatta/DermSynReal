# 03 — Six-class synthetic generation

[Notebook index](../README.md) · [Production results](../../results/03_Synthetic_Generation/README.md) · [Prompt index](../../prompts/README.md)

The six corrected source notebooks use SD2.1 Base and class-specific LoRA adapters, with class-specific textual-inversion behavior documented in the subpages.

| Class | Source notebook | Production evidence |
| --- | --- | --- |
| [Acne](Acne/README.md) | [03_SD21_Acne_Generation_AUDITED.ipynb](Acne/03_SD21_Acne_Generation_AUDITED.ipynb) | [Reports](../../results/03_Synthetic_Generation/Acne/README.md) |
| [Fungal Infection](Fungal_Infection/README.md) | [03_SD21_Fungal_Generation_FULL.ipynb](Fungal_Infection/03_SD21_Fungal_Generation_FULL.ipynb) | [Reports](../../results/03_Synthetic_Generation/Fungal_Infection/README.md) |
| [Hyperpigmentation](Hyperpigmentation/README.md) | [03_SD21_Hyperpigmentation_Generation_FULL.ipynb](Hyperpigmentation/03_SD21_Hyperpigmentation_Generation_FULL.ipynb) | [Reports](../../results/03_Synthetic_Generation/Hyperpigmentation/README.md) |
| [Normal Skin](Normal_Skin/README.md) | [03_SD21_Normal_Skin_Generation_FULL.ipynb](Normal_Skin/03_SD21_Normal_Skin_Generation_FULL.ipynb) | [Reports](../../results/03_Synthetic_Generation/Normal_Skin/README.md) |
| [Skin Cancer](Skin_Cancer/README.md) | [03_SD21_Skin_Cancer_Generation_FULL.ipynb](Skin_Cancer/03_SD21_Skin_Cancer_Generation_FULL.ipynb) | [Reports](../../results/03_Synthetic_Generation/Skin_Cancer/README.md) |
| [Vitiligo](Vitiligo/README.md) | [03_SD21_Vitiligo_Generation_FULL.ipynb](Vitiligo/03_SD21_Vitiligo_Generation_FULL.ipynb) | [Reports](../../results/03_Synthetic_Generation/Vitiligo/README.md) |

See [Stage 02](../02_LoRA_Training/README.md) for adapter sources and [Stage 04](../04_Synthetic_Preprocessing/README.md) for the downstream merge/QC implementation. Source defaults are not run records; only Fungal Infection and Vitiligo production report sets are present in the reviewed snapshot. Prompt text and split assignments must be preserved.
