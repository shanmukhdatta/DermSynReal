# DermSynReal Research Extensions v2 - Kaggle launch guide

This release supersedes **v1**. Six standalone notebooks contain the implementation and their shared engine; you do not need to install a separate DermSynReal Python package or copy source cells between notebooks. Existing GitHub notebooks, checkpoints and published aggregate metrics are unchanged. The notebooks never retrain the six original classifier architectures. Only lightweight domain probes and post-hoc validation-only optimizers are fitted.

**Release verdict:** code-level checks and CPU fixture integration passed. Actual Kaggle GPU compatibility, original private data access and the independent clinical/provenance gates remain unverified. A successful notebook execution is not proof of medical validity or publication readiness. Do not remove input checks to make a run finish.

## 1. Required original inputs

Attach the ORIGINAL frozen versions (not resplit copies):

| Artifact | Link or contract |
|---|---|
| Real processed images | https://www.kaggle.com/datasets/shanmukhadattaboda/facial-dermatology-image-dataset ; 6,908 train / 1,420 validation / 1,457 test |
| Synthetic processed images | https://www.kaggle.com/datasets/shanmukhadattaboda/facial-dermatology-synthetic-image-dataset ; 6,282 train / 1,348 val / 1,350 test |
| Raw real collection (optional provenance review) | https://www.kaggle.com/datasets/shanmukhadattaboda/facial-skin-conditions-real-image-collection |
| Real frozen groups | Original `10_frozen_real_split_manifest.csv` from Kaggle 069: `image_id,group_id,class,split` |
| Synthetic groups | Original `reports/split_manifest.csv`: `output_path` or `relative_path`, `class_name,split,prompt_family_id` |
| Saved evaluations | Six original model `EVALUATION_ONLY.zip` archives or extracted directories, three regimes x two domains per model |
| Classifier weights | Original eighteen FULL `best_model.pt` files or per-checkpoint `*_artifact.zip` containing `checkpoints/best_model.pt` |

Actual private Kaggle output URLs and mount paths were not available to us. Data auto-discovery recognizes the repository slugs at `/kaggle/input/datasets/shanmukhadattaboda/<slug>` and `/kaggle/input/<slug>`. Set explicit overrides in the first code cell if detection is ambiguous.

Frozen label order: `Acne`, `Fungal_infection`, `Hyper_Pigmentation`, `Normal_Skin`, `Skin_cancer`, `Vitiligo`.

The original evaluation archives must contain `real_test_manifest.csv`, `synthetic_test_manifest.csv`, each `<regime>__<domain>_test_predictions.csv`, and the corresponding `<regime>__<domain>_test_metrics.json`. Prediction files need `relative_path,true_label,pred_label` and the six `prob_<class>` columns. Their reported checkpoint hashes, frozen test fingerprints, class supports, exact paths and macro-F1 must agree with the original report. This verifies membership and reported metrics, not image-byte equality from the historical path/size fingerprint.

Example configuration (paths below are placeholders, not actual discovered paths):

```python
EVAL_SOURCES = {
    'dinov2_vitb14': '/kaggle/input/YOUR-EVALUATION-EXPORT/dino_EVALUATION_ONLY.zip',
}
CHECKPOINTS = {
    'dinov2_vitb14': {
        'real_only': '/kaggle/input/YOUR-DINO-REAL/checkpoints/best_model.pt',
        'synthetic_only': '/kaggle/input/YOUR-DINO-SYN/artifact.zip',
        'mixed': '/kaggle/input/YOUR-DINO-MIXED/artifact.zip',
    },
}
REAL_MANIFEST = '/kaggle/input/YOUR-FROZEN-REAL/10_frozen_real_split_manifest.csv'
SYN_MANIFEST = '/kaggle/input/YOUR-FROZEN-SYN/reports/split_manifest.csv'
```

Model keys: `resnet50`, `convnextv2_tiny`, `dinov2_vitb14`, `vmamba_tiny_s2l5`, `panderm_base`, `efficientnet_b0`. Regimes: `real_only`, `synthetic_only`, `mixed`.

## 2. Run matrix (dependencies, not a time schedule)

| Notebook | Accelerator | Start with these inputs | Later dependent module |
|---|---|---|---|
| 00 Assets Preflight | CPU | Both datasets, group manifests, evaluation ZIPs, checkpoint sources | None; byte-hash verification of available weights is streamed, no GPU/model load |
| 01 Integrity & Shortcuts | GPU | Both datasets and exact weights for selected models; real group manifest for shortcut CIs | Exports train/test features and validation probabilities; optional provenance table, optional synthetic train scoring |
| 02 Domain Discrimination | CPU | Both datasets, BOTH original group manifests; evaluation ZIPs for classwise transfer correlations | Attach 03 independent DINO/PanDerm NPZ banks and their checksum sidecars |
| 03 Representation & Quality | GPU for encoder extraction; CPU analyses | Both datasets, Internet for DINO weights or exact local independent pretrained DINO state dict | Attach 01 train/test feature banks for CKA, alignment, mixed-model domain probes; optional independent PanDerm and authorized face feature inputs |
| 04 Statistical Analysis | CPU | Six original evaluation archives, group manifests for CIs | Attach 01 validation exports for temperature scaling; optional reviewed ITA masks/table |
| 05 Applications & Validation | CPU for ensembles/curation/review; GPU for external | Original evaluation archives | Attach 01 validation probabilities and 03 DINO bank; verified external data and clinician ratings optional |

