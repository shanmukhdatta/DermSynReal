# Real-source confounding and synthetic-source separation

## Separate the TWO different "source classifier" questions

**Study A — within REAL dataset:** can the disease class or acquisition site be predicted from nonclinical metadata, image borders, backgrounds, style, camera pipeline or the original collection? A source–class correlation can inflate within-dataset real test performance **even if** exact duplicate groups were split correctly. A *site-source* classifier within a disease needs genuine, independently verified `original_source` for each image; the external 'Skin dataset resume' source audit currently has incomplete per-image provenance.

**Study B — REAL vs SYNTHETIC:** binary label `real=0, generated=1`, disease-balanced train/val/test. This detects image-domain differences, but does **not** itself show that the six-class disease classifiers learned the same differences. Our overnight Work 3 already did a low-res experiment; the separate later controlled CNN code has no user-supplied output yet.

## What is genuinely measured

1. **Nonclinical metadata → six real disease classes:** held-out 1,457 real-test images, **macro-F1 0.68977**, accuracy **0.65546**, balanced accuracy **0.69040**, using format, width/height, file bytes, EXIF/aspect ratio and other file properties. This proves class label information is strongly associated with imaging metadata. It **does not** prove ResNet/PanDerm/etc used those cues.
2. **Metadata → binary real-vs-generated:** **AUROC 1.000**, because the actual attached real files were JPEG while generated files were PNG. A trivial encoding shortcut; not diffusion-feature detection.
3. **Full low-resolution pixels → binary source:** AUROC **0.843866**, accuracy **0.771721**. **Border view → binary source:** AUROC **0.819139**, accuracy **0.743612**. Border crop still includes peripheral face anatomy; it is not genuinely lesion-free.
4. **Source provenance:** declared upstream sites are listed in [DATA_COLLECTION.md](DATA_COLLECTION.md), but no verified image-level site audit / source-held-out disease evaluation exists.

## Definitive, non-random next tests

| Test | Control / split rule | Endpoint | Causal limit |
|---|---|---|---|
| Source×class contingency | Use independently verified original site IDs, never guess from class | Counts per split, Cramér's V, dominance by class/source, source-balanced subset feasibility | Association only |
| Disease CNN on standardized imagery | Start with **existing ResNet50 and PanDerm checkpoints**. Fixed same images, predeclared RGB decode, EXIF, crop/resize; comparison with matching baseline predictions | Paired real-test macro-F1/per-class change and confidence intervals | Perturbation itself may remove clinical detail |
| True background/nonlesion control | Use annotation-validated skin/lesion mask, consistent masks on held-out images; include plausible negative-control mask | Lesion-only vs background-only vs full-view disease prediction | Mask errors and shape can leak labels |
| Verified source-held-out real test | Train/fine-tune on sources with class coverage, evaluate unseen collection/source | Macro-F1, per-class and calibration across sources | Requires adequate provenance + clinical source comparability |
| Binary source CNN after identical preprocessing | Disease-balanced, prompt-/group-disjoint, identical decoding/encoding and views; compare to prior source baselines descriptively | AUROC by class, held-out predictions, error analysis | Cannot prove disease-model shortcut reliance alone |

**Decision gate:** If original disease classifiers remain accurate under source-controlled/lesion-focused conditions, real-test performance appears more compatible with morphology recognition (not conclusive absence of confounding). If strong background/site dependence emerges, design a **source-controlled training intervention**. In either case, independently examine synthetic morphology before declaring synthetic quality the sole cause of cross-domain failure.

**Do not repeat another generic binary source classifier** unless a specific control from the completed notebook is missing. Existing model predictions and the original within-real source mapping are higher priorities.
