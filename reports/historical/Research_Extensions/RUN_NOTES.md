# Reproduction and scope notes (v2)

The archived notebooks are the original unexecuted templates. The aggregate ZIPs are actual Kaggle outputs. This document records the scope and known configuration, not a claim that the archived template bytes include every interactive Kaggle configuration cell.

## Inputs and execution

- P00: two processed dataset inputs and six original EVALUATION_ONLY ZIP outputs; CPU, offline. All 18 checkpoint artifacts and original evaluations passed the reported checks.
- P01: both processed datasets and the original DINOv2/ConvNeXt V2 training artifacts for real-only, synthetic-only and mixed. GPU, internet available for dependencies. Use real manifest, original weights, batch size 16, 5,000 bootstraps, validation/test/mixed-train feature exports, and DINOv2 real-only synthetic-train recognizability export. Original source IDs unavailable. Do not claim P01 covers the remaining four architectures.
- P02: both datasets, both manifests and all six evaluation ZIPs. Pixel probes executed on CPU; independent feature probes require a verified P03 bank (and optionally an independent approved PanDerm bank).
- P03: the independent DINO encoder uses both datasets; same-input CKA/alignment and mixed-training probes additionally require P01 private banks. No P03 result archive has been received. Do not enter metrics until verified.
- P04/P05: both datasets, six evaluation ZIPs, private P01 validation exports plus original checksum sidecar. No GPU needed for the core analysis. P04 used 5,000 bootstrap resamples; reviewed ITA was disabled. P05 uses fixed equal-weight ensembles and available validation-only fitting. PanDerm validation/train probabilities, P03 bank, external cohort and reviewed clinician ratings were not available.

## Kaggle configuration notes

After the original config cell, before the shared engine, set the paths and explicit evaluation sources. Example for P04/P05, adapted to the mounted input structure:

```python
from pathlib import Path
import pandas as pd, zipfile
BASE = "/kaggle/input/datasets/shanmukhadattaboda"
REAL_ROOT = f"{BASE}/facial-dermatology-image-dataset"
SYN_ROOT = f"{BASE}/facial-dermatology-synthetic-image-dataset"
REAL_MANIFEST = f"{REAL_ROOT}/reports/10_frozen_real_split_manifest.csv"
SYN_MANIFEST = "/kaggle/working/synthetic_group_manifest.csv"
pd.read_csv(f"{SYN_ROOT}/reports/image_manifest.csv", dtype=str).rename(
    columns={"class":"class_name","image":"relative_path",
             "prompt_group_id":"prompt_family_id"}
).to_csv(SYN_MANIFEST,index=False)
models = ["resnet50","efficientnet_b0","convnextv2_tiny",
          "dinov2_vitb14","vmamba_tiny_s2l5","panderm_base"]
EVAL_SOURCES = {}
for model in models:
    hits = list(Path("/kaggle/input").rglob(f"DermSynReal_{model}_EVALUATION_ONLY.zip"))
    assert len(hits) == 1, (model, hits)
    EVAL_SOURCES[model] = str(hits[0])
p1 = list(Path("/kaggle/input").rglob("DERMSYNREAL_EXTENSIONS_V2_01_PRIVATE.zip"))
assert len(p1) == 1, p1
cache = Path("/kaggle/working/p01_cache")
with zipfile.ZipFile(p1[0]) as z:
    for n in z.namelist():
        if n.endswith(("artifact_hashes.json","_val_predictions.csv","_train_predictions.csv")):
            z.extract(n,cache)
VALIDATION_FILES = {}
for p in cache.rglob("*__*_predictions.csv"):
    model, regime, ds = p.stem.removesuffix("_predictions").split("__")
    domain, split = ds.rsplit("_",1)
    VALIDATION_FILES[f"{model}/{regime}/{domain}/{split}"] = str(p)
BOOTSTRAPS = 5000
RUN_ITA_PROXY = False
RUN_CURATED_SCORING = True
EXTERNAL_MANIFEST = ""
```

The successful P04 configuration explicitly resolved six evaluation ZIPs. The failed first P04 run discovered duplicate candidate sources; its outputs are not used. P01 exports enable validation analysis of two models only. For all other knobs and private bank schemas consult the original notebooks and START_HERE. Keep private exports private and use new output directories for any follow-up. The frozen splits, original class labels, and checkpoint hashes must remain unchanged.
