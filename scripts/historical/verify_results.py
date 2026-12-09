#!/usr/bin/env python3
"""DensemVL public aggregate audit (standard library; no model or image downloads).

Usage from repository root:
    python DensemVL/code/verify_results.py

Validates available report identifiers, 36 unique evaluation combinations,
test sample sizes, model/checkpoint/hash consistency, per-class support and
aggregated mean macro-F1. Does NOT verify underlying image bytes, model weights,
clinical labels or significance.
"""
from __future__ import annotations
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPORTS = ROOT / "results" / "06_Cross_Domain_Evaluation" / "benchmark"
CLASSES = ("Acne", "Fungal_infection", "Hyper_Pigmentation", "Normal_Skin", "Skin_cancer", "Vitiligo")
REAL_SUPPORT = (216, 87, 148, 429, 232, 345)
MODES = ("real_only", "synthetic_only", "mixed")
DOMAINS = ("real_test", "synthetic_test")
MODELS = ("resnet50", "convnextv2_tiny", "dinov2_vitb14", "vmamba_tiny_s2l5", "panderm_base", "efficientnet_b0")

def load_csv(filename):
    with (REPORTS / filename).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))

def audit():
    records = load_csv("metrics_36_evaluations.csv")
    assert len(records) == 36, f"Expected 36 evaluation records; got {len(records)}"
    keys = [(r["model"], r["experiment"], r["test_domain"]) for r in records]
    assert len(set(keys)) == 36, "Duplicate model/regime/domain key"
    expected = {(m, e, d) for m in MODELS for e in MODES for d in DOMAINS}
    assert set(keys) == expected, f"Missing/unexpected combinations: {expected ^ set(keys)}"

    checkpoint_shas = defaultdict(set)
    manifest_shas = defaultdict(set)
    values = defaultdict(list)
    for r in records:
        assert int(r["n"]) == (1457 if r["test_domain"] == "real_test" else 1350)
        for column in ("macro_f1", "accuracy", "balanced_accuracy", "weighted_f1"):
            assert 0 <= float(r[column]) <= 1, f"Out-of-range {column}: {r}"
        assert len(r["checkpoint_sha256"]) == 64
        assert len(r["test_manifest_sha256"]) == 64
        checkpoint_shas[r["model"], r["experiment"]].add(r["checkpoint_sha256"])
        manifest_shas[r["test_domain"]].add(r["test_manifest_sha256"])
        values[r["experiment"], r["test_domain"]].append(float(r["macro_f1"]))
    assert len(checkpoint_shas) == 18
    assert all(len(s) == 1 for s in checkpoint_shas.values()), "Checkpoint SHA inconsistent across tests"
    assert all(len(s) == 1 for s in manifest_shas.values()), "Manifest fingerprints differ across models"

    per_class = load_csv("per_class_metrics.csv")
    assert len(per_class) == 36 * 6, f"Expected 216 per-class rows; got {len(per_class)}"
    supports = defaultdict(dict)
    for r in per_class:
        key = (r["model"], r["experiment"], r["test_domain"])
        assert r["class"] in CLASSES
        assert r["class"] not in supports[key]
        assert 0 <= float(r["f1-score"]) <= 1
        supports[key][r["class"]] = int(float(r["support"]))
    assert set(supports) == expected
    for (model, experiment, domain), by_class in supports.items():
        assert tuple(by_class[c] for c in CLASSES) == (
            REAL_SUPPORT if domain == "real_test" else (225,) * 6
        ), f"Bad support for {model}, {experiment}, {domain}"

    print("PASS: 36 unique evaluation records; 18 matched checkpoint SHA; 2 consistent test manifests")
    print("PASS: 216 per-class rows with exact frozen supports")
    for experiment in MODES:
        for domain in DOMAINS:
            v = values[experiment, domain]
            assert len(v) == 6
            print(f"{experiment:15s} {domain:15s} mean_macro_f1={sum(v) / 6:.7f}")
    print("NOTE: Structural/aggregate check only; no clinical or independent GPU validation")

if __name__ == "__main__":
    audit()
