# Class-specific LoRA adaptation — procedure, code, and missing evidence

**Purpose:** adapt compatible Stable Diffusion 2.1 weights for each of the six facial skin labels using only the **frozen real TRAIN** images. This implementation is NOT yet evidence that LoRA produces clinically better morphology or better real-test generalization: that requires matched downstream comparisons against base generation.

| Class | Current class LoRA notebook |
|---|---|
| Acne | [04_SD21_Acne_LoRA_FULL_FIXED.ipynb](../notebooks/Generation/Acne/04_SD21_Acne_LoRA_FULL_FIXED.ipynb) |
| Fungal | [04_SD21_Fungal_LoRA_FULL.ipynb](../notebooks/Generation/Fungal_Infection/04_SD21_Fungal_LoRA_FULL.ipynb) |
| Hyperpigmentation | [04_SD21_Hyperpigmentation_LoRA_FULL.ipynb](../notebooks/Generation/Hyperpigmentation/04_SD21_Hyperpigmentation_LoRA_FULL.ipynb) |
| Normal | [04_SD21_Normal_Skin_LoRA_FULL.ipynb](../notebooks/Generation/Normal_Skin/04_SD21_Normal_Skin_LoRA_FULL.ipynb) |
| Skin cancer | [04_SD21_Skin_Cancer_LoRA_FULL.ipynb](../notebooks/Generation/Skin_Cancer/04_SD21_Skin_Cancer_LoRA_FULL.ipynb) |
| Vitiligo | [04_SD21_Vitiligo_LoRA_FULL.ipynb](../notebooks/Generation/Vitiligo/04_SD21_Vitiligo_LoRA_FULL.ipynb) |

## Steps

1. Mount `facial-dermatology-image-dataset/train/<class>`; assert validation/test directories but **never update adapter weights using them**.
2. Verify SD2.1 base revision (`sd2-community/stable-diffusion-2-1-base` in corrected code), tokenizer/triggers, environment, import versions, GPU and class mapping.
3. Configure low-rank target layers, rank/alpha, optimizer, learning-rate schedule, mixed precision, batch/gradient accumulation, seed and train-step budget from the *specific executed run*. Acne/fungal examples expose `SEED=42`; a 10-step smoke test is **not** a full adapter.
4. Fine-tune only permitted parameters; log losses, optimizer state, train-image manifest digest, checkpoint and resume history.
5. Reload trained adapter into the identical base architecture; check state dict/LoRA parameter SHA and test a small, diverse set of prompts, verifying no silent fallback.
6. Export private adapter binary, exact code/config SHA, run logs, trigger mapping and generation QC. Preserve old historical `02_*` notebooks for traceability; corrected SD2.1/earlier Normal SDXL outputs must not be conflated.

**Evidence:** six corrected LoRA notebooks exist; user reported trained adapters and smoke generation. The public GitHub does **not** contain original full adapter weights, all Kaggle run URLs, checkpoint SHA, optimizer configs, final training histories or dermatologist quality assessments.

| Class | Real train count | Adapter rank/alpha | Training steps, LR | Adapter SHA | Kaggle version |
|---|---:|---|---|---|---|
| Acne | TBD | TBD | TBD | TBD | TBD |
| Fungal | TBD | TBD | TBD | TBD | TBD |
| Hyperpigmentation | TBD | TBD | TBD | TBD | TBD |
| Normal | TBD | TBD | TBD | TBD | TBD |
| Skin cancer | TBD | TBD | TBD | TBD | TBD |
| Vitiligo | TBD | TBD | TBD | TBD | TBD |
