# DermSynReal — final report (provisional index)

Structural handoff, not the finished scientific report. Original benchmark and completed extensions are linked in the [evidence ledger](EVIDENCE_LEDGER.csv). Missing historical run outputs must be recovered, not invented. P03 pending.

## Real-image preprocessing

Original Kaggle 069 source; 9,791 raw images, six conflicting-label exclusions, 9,785 frozen images in 7,428 visual groups. Reuse the frozen split. [Evidence](../results/01_Real_Preprocessing/).

## Class-specific LoRA training

Six corrected SD2.1 adapter training sources. Actual adapter manifests, logs and hashes await recovery. Train-only input. [Evidence](../results/02_LoRA_Training/).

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
