# DermSynReal — final report (provisional index)

Structural handoff, not the finished scientific report. Original benchmark and completed extensions are linked in the [evidence ledger](EVIDENCE_LEDGER.csv). Missing historical run outputs must be recovered, not invented. P03 core results recovered; remaining audits and figure transfer pending.

## Real-image preprocessing

Original Kaggle 069: 9,791 raw images passed integrity. Candidate edges: 874 exact, 1,610 orientation-aware pHash and 2,988 ResNet similarity. At cosine 0.90 there were 7,430 initial components; two cross-label components (six images) were quarantined. Final: 9,785 eligible images in 7,428 visual groups, seed 42, and train/validation/test counts 6,908/1,420/1,457. Four aggregate reports recovered as pasted text; all 18 class/split counts and final group total match P00. Candidate edges are not unique duplicate counts; patient independence remains unverified. [Evidence](../results/01_Real_Preprocessing/).

## Class-specific LoRA training

All six original FULL inference bundles and training run records recovered. All adapter weight SHA-256 values match their producer manifests and are distinct. All six class-specific training counts match P00 (6,908 images combined). Common saved configuration: SD2.1 Base at the recorded immutable revision, epsilon prediction, UNet LoRA rank 16, resolution 512, batch 1, gradient accumulation 4, constant LR 0.0001, fp16, seed 42, and 500 optimizer updates per class. Six successful exit codes, 3,000 optimizer updates, and 11,992 rounded console loss observations were verified. The [consolidated training summary](../results/02_LoRA_Training/training_summary.csv) and [50-step loss blocks](../results/02_LoRA_Training/training_loss_50step_blocks.csv) accompany the individual evidence directories. Pasted command/status values are retained with byte-level provenance caveats. Console loss is not validation or original TensorBoard loss. Actual production-generation use, clinical quality and independent GPU replay are not established. [Evidence](../results/02_LoRA_Training/).

## Six-class synthetic generation

Fungal Infection and Vitiligo production reports recovered: each reports 300 prompts and 1,500 generated PNG/metadata pairs (1,050/225/225), no failures or token-limit skips. Both prompt-bank SHA-256 values and trained adapter linkages match GitHub; each bank has 60 prompt families and no cross-split family overlap. The supplied pasted manifests are incomplete (466 Fungal and 325 Vitiligo complete records, all train). Every complete record matches its original prompt bank and seed schedule and records SD2.1 Base, LoRA scale 0.9, 30 steps, guidance 7.5, DPM-Solver multistep scheduler and no textual inversion. The Fungal bank includes angular-cheilitis prompts flagged for diagnostic review; fungal etiology is unconfirmed. All Vitiligo prompt-bank entries are flagged for pilot review. Full manifests, exact execution revisions and four other classes' production reports remain pending. Both final P00 counts are 1,499; the one-image difference per class remains to be explained by Stage 04 evidence. [Evidence](../results/03_Synthetic_Generation/).

## Synthetic preprocessing

Merger and lightweight QC match the final image_manifest.csv schema; exact saved execution versions need confirmation. Final dataset: 8,980 images. [Evidence](../results/04_Synthetic_Preprocessing/).

## Classifier training

Twelve final notebook sources covering six architectures and three regimes. Eighteen checkpoint records verified in P00; actual histories/configs await recovery. [Evidence](../results/05_Classifier_Training/).

## Cross-domain evaluation

Six inference-only sources, 36 original evaluations, 216 per-class records and 18 real-test reproduction comparisons. [Evidence](../results/06_Cross_Domain_Evaluation/).

## Historical diagnostic audits

The overnight four-stage audit was historically executed; four additional diagnostic notebook sources are CODE ONLY unless original outputs are supplied. [Evidence](../results/07_Diagnostic_Audits/).

## Research extensions P00–P05

P00, scoped P01, pixel P02, core P04 and core P05 aggregates are present. P03-A/E were recovered from the interrupted run (18,765 frozen DINOv2 embeddings; cohort matched; historical producer bank hash unavailable). B/C/D executed on the same verified bank: independent source probe accuracy 98.62%, AUROC 0.99847 on 2,252 class-matched test images; UMAP and t-SNE cover all 2,807 frozen test embeddings. Vitiligo shows greatest coverage (0.34963) and Skin cancer lowest (0.04889). This supports substantial representation-level domain shift, not clinical validity. A/E tables were reconstructed from reported outputs; B/C/D notebook and text artifact bytes match the supplied archives. Four original PNGs are verified locally but pending Git transfer. P03-F was executed on the same recovery-audited bank (1,350 synthetic test queries; 225 per class; seed 42). Across six equally represented classes, mean nearest cosine similarities were 0.58237 to size-matched real training references and 0.57941 to real test references (difference +0.00296; class-wise range −0.01727 to +0.01757). The four producer-listed artifact SHA-256 digests matched the supplied ZIP. The result is a single descriptive matched draw, not a significance test or proof of absence of memorization. G remains an optional unexecuted independent screen and H is deferred. [F evidence](../results/08_Research_Extensions/P03_Representation/F_Nearest_Neighbors/). [Evidence](../results/08_Research_Extensions/).
