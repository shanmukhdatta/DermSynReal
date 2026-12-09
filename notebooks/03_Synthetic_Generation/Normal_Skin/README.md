# Normal Skin — synthetic generation source

[Stage index](../README.md) · [LoRA training](../../02_LoRA_Training/Normal_Skin/README.md) · [Prompt collection](../../../prompts/Normal_Skin/) · [Production evidence](../../../results/03_Synthetic_Generation/Normal_Skin/README.md)

## Implementation

[03_SD21_Normal_Skin_Generation_FULL.ipynb](03_SD21_Normal_Skin_Generation_FULL.ipynb) loads the SD2.1 Base checkpoint, the saved class-specific LoRA and the existing authored prompts. Disease-specific LoRA only; source defaults to FULL train-split generation.

The notebook covers runtime setup, adapter discovery, prompt loading and token checks, pipeline loading, generation/resume and report export. The source specifies LoRA scale 0.9 and 30 inference steps. These are source settings; the actual execution configuration must be established from saved reports. Training, validation and test prompt partitions must not be interchanged.

## Reports

The source writes `summary.json`, `prompt_source.json` and `token_audit_summary.json`. The corresponding production-evidence folder currently contains a README only; no run-level configuration or success count is asserted here.

## Previous source note

Corrected source and [original prompts](../../../prompts/Normal_Skin/). Actual settings and aggregate production report await recovery from original outputs.

Review the [prompt collection notes](../../../prompts/README.md) for label and morphology limitations. Do not interpret generated appearance as a clinical diagnosis.
