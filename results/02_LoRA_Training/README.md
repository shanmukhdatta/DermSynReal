# 02 — Class-specific LoRA training: evidence

[Results index](../README.md) · [Notebook index for this stage](../../notebooks/02_LoRA_Training/README.md)

**Stage 02: all six original FULL adapter bundles and training run records recovered and verified.**

All six saved adapters have distinct SHA-256 digests matching their producer manifests; all six supplied console logs confirm 500/500 optimizer updates and exit code 0. Their training image counts agree exactly with P00: 6,908 images across the six classes.

| Class | Train images | Optimizer steps | Scheduled epochs | Mean optimizer-group console loss | Wall time (s) |
|---|---:|---:|---:|---:|---:|
| [Acne](Acne/) | 1046 | 500 | 2 | 0.130691 | 1385.7 |
| [Fungal Infection](Fungal_Infection/) | 403 | 500 | 5 | 0.168767 | 971.6 |
| [Hyperpigmentation](Hyperpigmentation/) | 771 | 500 | 3 | 0.147404 | 1064.5 |
| [Normal Skin](Normal_Skin/) | 1940 | 500 | 2 | 0.124391 | 958.4 |
| [Skin Cancer](Skin_Cancer/) | 1140 | 500 | 2 | 0.154343 | 1175.1 |
| [Vitiligo](Vitiligo/) | 1608 | 500 | 2 | 0.137589 | 980.5 |

## Common saved configuration

All six use `sd2-community/stable-diffusion-2-1-base`, revision `4e63672c03103b6c636b8fb4119ba982469b2955`, epsilon prediction, UNet LoRA rank 16, resolution 512, center crop, batch 1, gradient accumulation 4, effective batch 4, fp16, constant learning rate 0.0001, no warmup, gradient checkpointing, seed 42, and checkpoint interval 100 updates. Training script SHA-256: `3dcc88d582bb9f20d4e72278f0a76749a1190ed43a6521b2cdb297efa512136a`. Saved environment versions agree across all six commands, including Diffusers 0.35.1.

## Consolidated results

- [training_summary.csv](training_summary.csv): six class-level records, 3,000 completed optimizer updates, 11,992 rounded console microbatch loss observations.
- [training_loss_50step_blocks.csv](training_loss_50step_blocks.csv): 60 derived block means for figure generation.
- Each class directory preserves its adapter manifest, bundle verification, supplied command and status, supplied log, console loss tables and summary. See [implementation](../../notebooks/02_LoRA_Training/).

## Evidence boundaries

The manifests and supplied log attachments were preserved byte-for-byte when committed. Command and status files were reconstructed from pasted JSON; original file bytes were not independently checked. Console-derived losses are rounded and grouped by optimizer update; they are not TensorBoard train_loss or validation scalars, and do not establish convergence, clinical quality or comparative adapter quality. Weight files remain private. No independent training replay was performed. Production generation linkage and external textual inversion revisions must be verified in Stage 03. No LoRA retraining requested.
