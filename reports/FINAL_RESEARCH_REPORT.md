# DermSynReal — final report (provisional index)

Structural handoff, not the finished scientific report. Original benchmark and completed extensions are linked in the [evidence ledger](EVIDENCE_LEDGER.csv). Missing historical run outputs must be recovered, not invented. P03 pending.

## Real-image preprocessing

Original Kaggle 069: 9,791 raw images passed integrity. Candidate edges: 874 exact, 1,610 orientation-aware pHash and 2,988 ResNet similarity. At cosine 0.90 there were 7,430 initial components; two cross-label components (six images) were quarantined. Final: 9,785 eligible images in 7,428 visual groups, seed 42, and train/validation/test counts 6,908/1,420/1,457. Four aggregate reports recovered as pasted text; all 18 class/split counts and final group total match P00. Candidate edges are not unique duplicate counts; patient independence remains unverified. [Evidence](../results/01_Real_Preprocessing/).

## Class-specific LoRA training

Six corrected SD2.1 adapter training sources. Acne FULL bundle recovered: producer manifest records UNet rank 16, 512 resolution, 500 configured steps, Diffusers 0.35.1 and exact base-model revision; actual adapter weight digest matches the manifest. Acne's recovered command and console log confirm 1,046 training images, batch 1, accumulation 4, LR 0.0001, seed 42, fp16 and successful 500/500 completion. Console-derived loss records are retained with rounding and provenance caveats. Vitiligo FULL bundle and training records also recovered: matching weight SHA-256, 1,608 real-train images matching the frozen split, the same rank 16/512/500-step configuration, LR 0.0001, batch 1, accumulation 4, fp16, seed 42, and successful exit. Its 2,000 console loss observations cover all 500 updates. Hyperpigmentation FULL bundle and matching training log also recovered: matching weight SHA-256, 771 real-train images matching the frozen split, rank 16/512/500 steps, LR 0.0001, batch 1, accumulation 4, fp16, seed 42, and successful exit. Its 1,998 console loss observations cover all 500 updates. Normal Skin FULL bundle and matching training records also recovered: matching weight SHA-256, 1,940 real-train images matching the frozen split, rank 16/512/500 steps, LR 0.0001, batch 1, accumulation 4, fp16, seed 42, and successful exit. Its 2,000 console loss observations cover all 500 updates. Fungal Infection FULL bundle and matching training records also recovered: matching weight SHA-256, 403 real-train images matching the frozen split, rank 16/512/500 steps, LR 0.0001, batch 1, accumulation 4, fp16, seed 42, and successful exit. Its 1,996 console loss observations cover all 500 updates. Skin Cancer bundle and run records await recovery. [Evidence](../results/02_LoRA_Training/).

## Six-class synthetic generation

Six corrected generator sources and original disease prompt banks. Original production manifests and generator revisions await recovery. [Evidence](../results/03_Synthetic_Generation/).

## Synthetic preprocessing

Merger and lightweight QC match the final image_manifest.csv schema; exact saved execution versions need confirmation. Final dataset: 8,980 images. [Evidence](../results/04_Synthetic_Preprocessing/).

## Classifier training

Twelve final notebook sources covering six architectures and three regimes. Eighteen checkpoint records verified in P00; actual histories/configs await recovery. [Evidence](../results/05_Classifier_Training/).

## Cross-domain evaluation

Six inference-only sources, 36 original evaluations, 216 per-class records and 18 real-test reproduction comparisons. [Evidence](../results/06_Cross_Domain_Evaluation/).

## Historical diagnostic audits

The overnight four-stage audit was historically executed; four additional diagnostic notebook sources are CODE ONLY unless original outputs are supplied. [Evidence](../results/07_Diagnostic_Audits/).

## Research extensions P00–P05

P00, scoped P01, pixel P02, core P04 and core P05 aggregates are present. P03 remains pending. [Evidence](../results/08_Research_Extensions/).