The **initial stages can run in parallel** after checking their own inputs. Run 00 first if you are unsure which inputs are mounted. Do not launch expensive GPU inference until the chosen checkpoint artifacts have matching hashes and the frozen data tests pass. Kaggle sessions do not share `/kaggle/working` automatically. Save the producer's outputs, extract the PRIVATE archive, attach it privately to the consumer, then rerun the dependent stages in a **fresh** output directory. `RUN_PIXEL_PROBES=False` for a feature-only 02 rerun; `RUN_DINO_BANK=False` for a CKA-only 03 rerun. If a cached bank is available, set `EMBEDDING_BANK` rather than extracting DINO again.

Use a **new OUTPUT_ROOT** for each separate run; v2 refuses old populated directories or ZIPs. Default paths are `/kaggle/working/DERMSYNREAL_EXTENSIONS_V2_00` through `_05`.

### GPU settings and avoiding redundant computation

- Default `GPU_MODELS=['dinov2_vitb14','convnextv2_tiny']`, `GPU_REGIMES=['real_only','synthetic_only','mixed']`; the choice to start with two representative backbones is a compute-saving default, NOT coverage of all six. Extend to ResNet-50 / EfficientNet-B0 as inputs permit. To cover PanDerm and VMamba, execute dedicated 01 sessions with a distinct output root, `GPU_MODELS=['panderm_base']` or `['vmamba_tiny_s2l5']`, all three original weights for the chosen model, and `ALLOW_CANONICAL_BUILDERS=True`. They reuse SHA-verified architecture code from the owner's pinned original GitHub notebooks. PanDerm requires a fresh separate timm-compatible session; VMamba's original forward CUDA extension may need compilation and is runtime-sensitive. Do not change architecture or substitute a checkpoint to make it work.
- 01 checks the exact weight SHA and actual full-view macro-F1 against the original result before producing derived features. Default tolerance is `1e-6`. A mismatch blocks the affected domain/regime; reconcile the exact transform, dataset, checkpoint and runtime. No false reproduction claims.
- 01 exports `<model>__<regime>__<domain>_test_features.npz` and `<model>__<regime>__<domain>_val_predictions.csv`; mixed checkpoints also export `<model>__mixed__<domain>_train_features.npz` by default. Perturbations are applied only to real-test real-only and mixed models. Full/center/border/standardized comparisons are geometric stress tests, not lesion segmentation or causal proof of shortcut use.
- `RUN_MIXED_TRAIN_FEATURES=False` skips mixed training-set feature extraction if compute is tight. The corresponding representation-domain probe stays blocked until those features exist. `RUN_CURATION_INFERENCE=True` additionally exports synthetic-train recognizability probabilities for real-only DINOv2 and PanDerm; default curation uses verified test probabilities and validation exports when available, not the entire 8,980-image corpus.
- `RUN_DUPLICATE_SCREEN=True` enables exact byte and pHash screening (CPU); it uses ImageHash and can require Internet to install. Existing metadata-only results are carried forward as prior evidence. To reuse that earlier screening rather than repeat it, set False and record it as not rerun.
- GPU stages use PyTorch, torchvision, and a compatible timm release; Internet is required when dependencies or pinned architecture source/weights are missing. v2 attempts missing dependencies only when `INSTALL_MISSING_PACKAGES=True`. Actual Kaggle CUDA and package combinations have not been exercised in this environment. Reduce `BATCH_SIZE` if memory is insufficient, not the test cohort. Use one model per session for difficult runtime configurations.

## 3. Share caches safely

Every successful producer creates `<OUTPUT_ROOT>_PRIVATE.zip` and `<OUTPUT_ROOT>_AGGREGATES.zip`. The PRIVATE archive contains per-image paths, probabilities, embeddings, private metadata, and `artifact_hashes.json`. Attach it only in a private Kaggle dataset. Keep the checksum sidecar beside every extracted file from that producer. If several producers' files have been consolidated and sidecars would conflict, set explicit file SHA-256 values in `CACHE_SHA256={filename: sha256}`; do not use hashes invented from the file name. v1 feature caches are not interchangeable with v2 schema. Never publish raw face photographs, path lists, predictions, source mappings or features. Review even aggregate exports for licensing and privacy.

`EMBEDDING_BANK` = path to `frozen_dino_bank.npz` from 03. `PANDERM_BANK` = path to `frozen_panderm_bank.npz` from an independent, owner-reviewed PanDerm encoder. Auto-discovery is allowed when the file name is unique. The checksum file and metadata are mandatory. For example:

