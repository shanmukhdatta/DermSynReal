# Evaluation methodology and 36-run evidence

**Matrix:** six backbones × three trained checkpoint regimes × two frozen tests = **36 evaluations** on **18 checkpoint configurations**, not 36 independent training runs.

**Evaluation code:** [ResNet-50](../notebooks/Inference/CrossDomain/01_ResNet50_FULL_EVAL.ipynb) · [ConvNeXtV2](../notebooks/Inference/CrossDomain/02_ConvNeXtV2_Tiny_FULL_EVAL.ipynb) · [DINOv2](../notebooks/Inference/CrossDomain/03_DINOv2_ViTB14_FULL_EVAL.ipynb) · [VMamba](../notebooks/Inference/CrossDomain/04_VMamba_Tiny_S2L5_FULL_EVAL.ipynb) · [PanDerm](../notebooks/Inference/CrossDomain/05_PanDerm_Base_FULL_EVAL.ipynb) · [EfficientNet-B0](../notebooks/Inference/CrossDomain/06_EfficientNetB0_FULL_EVAL.ipynb).

### Evaluation contract

1. Load architecture-matched **FULL**, not SMOKE, checkpoint; record SHA and genuine architecture identity. For VMamba, preserve official `oflex` selective-scan CUDA forward path and exact PyTorch/CUDA compatibility.
2. Mount exactly the frozen real test (1,457; class support **216/87/148/429/232/345**) and synthetic test (1,350; **225 per class**). Use architecture's saved evaluation EXIF, resize, interpolation and normalization. No test augmentations, optimizer updates, temperature tuning, class-index remapping or threshold selection on test.
3. Evaluate all three training regimes separately on **both** tests. Record per-image ID, group ID, ground truth, prediction, probability/logit vector, preprocessing/checkpoint SHA in *private* files; report aggregates publicly.
4. Compute accuracy, balanced accuracy, macro-/weighted F1, all six per-class precision/recall/F1/support, confusion matrix, AUROC/Brier/ECE only when probability arrays truly exist. Report model and seed as dependence units.
5. Verify 36 unique `(model,experiment,test_domain)` keys, domain support and identical manifest fingerprints across all six backbones. Report rather than hide reproduction failures.

**Reported manifest hashes:** real `88ed3b65795a8e24a9c63e37c06d29a82545419925dae7f618cf8a271eac7d8d`; synthetic `d7feb38b92e6830d7d44e2c2da17e51f0a267815524057d68d56f8d8c48c8df7`. These are manifest/fingerprint hashes, not guaranteed raw pixel hashes. The overnight audit later verified the full original real image SHA separately.

**Verification achieved:** 36 unique reports, 18 distinct checkpoint SHA identifiers each shared between two test evaluations; metric arithmetic structurally verified. **12/18** earlier real-test macro-F1 summaries exactly reproduced, **6** differ slightly (max abs **0.002061**): ConvNeXtV2 mixed and synthetic-only, EfficientNet-B0 synthetic-only, ResNet-50 real-only and synthetic-only, VMamba synthetic-only. Original per-image predictions/transforms remain necessary to resolve. The reported AUROC/Brier/ECE **have not** been recalculated from probability arrays.

**Read [RESULTS.md](RESULTS.md) and [STATISTICAL_ANALYSIS.md](STATISTICAL_ANALYSIS.md).** Numerical domain gaps are descriptive; they do not causally identify synthetic quality, source confounding or leakage.
