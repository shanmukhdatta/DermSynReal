# DermSynReal — final report (provisional index)

Structural handoff, not the finished scientific report. Original benchmark and completed extensions are linked in the [evidence ledger](EVIDENCE_LEDGER.csv). Missing historical run outputs must be recovered, not invented. P03 pending.

## Real-image preprocessing

Original Kaggle 069: 9,791 raw images passed integrity. Candidate edges: 874 exact, 1,610 orientation-aware pHash and 2,988 ResNet similarity. At cosine 0.90 there were 7,430 initial components; two cross-label components (six images) were quarantined. Final: 9,785 eligible images in 7,428 visual groups, seed 42, and train/validation/test counts 6,908/1,420/1,457. Four aggregate reports recovered as pasted text; all 18 class/split counts and final group total match P00. Candidate edges are not unique duplicate counts; patient independence remains unverified. [Evidence](../results/01_Real_Preprocessing/).

## Class-specific LoRA training

All six original FULL inference bundles and training run records recovered. All adapter weight SHA-256 values match their producer manifests and are distinct. All six class-specific training counts match P00 (6,908 images combined). Common saved configuration: SD2.1 Base at the recorded immutable revision, epsilon prediction, UNet LoRA rank 16, resolution 512, batch 1, gradient accumulation 4, constant LR 0.0001, fp16, seed 42, and 500 optimizer updates per class. Six successful exit codes, 3,000 optimizer updates, and 11,992 rounded console loss observations were verified. The [consolidated training summary](../results/02_LoRA_Training/training_summary.csv) and [50-step loss blocks](../results/02_LoRA_Training/training_loss_50step_blocks.csv) accompany the individual evidence directories. Pasted command/status values are retained with byte-level provenance caveats. Console loss is not validation or original TensorBoard loss. Actual production-generation use, clinical quality and independent GPU replay are not established. [Evidence](../results/02_LoRA_Training/).

## Six-class synthetic generation

Fungal Infection production reports recovered: 300 prompts and 1,500 reported generated PNG/metadata pairs (1,050/225/225), no failures or token-limit skips. The reported prompt-bank digest and trained adapter linkage match GitHub. Only 466 complete manifest records were supplied (truncated paste), all matching the prompt bank and recording LoRA scale 0.9, 30 steps, guidance 7.5, DPM-Solver multistep scheduler and no textual inversion. The original bank includes angular-cheilitis prompts flagged for diagnostic review; some generated records have unconfirmed fungal etiology. Full manifest, exact execution revision and five other classes' production reports remain pending. The final P00 fungal count is 1,499; Stage 04 must establish the reason for the difference. [Evidence](../results/03_Synthetic_Generation/).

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
