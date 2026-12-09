# Fungal Infection — synthetic generation evidence

[Stage index](../README.md) · [Source notebook](../../../notebooks/03_Synthetic_Generation/Fungal_Infection/03_SD21_Fungal_Generation_FULL.ipynb) · [LoRA evidence](../../02_LoRA_Training/Fungal_Infection/README.md)

## Files in this folder

| File | Contents |
| --- | --- |
| [summary.json](summary.json) | Supplied run summary and split-level generation checks. |
| [prompt_source.json](prompt_source.json) | Prompt source and recorded provenance. |
| [token_audit_summary.json](token_audit_summary.json) | Supplied prompt token audit summary. |
| [generation_evidence_verification.json](generation_evidence_verification.json) | Derived checks on supplied aggregate and partial manifest evidence. |

## Recorded evidence and limitations

Run `fungal_20261101T083337Z_full_all_splits` (1 November 2026). Three producer reports recovered as pasted JSON: [summary](summary.json), [prompt source](prompt_source.json), [token audit](token_audit_summary.json). Original file bytes are not independently verified.

Reported full all-splits generation: 300 prompts, five images each, 1,050 train / 225 validation / 225 test images, 1,500 verified PNG/metadata pairs, no failures or token-limit skips. All 300 prompts passed the reported 150-content-token limit. The original prompt-bank SHA-256 exactly matches the repository version, with 60 families and no split crossover. The reported base revision and LoRA SHA-256 match the verified [Stage 02 adapter](../../02_LoRA_Training/Fungal_Infection/adapter_manifest.json).

The supplied manifest is truncated: 466 complete train rows and one incomplete row, not all 1,500 records. Every complete row matches the frozen prompt text, split, family, phenotype and seed schedule. The 466 rows consistently record SD2.1 Base, LoRA scale 0.9, 30 denoising steps, guidance 7.5, DPMSolverMultistepScheduler, no textual inversion, and GENERATED status. These settings are directly verified for the supplied subset only. [Verification details](generation_evidence_verification.json). Full manifest remains pending; keep original image-level metadata private.

**Label limitation:** The bank includes 30 angular-cheilitis prompts flagged HOLD_FOR_DIAGNOSTIC_REVIEW. The supplied subset contains 45 generated records explicitly labelled angular_cheilitis_candida_unconfirmed. These are morphology-conditioned outputs, not confirmed fungal infections. Report the label limitation, not a claim of diagnostic validity.

The final frozen P00 counts are 1,049/225/225 (1,499). The one-image difference from generation is not attributed to a particular QC exclusion until Stage 04 reports are recovered. Original generated images were not independently checked and no GPU replay was performed. The saved all-splits run may differ from defaults in the preserved notebook; exact executed source revision remains pending.

Final frozen counts are separate from pre-QC generation totals; see [synthetic preprocessing](../../04_Synthetic_Preprocessing/README.md) and [P00 synthetic counts](../../08_Research_Extensions/P00_Preflight/synthetic_split_counts.csv). Keep per-image records and weights private.
