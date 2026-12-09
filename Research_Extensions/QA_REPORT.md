# DermSynReal Research Extensions v2 - code-level QA

## Verified checks

- Six notebook schemas validated with nbformat and all code cells compiled.
- Six of six complete notebook scripts executed in an empty-input CPU smoke configuration, disabling downloads and optional duplicate processing. Each wrote a status report and aggregate ZIP rather than claiming missing-data results.
- Artificial numerical fixtures verified strict prediction import, probability validation, exact group alignment, grouped paired bootstrap, Holm adjustment, CIELAB conversion, temperature optimization, convex validation-weighted ensembling, Fréchet feature distance, CKA, density/coverage and C2ST.
- Artificial producer-consumer fixtures verified cache hash tamper rejection, wrong-cohort/wrong-encoder rejection, row-order alignment, streamed checkpoint ZIP member hashing, stale-output rejection and correct propagation of partial status.
- A toy PyTorch CPU forward pass checked image transforms, probability shape and classifier-head feature extraction. It did not exercise real trained architectures or Kaggle CUDA.
- An artificial end-to-end fixture built a tiny six-class two-domain folder tree, actual split manifests, 36 original-format evaluation records, validation exports and feature banks. It completed 36 grouped intervals, 30 statistical contrasts, 72 calibration rows, 20 fixed and 40 weighted ensemble comparisons, and feature C2ST, class-gap correlations, quality, visual duplicate screening, same-input CKA, mixed-domain probe, and curation with available splits. Missing synthetic-train probabilities were explicitly PARTIAL in that test. These counts refer solely to test fixtures, not DermSynReal results.

## Remaining unverified / input-dependent

- No actual Kaggle sessions, actual private checkpoints, original data or real evaluation exports were run in the QA environment. GPU loader compatibility (especially official VMamba CUDA and PanDerm source/timm combinations) is not guaranteed.
- Independent PanDerm raw pretrained checkpoint conversion and biometric feature extraction are not bundled. Approved independent encoder/feature artifacts are required for these optional modules. Automatic ITA uses supplied reviewed skin masks; no automatic non-lesional segmentation is supplied. Clinician, source, and external evidence depend on verified inputs. The optional equivalence margin is an exploratory CI-inclusion assessment, not formal clinical TOST validation.
- The default 01 GPU configuration covers two model families, not all six. Additional configured runs are necessary for full architecture coverage.
- Existing repository is unchanged. No new measured scientific finding, clinical claim, or publication-readiness declaration is included.

## QA source

`qa_source/` contains the compact source generator, common engine, stage scripts and artificial fixture scripts. The six notebooks are self-contained and do not depend on this directory at runtime. Fixture scripts are for development verification only; they must never be used to fill research tables.
