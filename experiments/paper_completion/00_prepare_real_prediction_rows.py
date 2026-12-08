#!/usr/bin/env python3
"""Prepare private, group-aligned real-test predictions from DermSynReal inference exports.

NO experimental values are generated. This script requires the original six evaluation
archives/folders and Kaggle 069 frozen split manifest; mismatches stop execution.
"""
from __future__ import annotations
import argparse
import hashlib
import io
import json
from math import isfinite
from pathlib import Path
import re
import zipfile
import pandas as pd
from sklearn.metrics import f1_score

LABELS = ["Acne", "Fungal_infection", "Hyper_Pigmentation", "Normal_Skin", "Skin_cancer", "Vitiligo"]
REGIMES = ["real_only", "synthetic_only", "mixed"]
MODELS = ["resnet50", "efficientnet_b0", "convnextv2_tiny", "dinov2_vitb14", "vmamba_tiny_s2l5", "panderm_base"]
REQUIRED_MANIFEST = {"image_id", "group_id", "class", "split"}
PREFIX = re.compile(r"^(\d{6,})_")


def sha256_file(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_export(source: Path, filename: str) -> pd.DataFrame:
    """Read one exact prediction CSV from an original Kaggle evaluation ZIP/folder."""
    if source.is_file() and source.suffix.lower()==".zip":
        with zipfile.ZipFile(source) as z:
            matches=[name for name in z.namelist() if Path(name).name==filename and not name.endswith("/")]
            if len(matches)!=1:
                raise ValueError(f"{source}: expected one {filename}, found {len(matches)}")
            with z.open(matches[0]) as f:
                return pd.read_csv(f, dtype={"relative_path":"string"})
    elif source.is_dir():
        matches=list(source.rglob(filename))
        if len(matches)!=1:
            raise ValueError(f"{source}: expected one {filename}, found {len(matches)}")
        return pd.read_csv(matches[0],dtype={"relative_path":"string"})
    raise FileNotFoundError(f"Expected original ZIP or extracted directory: {source}")


def strict_manifest(path: Path) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(f"Missing original Kaggle 069 frozen manifest: {path}")
    m=pd.read_csv(path,dtype={"image_id":"string","group_id":"string","class":"string","split":"string"})
    if not REQUIRED_MANIFEST.issubset(m.columns):
        raise ValueError(f"Frozen manifest missing {sorted(REQUIRED_MANIFEST-set(m.columns))}")
    m=m.loc[m["split"]=="test",["image_id","group_id","class"]].copy()
    if len(m)!=1457 or m.image_id.isna().any() or m.group_id.isna().any():
        raise ValueError("Frozen real test must contain exactly 1,457 image rows with IDs and groups")
    if not m["class"].isin(LABELS).all() or m.image_id.duplicated().any():
        raise ValueError("Invalid test class or duplicated stable image ID in manifest")
    if not m.image_id.str.fullmatch(r"\d+").all():
        raise ValueError("Kaggle 069 image IDs must be numeric")
    m["image_id"]=m.image_id.map(lambda x:str(int(x)))
    return m.set_index("image_id",verify_integrity=True)


def prepare_one(f: pd.DataFrame, manifest: pd.DataFrame, model: str, regime: str) -> pd.DataFrame:
    required={"relative_path","true_label","pred_label"}
    if not required.issubset(f.columns):
        raise ValueError(f"{model}/{regime}: inference CSV missing {sorted(required-set(f.columns))}")
    if len(f)!=1457:
        raise ValueError(f"{model}/{regime}: expected 1,457 rows, found {len(f)}")
    f=f.copy()
    if f["relative_path"].isna().any():
        raise ValueError("Missing relative_path")
    # Inference exports class/000123_original.jpg; Kaggle 069 ZIP writer encoded
    # the ORIGINAL image_id in this filename. Never match on original basenames alone.
    paths=f.relative_path.astype(str).str.replace("\\", "/",regex=False)
    found=paths.str.split("/").str[-1].str.extract(PREFIX,expand=False)
    if found.isna().any():
        bad=paths[found.isna()].iloc[0]
        raise ValueError(f"{model}/{regime}: cannot recover verified Kaggle 069 ID from {bad!r}")
    f["image_id"]=found.map(lambda x:str(int(x)))
    if f.image_id.duplicated().any() or set(f.image_id)!=set(manifest.index):
        raise ValueError(f"{model}/{regime}: ID-set mismatch against frozen 1,457-row test manifest")
    class_from_path=paths.str.split("/").str[-2].to_numpy()
    expected=manifest.loc[f.image_id]
    if not (class_from_path==expected["class"].to_numpy()).all():
        raise ValueError(f"{model}/{regime}: class subfolder does not match frozen manifest")
    if not (f.true_label.to_numpy()==expected["class"].to_numpy()).all():
        raise ValueError(f"{model}/{regime}: true labels differ from frozen manifest")
    if not f.pred_label.isin(LABELS).all():
        raise ValueError(f"{model}/{regime}: invalid predicted class")
    out=pd.DataFrame({"image_id":f.image_id.values,"group_id":expected.group_id.values,
                      "y_true":f.true_label.values,"model":model,"regime":regime,"y_pred":f.pred_label.values})
    # Optional real probability data are preserved for later ECE/Brier work, but
    # their existence and sum-to-one must be checked before calibration claims.
    cols=[f"prob_{label}" for label in LABELS]
    present=[col for col in cols if col in f.columns]
    if present and len(present)!=len(cols):
        raise ValueError(f"{model}/{regime}: Incomplete class probability columns: "
                         f"found {present}, missing {sorted(set(cols)-set(present))}")
    if len(present)==len(cols):
        probabilities=f[cols].apply(pd.to_numeric,errors="raise")
        if probabilities.isna().any().any() or (probabilities<0).any().any() or (probabilities>1).any().any():
            raise ValueError("Invalid class probability values")
        if not ((probabilities.sum(axis=1)-1).abs()<1e-3).all():
            raise ValueError("Class probabilities do not sum to one")
        for col in cols:
            out[col]=probabilities[col].to_numpy()
    return out


def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("--frozen-real-manifest",required=True,type=Path,
                   help="Original 10_frozen_real_split_manifest.csv from Kaggle 069, never a new split")
    a.add_argument("--eval",action="append",required=True,metavar="MODEL=PATH",
                   help="Repeat exactly six times using model key=original Kaggle evaluation ZIP/directory")
    a.add_argument("--metrics-csv",type=Path,required=True,help="Existing committed metrics_36_evaluations.csv")
    a.add_argument("--output-private",type=Path,required=True,help="Private directory, not GitHub")
    args=a.parse_args()
    sources={}
    for entry in args.eval:
        if "=" not in entry: a.error(f"--eval must be model=path: {entry}")
        model,path=entry.split("=",1)
        if model in sources: a.error(f"Duplicate model {model}")
        sources[model]=Path(path)
    if set(sources)!=set(MODELS):
        a.error(f"Provide all six models. Missing: {sorted(set(MODELS)-set(sources))}; unknown: {sorted(set(sources)-set(MODELS))}")
    m=strict_manifest(args.frozen_real_manifest)
    if not args.metrics_csv.is_file(): raise FileNotFoundError(args.metrics_csv)
    ref=pd.read_csv(args.metrics_csv)
    required_ref={"model","experiment","test_domain","macro_f1","n"}
    if not required_ref.issubset(ref.columns):
        raise ValueError(f"Reference metrics missing {sorted(required_ref-set(ref.columns))}")
    expected_keys={(model,regime,domain) for model in MODELS
                   for regime in REGIMES for domain in ("real_test","synthetic_test")}
    seen_keys=set(ref[["model","experiment","test_domain"]].itertuples(index=False,name=None))
    if (len(ref)!=36 or len(seen_keys)!=36 or seen_keys!=expected_keys):
        raise ValueError("Reference metrics must contain exactly the complete 36-row evaluation grid")
    if (not ref.loc[ref.test_domain=="real_test","n"].eq(1457).all()
        or not ref.loc[ref.test_domain=="synthetic_test","n"].eq(1350).all()):
        raise ValueError("Reference metrics have unexpected fixed test-domain supports")
    all_frames=[]; checks=[]
    for model in MODELS:
        for regime in REGIMES:
            raw=read_export(sources[model],f"{regime}__real_test_predictions.csv")
            out=prepare_one(raw,m,model,regime)
            actual=f1_score(out.y_true,out.y_pred,labels=LABELS,average="macro",zero_division=0)
            matches=ref.loc[(ref.model==model)&(ref.experiment==regime)&(ref.test_domain=="real_test")]
            if len(matches)!=1: raise ValueError(f"Missing reference metric {model}/{regime}")
            expected=float(matches.macro_f1.iloc[0])
            if not isfinite(expected) or not 0<=expected<=1:
                raise ValueError(f"{model}/{regime}: reference macro-F1 is not a finite score in [0,1]")
            delta=actual-expected
            checks.append({"model":model,"regime":regime,"observed_f1":actual,"reference_f1":expected,"difference":delta})
            if abs(delta)>1e-6:
                raise ValueError(f"{model}/{regime}: per-image macro-F1 ({actual:.9f}) does NOT reproduce published aggregate ({expected:.9f}); reconcile original ZIP/checkpoint first")
            all_frames.append(out)
    data=pd.concat(all_frames,ignore_index=True)
    if len(data)!=1457*18 or not data.groupby(["model","regime"]).image_id.nunique().eq(1457).all():
        raise AssertionError("Incomplete paired prediction matrix")
    if data.groupby("image_id").group_id.nunique().max()!=1 or data.groupby("image_id").y_true.nunique().max()!=1:
        raise AssertionError("Inconsistent group or true label across experiments")
    args.output_private.mkdir(parents=True,exist_ok=True)
    target=args.output_private/"real_predictions_long.csv"
    review=args.output_private/"INTEGRITY_CHECKS.json"
    if target.exists() or review.exists():
        raise FileExistsError(f"Refusing to overwrite existing private evidence in: {args.output_private}")
    data.to_csv(target,index=False)
    review.write_text(json.dumps({"status":"PASS","rows":len(data),"manifest_sha256":sha256_file(args.frozen_real_manifest),
      "metrics_sha256":sha256_file(args.metrics_csv),"original_eval_zip_or_dir":{k:str(v) for k,v in sources.items()},
      "original_eval_zip_sha256":{k:sha256_file(v) if v.is_file() and v.suffix.lower()==".zip" else None
                                   for k,v in sources.items()},
      "prediction_sha256":sha256_file(target),"checks":checks},indent=2))
    print(f"PASS: {len(data)} real-test prediction rows from six original inference exports. PRIVATE output: {target}")
    print("Next: run 12_Paired_Cluster_Bootstrap_NOT_RUN.ipynb with PREDICTIONS set to this verified file.")

if __name__=="__main__": main()