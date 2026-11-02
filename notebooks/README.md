# Notebook index — DermSynReal

| Stage | Canonical or current handoff | Notes |
|---|---|---|
| Real preprocessing | [Real_Data](Preprocessing/Real_Data/) | Group-aware split, hash/embedding analysis; clinical/provenance audit outstanding |
| Synthetic preparation | [Synthetic_Data](Preprocessing/Synthetic_Data/) | Merged generation outputs and split/QC |
| Image generation and LoRA | [Corrected generation index](Generation/CORRECTED_NOTEBOOKS_INDEX.md) | Six classes, earlier versions retained |
| Classifier training | [Full-run handoff](Training/FinalRuns/README.md) | Six architectures × real/synthetic/mixed; model weights remain on Kaggle |
| Cross-domain inference | [Six canonical inference notebooks](Inference/README.md) | Three saved checkpoints × both test domains per architecture |
| Other analysis/prototypes | [Evaluation](Evaluation/README.md) | Historical research, statistical/calibration templates |

See [top-level README](../README.md) for the **actual measured 36-record matrix**, validation limitations and next audits. Notebook "FULL" labels are experiment modes, not claims of clinical validation or guaranteed runtime portability.
