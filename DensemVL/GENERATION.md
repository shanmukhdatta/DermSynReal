# Structured synthetic facial image generation

**Goal:** produce controllable six-class facial images and test synthetic-to-real utility, not merely plausible-looking images. The corrected generation notebooks use `sd2-community/stable-diffusion-2-1-base` with class prompts and optional compatible disease adapters, textual inversion / LoRA depending on the specific notebook. **Older Normal-Skin 01/02 notebooks use SDXL; the corrected 03/04 pair uses SD2.1. Do not merge their training histories as one method.**

## Corrected generation code by class

| Disease | Canonical current generation notebook | Earlier alternatives |
|---|---|---|
| Acne | [03_SD21_Acne_Generation_AUDITED.ipynb](../notebooks/Generation/Acne/03_SD21_Acne_Generation_AUDITED.ipynb) | class `01_*`, prompt bank |
| Fungal infection | [03_SD21_Fungal_Generation_FULL.ipynb](../notebooks/Generation/Fungal_Infection/03_SD21_Fungal_Generation_FULL.ipynb) | old cgDDI/TI/Compel pilot |
| Hyperpigmentation | [03_SD21_Hyperpigmentation_Generation_FULL.ipynb](../notebooks/Generation/Hyperpigmentation/03_SD21_Hyperpigmentation_Generation_FULL.ipynb) | class `01_*` pilot |
| Normal skin | [03_SD21_Normal_Skin_Generation_FULL.ipynb](../notebooks/Generation/Normal_Skin/03_SD21_Normal_Skin_Generation_FULL.ipynb) | old SDXL 01/02 route |
| Skin cancer | [03_SD21_Skin_Cancer_Generation_FULL.ipynb](../notebooks/Generation/Skin_Cancer/03_SD21_Skin_Cancer_Generation_FULL.ipynb) | old cgDDI/TI/Compel pilot |
| Vitiligo | [03_SD21_Vitiligo_Generation_FULL.ipynb](../notebooks/Generation/Vitiligo/03_SD21_Vitiligo_Generation_FULL.ipynb) | class `01_*` pilot |

Original notebooks and per-class audit reports remain in [notebooks/Generation](../notebooks/Generation/), plus structured prompt banks under [prompts](../prompts/). The GitHub copies have outputs stripped; **the user reported generation and LoRA execution**, but the actual six per-class full run manifests and generation output images are not publicly attached.

## Methodology to reproduce an actual run

1. Check base checkpoint revision/architecture/compatible token and adapter weights. Reject missing adapters and smoke-only weights when claiming a FULL run.
2. Select a structured `(disease, subtype/morphology, severity, anatomical region, skin tone, pose, light, prompt family)` template. Record positive and negative conditions. Do not assume that a prompt automatically makes clinical appearance correct.
3. Generate with exact run-specific seed, scheduler, number of diffusion steps, CFG guidance, resolution, token embeddings and LoRA scale. The code exposes these parameters, but **run-selected values must come from its saved Kaggle config**, not guessed from a different notebook.
4. Export each image, prompt text/ID/family, generator and adapter SHA, seed, generation run ID, image checksum and any acceptance decision.
5. Review face/anatomical plausibility, disease-location and morphology consistency, artifacts, diversity, repeated subjects and obvious memorization. A qualified clinical reviewer is required for medical correctness.
6. Handoff only appropriately reviewed images to [SYNTHETIC_PREPROCESSING.md](SYNTHETIC_PREPROCESSING.md). Keep original generations private and immutable.

| Disease | Confirmed generator/adapter SHA | Actual generated count | Human accepted | Human rejected | Clinical morphology score |
|---|---|---:|---:|---:|---|
| Acne | TBD | TBD | TBD | TBD | TBD |
| Fungal infection | TBD | TBD | TBD | TBD | TBD |
| Hyperpigmentation | TBD | TBD | TBD | TBD | TBD |
| Normal skin | TBD | TBD | TBD | TBD | TBD |
| Skin cancer | TBD | TBD | TBD | TBD | TBD |
| Vitiligo | TBD | TBD | TBD | TBD | TBD |

**Do not invent FID/CLIP/LPIPS scores or generator comparisons.** The downstream 8,980-file synthetic dataset does not alone prove that every image was generated with the same SD checkpoint, clinically approved, or based on a valid prompt-family split.