```python
FEATURE_BANKS = {'dinov2_vitb14': {
    'real_only_real': '/kaggle/input/PRIVATE-FEATURES/dinov2_vitb14__real_only__real_test_features.npz',
    'mixed_synthetic_train': '/kaggle/input/PRIVATE-FEATURES/dinov2_vitb14__mixed__synthetic_train_features.npz',
}}
VALIDATION_FILES = {'dinov2_vitb14/mixed/real': '/kaggle/input/PRIVATE-VAL/dinov2_vitb14__mixed__real_val_predictions.csv'}
```

Independent banks record encoder type, exact model/weight digest, cohort digest (canonical domain/split/path/class/size metadata), class order, frozen test fingerprints and preprocessing evidence. The historical dataset manifest fingerprints are path/size based, not image-byte signatures. Preserve the exact original dataset versions. CKA pairs the **same inputs** across models/regimes, and real/synthetic class-conditioned distance measures compare different inputs without incorrectly using CKA. The mixed-domain probe is fitted only on frozen mixed-train features and evaluated on held-out groups; it is not an independent pretrained source probe.

## 4. Input-gated studies (do not mark these complete without data)

- **Source association:** `SOURCE_MANIFEST` with verified `image_id,original_source_id`. Unknown provenance stays unknown. A disease label or file dimension is not proof of source.
- **Independent PanDerm:** provide a reviewed pretrained feature NPZ (same bank schema), or `PANDERM_ENCODER_TORCHSCRIPT` with its exact SHA, `PANDERM_ENCODER_SOURCE` and `PANDERM_ENCODER_APPROVED=True`. The approved export must accept normalized 224x224 RGB tensors and output finite [B,D] features under the documented transform. The official raw PanDerm pretraining checkpoint-to-encoder export is **not included**; original six-class fine-tuned weights must never be described as independent generative-quality features. The existing fine-tuned PanDerm can be included in the separate 01/03 checkpoint representation audit.
- **Facial memorization:** image-level independent DINO/PanDerm nearest-neighbor comparisons and cross-split visual candidate screens are implemented. Optional approved anonymous face-feature NPZ (`FACE_FEATURE_BANK`, `FACE_FEATURE_APPROVED=True`) must include documented extractor/weight digest, rights, quality exclusions and same cohort keys. This release analyzes such a bank; it does not extract ArcFace biometric embeddings or determine identities. No inference of identity, patient-level independence, consent, or privacy safety. Never publish individual facial matches. Missing approved face features leave the optional biometric-style resemblance audit blocked.
- **ITA:** `ITA_MASK_MANIFEST` with `domain,relative_path,mask_path` for reviewed non-lesional skin masks, `ITA_MASKS_APPROVED=True`, or a reviewed `ITA_CSV` with `domain,relative_path,ita_bin` and `ITA_REVIEWED=True`. The notebook computes D65 CIELAB and ITA automatically from supplied masks. It does NOT automatically segment/validate non-lesional skin. ITA is a lighting-sensitive image-color proxy, not a clinical Fitzpatrick measurement. Suppress low-support subgroup metrics; coverage and exclusions are reported.
- **Equivalence:** the optional `EQUIVALENCE_MARGIN` must be justified before new analysis. With a specified margin, the 90% paired bootstrap interval inclusion check is exploratory; no formal clinical equivalence claim or separately implemented TOST decision is made. Centered bootstrap p-values are approximate and exploratory; Holm uses a predeclared 30-contrast family, missing comparisons assigned p=1; intervals are pointwise and conditional on saved checkpoints, not training-seed variability.
- **External:** `EXTERNAL_MANIFEST` with `path,class_name,source_id,license`, `EXTERNAL_APPROVED=True`, and `EXTERNAL_SOURCE_EVIDENCE` describing class compatibility and independence. Exact SHA/pHash screening is implemented; optional DINO feature-distance screening requires a matching independent bank, exact encoder and prespecified threshold. Original real-test reproduction is required before external forward inference. Missing external data is not a failed clinical result. No automatic fetching of arbitrary public patient photographs or guesswork about labels.
- **Clinician review:** set `CREATE_REVIEW_PANEL=True`, `REVIEW_PANEL_APPROVED=True` only if authorized to share the sampled images privately. 05 creates anonymized sample IDs and a separate private key; only share the blinded image folder and template, not the key. Attach returned ratings with `REVIEW_CSV`, `REVIEW_KEY_CSV`, `REVIEW_APPROVED=True`. The reviewer must actually perform the review. No model-derived clinical labels or automatic clinician scores.

## 5. Interpret status and return outputs

`EXECUTED` = exact module completed in that run; `PARTIAL` = some expected inputs or dependent submodules did not complete; `BLOCKED` = validation/input/runtime failure; `NOT_RUN` = disabled or explicitly unavailable. A partial prediction grid is never declared complete. In 00, `checkpoint_availability.csv` says PASS only for matching original checkpoint bytes; architecture compatibility still needs the actual forward run. Read `status_private.csv` for specific failure reasons. Send the privacy-reviewed aggregate ZIP and relevant status summary for research interpretation; share raw private artifacts only if needed and authorized.

The full publication claim still depends on real measured results, source/clinical validity, verified external data and the specific contribution. Retain negative findings and all prespecified comparisons. Do not select only favorable outcomes or call this a distinct second publication solely because these are extensions of the original empirical study.
