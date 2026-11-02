> **Current status — November 2026:** Subsequent corrected six-class generation and LoRA notebook variants are indexed in [CORRECTED_NOTEBOOKS_INDEX.md](CORRECTED_NOTEBOOKS_INDEX.md). The details below document the earlier design and eligibility gates; they are not a fresh assertion that every listed notebook is unexecuted. Clinical source labels and image rights still require independent review.

# DermSynReal — six-class synthetic generation and LoRA training

The **only real-image dataset** is Kaggle v2 `shanmukhadattaboda/facial-skin-conditions-real-image-collection`: `/kaggle/input/datasets/shanmukhadattaboda/facial-skin-conditions-real-image-collection/Face_Skin_dataset`. The raw class folder spellings are preserved as uploaded. **Never train on the raw collection**: first run `notebooks/Preprocessing/Real_Data/00_Facial_Real_V2_Kaggle_Start_Here.ipynb`, complete real-label review, and freeze the protected 70/15/15 split. Labels and original source licenses still need independent verification. No Kaggle GPU executions are claimed yet.


The class folders are correctly spelled: `Acne/`, `Fungal_Infection/`, `Hyperpigmentation/`, `Normal_Skin/`, `Skin_Cancer/`, `Vitiligo/`.

Every class contains `01_...` inference and `02_...` LoRA training notebooks, plus its class README and audit notes. **01** reads the existing `prompts/` 300-prompt JSON (210 train/45 val/45 test across 60 disjoint families); five train prompts are run by default as a GPU pilot. `PROMPT_VARIANT='generic'` generates the matched disease-name baseline E1; `PROMPT_VARIANT='morphology'` generates E2. Save these as separate run outputs and review them independently. Set `PROMPT_LIMIT=None` for all train prompts, or `PROMPT_PARTITION='val'/'test'` to create separate diagnostics. Never merge held-out prompt-family generations into training.

**02** requires `real_all_manifest.csv`, approved split images, `label_audit_summary.json` with `passed=true`; subtype LoRAs need independent subtype review. No fallback to the original unsplit Kaggle folders. The generator output includes `metadata.jsonl`, `reports/generation_manifest.csv`, `reports/synthetic_pool_review_draft.csv`, `reports/generation_summary.json`, `run_log.jsonl` and images. The LoRA output includes `trainer_console.log`, checkpoint weights, provenance and `run_log.jsonl`. Save Kaggle outputs as versioned datasets. Do not commit clinical photographs, generated full-image pools, large checkpoints, or private logs to GitHub.

**After generation:** manually review disease morphology, novelty, exact/near-duplicates and source licensing. Approve only reviewed images in the synthetic pool, run `Preprocessing/Synthetic_Data/`, then use `scripts/build_experiment_manifests.py` to build matched E0–E4 training inputs. Test is real-only primary.


## Class-specific splits and LoRA evidence

Each of the six `02_` LoRA notebooks uses the **same** reviewed global real train/val/test split and exports `class_frozen_split_counts.csv` plus private `class_frozen_split_assignments.csv` for its target class (and reviewed subtype when applicable). Only the class's **train** files are linked into its LoRA imagefolder; validation and test photos remain excluded. A raw-folder independent split is intentionally **not** enabled because it risks patient/near-duplicate leakage between classes.

The `01_` diffusion notebooks save full `notebook_console.log` and the existing `run_log.jsonl` and image manifests. The `02_` LoRA notebooks save notebook and trainer console logs, training provenance, partition statistics, and checkpoints. Both generic E1 and morphology E2 must preserve matched model/adapter identities for controlled comparisons. Never infer a diagnosis from the generated image alone.


## Exactly 1,500 images per class with the authored prompt bank

With `IMAGES_PER_PROMPT=5`, generate the three original **nonoverlapping** prompt partitions: `PROMPT_PARTITION='train'; PROMPT_LIMIT=None` gives 210 × 5 = 1,050 synthetic **training** candidates; repeat separately for `'val'` and `'test'` with `PROMPT_LIMIT=None` to get 45 × 5 = 225 in each diagnostic partition, totaling 1,500 per class before review or image rejection. Every generator now writes distinct `prompt_<variant>/<partition>/offset_<start>_count_<N>` folders, so repeated batches don't overwrite one another. For a roughly 1,500-image **train-only** pool use 210 authored training prompts with 7–8 images/prompt, but record the actual count and do not use held-out prompt families for training.
