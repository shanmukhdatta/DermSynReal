# Kaggle execution ledger: what actually ran versus what only exists as code

**Important:** Public GitHub notebooks deliberately have cleared `execution_count` and `outputs`. We have checked **63 notebook JSON files**, but a notebook's existence does not prove a GPU run. All data below preserve that distinction. Add real Kaggle version URLs and hashes to [OPEN_EVIDENCE.md](OPEN_EVIDENCE.md).

| Stage | Canonical code / data | Status | Evidence, result and missing proof |
|---|---|---|---|
| Real source collection | [Raw Kaggle collection](https://www.kaggle.com/datasets/shanmukhadattaboda/facial-skin-conditions-real-image-collection) | Collected / reported | 9,791 raw images, original acquisition-site IDs incomplete |
| Real duplicate grouping/split | [Real notebook](../notebooks/Preprocessing/Real_Data/DermaLens_Real_Dedup_GroupSplit_Kaggle.ipynb) | **REPORTED Kaggle 069**, corroborated by overnight integrity | 9,785 eligible, 7,428 groups, 6,908/1,420/1,457; original file SHA match 9,785/9,785 |
| Per-class SD2.1 generation | [Corrected index](../notebooks/Generation/CORRECTED_NOTEBOOKS_INDEX.md) | **User-reported produced images**; code present | Six full exported generation manifests and accepted/rejected counts **TBD** |
| Per-class LoRA training | [Corrected index](../notebooks/Generation/CORRECTED_NOTEBOOKS_INDEX.md) | **User-reported checkpoint generation**; code present | Six exact full adapter SHA/hyperparameters/GPU logs **TBD** |
| Synthetic merge and split | [Synthetic code](../notebooks/Preprocessing/Synthetic_Data/) | Dataset exists, **exact pipeline execution not independently replayed** | Actual processed 8,980 / 6,282+1,348+1,350; prompt-family manifest missing |
| 18 disease-classifier training configurations | [FinalRuns](../notebooks/Training/FinalRuns/) | **REPORTED RUN** | 18 checkpoint SHA identifiers inferred from 36 metrics; original weight ZIP and run URLs **TBD** |
| 36 domain evaluations | [CrossDomain](../notebooks/Inference/CrossDomain/) | **REPORTED RESULTS** and arithmetic audit | [36-row verified CSV](../reports/experiments/2026-11-cross-domain/metrics_36_evaluations.csv); 12/18 real reproduction exact |
| Four-work overnight audit | Executed `over-night (1).ipynb`, input package `DermSynReal_Overnight_All_4_Audits_VERIFIED_V2_KAGGLE.ipynb` | **EXECUTED**, user supplied notebook + full ZIP | `DERMSYNREAL_4_WORK_OVERNIGHT_AUDIT_RESULTS.zip` has 37 entries; ALL_FOUR_EXECUTED; scientific clearance **NOT_CLEARED** |
| Controlled standardized-vs-blurred binary source CNN | Supplied `DermSynReal_05_Controlled_Real_vs_Synthetic_Source_Training_KAGGLE.ipynb` | **CODE PROVIDED**, user said run started; no actual output received | `DermSynReal_Controlled_Source_Training_RESULTS.zip` **TBD** |
| Phase 6 original-pHash and synthetic prompt IDs | Supplied `DermSynReal_phase6_Kaggle.ipynb` | **CODE PROVIDED; Kaggle result not received** | `DERMSYNREAL_PHASE6_INTEGRITY_RESULTS.zip` **TBD** |
| Phase 7 surrogate full/center/outer image CNN | Supplied `DermSynReal_phase7_Kaggle.ipynb` | **CODE PROVIDED; hold, not priority** | Not direct evidence for shortcut use by 6 pretrained disease models |
| Phase 8 statistical per-image analysis | Supplied `DermSynReal_phase8_Kaggle.ipynb` | **CODE PROVIDED; inputs missing** | 18×2 original per-image predictions and original group IDs **TBD** |
| Original-site within-real source audit | External project `DermaLens_Source_Classifier_Audit_Kaggle.ipynb` | **SOURCE REGISTRY recovered, execution not established** | Its frozen-manifest/provenance paths are blank in available code; any source-specific scores **TBD** |

**Don't add the locally generated *smoke-test result ZIPs* of Phases 6–8 as completed user experiments.** These files tested notebook code with representative fixtures, not the real Kaggle corpus. The earlier binary real-vs-synthetic lightweight detector **did** run as Work 3 of the overnight suite; it is not the later controlled CNN run.

### Where Kaggle data live and what to attach

Real: `/kaggle/input/datasets/shanmukhadattaboda/facial-dermatology-image-dataset`. Synthetic: `/kaggle/input/datasets/shanmukhadattaboda/facial-dermatology-synthetic-image-dataset`. Use exact mounted structures and frozen test manifests. Original raw collection directory may be `Face_Skin_datset`. The six-class prompt banks live in [prompts](../prompts/) and actual run manifests/weights remain private Kaggle outputs.

For each completed execution, preserve: notebook code version SHA, output ZIP SHA, dataset version, class order, seed, checkpoint SHA, adapter/generator SHA, train configuration, validation-selection method, preprocessing transforms, environment, error logs, run date, and owner-approved aggregate results. **Never fabricate a Kaggle version URL.**

## Archive update (2026-11-04)

The five chat-provided source notebooks have been sanitized (outputs and runtime metadata stripped) and added to [audits/](audits/). This is a **code archival action only**, not five newly completed Kaggle executions. Only the overnight four-work suite has a user-supplied executed notebook and corresponding full results ZIP; all other audit notebooks are CODE ONLY pending actual user execution evidence.
