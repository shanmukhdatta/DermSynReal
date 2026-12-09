# Hyperpigmentation — LoRA training source

[Stage index](../README.md) · [Recovered run reports](../../../results/02_LoRA_Training/Hyperpigmentation/README.md) · [Generation source](../../03_Synthetic_Generation/Hyperpigmentation/README.md)

## Implementation

[04_SD21_Hyperpigmentation_LoRA_FULL.ipynb](04_SD21_Hyperpigmentation_LoRA_FULL.ipynb) is the class-specific SD2.1 UNet-LoRA notebook. Its training input is only `train/Hyper_Pigmentation` from the frozen real dataset; validation and test images are excluded from fitting. The source defaults to FULL mode; use saved records for the actual run configuration.

The notebook sections cover runtime/dependency checks, configuration, image audit, captioned imagefolder staging, official Diffusers v0.35.1 training-script retrieval, base-model preflight, run logging, adapter reload/export and archive. Source settings include rank 16, resolution 512, batch size 1, learning rate 0.0001, seed 42 and 500 FULL optimizer steps. For the measured run, refer to the saved command and status rather than assuming source defaults were used.

## Run records

- [Command](../../../results/02_LoRA_Training/Hyperpigmentation/command.json), [status](../../../results/02_LoRA_Training/Hyperpigmentation/run_status.json) and [adapter manifest](../../../results/02_LoRA_Training/Hyperpigmentation/adapter_manifest.json).
- [Bundle verification](../../../results/02_LoRA_Training/Hyperpigmentation/bundle_verification.json) and [training summary](../../../results/02_LoRA_Training/training_summary.csv).
- [Class results page](../../../results/02_LoRA_Training/Hyperpigmentation/README.md) includes the loss and log file navigation.

## Previous source note

Corrected source retained. Actual training report, adapter manifest and configuration await recovery. Earlier notebook/test pairs: [backup branch](https://github.com/shanmukhdatta/DermSynReal/tree/archive/pre-cleanup/notebooks/Generation/Hyperpigmentation).

Weights and image-level inputs remain private. Generic captions are not clinical annotations; do not retrain merely to recover reports.
