# Vitiligo — synthetic generation evidence

[Stage index](../README.md) · [Source notebook](../../../notebooks/03_Synthetic_Generation/Vitiligo/03_SD21_Vitiligo_Generation_FULL.ipynb) · [LoRA evidence](../../02_LoRA_Training/Vitiligo/README.md)

## Files in this folder

| File | Contents |
| --- | --- |
| [summary.json](summary.json) | Supplied run summary and split-level generation checks. |
| [prompt_source.json](prompt_source.json) | Prompt source and recorded provenance. |
| [token_audit_summary.json](token_audit_summary.json) | Supplied prompt token audit summary. |
| [generation_evidence_verification.json](generation_evidence_verification.json) | Derived checks on supplied aggregate and partial manifest evidence. |

## Recorded evidence and limitations

Run `vitiligo_20261101T082500Z_full_all_splits` (1 November 2026). Three producer reports recovered as pasted JSON: [summary](summary.json), [prompt source](prompt_source.json), [token audit](token_audit_summary.json). Original file bytes are not independently verified.

Reported full all-splits generation: 300 prompts, five images each, 1,050 train / 225 validation / 225 test images, 1,500 verified PNG/metadata pairs, no failures or token-limit skips. All 300 prompts passed the reported 150-content-token limit. The prompt-bank SHA-256 matches the repository exactly, with 60 families and no split crossover. The base revision and LoRA SHA-256 match the verified [Stage 02 adapter](../../02_LoRA_Training/Vitiligo/adapter_manifest.json).

The supplied manifest is truncated: 325 complete train rows and one incomplete row, not all 1,500 records. Every complete row matches the original prompt text, split, family, phenotype and seed schedule. All 325 record SD2.1 Base, LoRA scale 0.9, 30 denoising steps, guidance 7.5, DPMSolverMultistepScheduler, no textual inversion and GENERATED status. These settings are verified for the supplied subset only. [Verification details](generation_evidence_verification.json). Full manifest remains pending; keep original image-level metadata private.

The prompt bank contains 120 non-segmental-appearance, 90 segmental-appearance and 90 focal-undetermined-appearance prompts. All 300 are marked PILOT_REVIEW_REQUIRED; appearance labels are not clinically established subtypes.

Final frozen P00 counts: 1,049/225/225 (1,499). The one-image difference from generation is not attributed to a particular QC exclusion until Stage 04 reports are recovered. Original images not independently checked, no GPU replay, exact executed source revision pending.

Final frozen counts are separate from pre-QC generation totals; see [synthetic preprocessing](../../04_Synthetic_Preprocessing/README.md) and [P00 synthetic counts](../../08_Research_Extensions/P00_Preflight/synthetic_split_counts.csv). Keep per-image records and weights private.
