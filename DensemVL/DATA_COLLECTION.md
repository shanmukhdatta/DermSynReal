# Dataset collection — provenance declarations and gaps

## Real collection

**Raw:** [Facial Skin Conditions — Real Image Collection](https://www.kaggle.com/datasets/shanmukhadattaboda/facial-skin-conditions-real-image-collection). Its original Kaggle directory was named `Face_Skin_datset` (sic). Canonical Kaggle 069 preprocessing scanned **9,791 image files** and retained **9,785** after six conflicting-label images were quarantined.

**Processed/frozen:** [Facial Dermatology Image Dataset](https://www.kaggle.com/datasets/shanmukhadattaboda/facial-dermatology-image-dataset); class folders: `Acne`, `Fungal_infection`, `Hyper_Pigmentation`, `Normal_Skin`, `Skin_cancer`, `Vitiligo`. Labels reflect upstream dataset categories, not verified clinical adjudication. ISIC lesion imagery can differ from ordinary facial photos. The broad categories need medical-taxonomy review.

## Declared original source registry

Recovered from the separate *Skin dataset resume* source notebook `DermaLens_Source_Classifier_Audit_Kaggle.ipynb`. **These are declared source candidates, not verified individual-image lineage.** Do not infer a source from a disease label, especially for multi-source classes.

| Class | Declared source ID | Declared upstream location |
|---|---|---|
| Acne | ACNE04 | https://huggingface.co/datasets/Layered-Labs/ACNE04 |
| Vitiligo | VIT_FIGSHARE_15067257 | https://figshare.com/articles/dataset/public_dataset_zip/15067257 |
| Vitiligo | VIT_MENDELEY_WBVNKMBXBF | https://data.mendeley.com/datasets/wbvnkmbxbf/1 |
| Hyperpigmentation | MELASMA_MEMI_DS | https://figshare.com/articles/figure/MEMI-_DS_A_Benchmark_Melasma_Image_Dataset_for_Image_Segmentation/29209229 |
| Hyperpigmentation | MELASMA_ROBOFLOW_HYYP | https://universe.roboflow.com/acnemodel-fyjwb/melasma-hyyp |
| Fungal infection | DERMAICON_TINEA_FACIEI | https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/W7OUZM |
| Fungal infection | GOOGLE_SCIN | https://github.com/google-research-datasets/scin |
| Skin cancer | ISIC_HIBA_2019_2022 | https://api.isic-archive.com/doi/hospital-italiano-de-buenos-aires-skin-lesions-images-2019-2022/ |
| Normal skin | KAGGLE_OILY_DRY_NORMAL | https://www.kaggle.com/datasets/shakyadissanayake/oily-dry-and-normal-skin-types-dataset |

The external source-audit notebook deliberately leaves **per-image** original_source blank for Vitiligo, Hyperpigmentation and Fungal infection until reviewed against acquisition records. Single-source entries are also declarations, not independent per-image proofs.

## Synthetic input

**Processed Kaggle dataset:** `shanmukhadattaboda/facial-dermatology-synthetic-image-dataset`. Uploaded executed overnight audit counted **8,980** accepted-folder files (6,282 train / 1,348 val / 1,350 test). File presence and intended label do **not** establish diffusion provenance, clinical realism, human acceptance or prompt-family independence.

## Source-audit plan

Create a PRIVATE evidence table: `image_id, sha256, canonical_class, original_source_id, original_dataset_version, source_url, license, acquisition_modality, patient_group_if_authorized, review_decision, reviewer, split`. Require image-level assignments with verifiable download records. Publish only privacy-cleared class-by-source counts. Source-held-out testing is possible only where multiple independent sources cover each class sufficiently.

| Still missing | Value | Actual evidence location |
|---|---|---|
| Original source/count per image | TBD | |
| Medical label authority and adjudication | TBD | |
| License, consent and redistribution compatibility | TBD | |
| Per-source modality / facial filtering | TBD | |
| Source imbalance across frozen splits | TBD | |
| External real dataset independent of collection | TBD | |

Do not mix preliminary older dataset audit counts (other project) with the fixed 9,785-image final corpus.
