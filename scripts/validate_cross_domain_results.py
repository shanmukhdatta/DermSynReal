#!/usr/bin/env python3
"""Offline verification of reported six-model cross-domain metric JSON (not raw images)."""
from __future__ import annotations
import argparse
import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

EXPECTED_MODELS = {
    "resnet50", "convnextv2_tiny", "dinov2_vitb14",
    "vmamba_tiny_s2l5", "panderm_base", "efficientnet_b0",
}
EXPERIMENTS = {"real_only", "synthetic_only", "mixed"}
DOMAINS = {"real_test", "synthetic_test"}
CLASSES = [
    "Acne", "Fungal_infection", "Hyper_Pigmentation",
    "Normal_Skin", "Skin_cancer", "Vitiligo",
]
REAL_COUNTS = [216, 87, 148, 429, 232, 345]
SYN_COUNTS = [225] * 6
N = {"real_test": 1457, "synthetic_test": 1350}
EPS = 1e-9

def close(a, b, name):
    if not math.isclose(float(a), float(b), abs_tol=EPS, rel_tol=EPS):
        raise AssertionError(f"{name}: {a} != {b}")

def run(directory: Path) -> None:
    raw = json.loads((directory / "full_source_metrics.json").read_text(encoding="utf-8"))
    csv_rows = list(csv.DictReader((directory / "metrics_36_evaluations.csv").open(newline="", encoding="utf-8")))
    assert len(raw) == len(csv_rows) == 36, "36 evaluations required"
    csv_map = {(r["model"], r["experiment"], r["test_domain"]): r for r in csv_rows}
    assert len(csv_map) == 36, "Duplicate entries in metrics CSV"
    expected = {(m, e, d) for m in EXPECTED_MODELS for e in EXPERIMENTS for d in DOMAINS}
    actual = {(r["model"], r["experiment"], r["test_domain"]) for r in raw}
    assert actual == expected, f"missing={expected-actual}; extra={actual-expected}"
    manifest_hashes: dict[str, set[str]] = defaultdict(set)
    checksums: dict[tuple[str,str], set[str]] = defaultdict(set)
    for r in raw:
        model, experiment, domain = (r[k] for k in ("model", "experiment", "test_domain"))
        key = (model, experiment, domain)
        assert int(r["n"]) == N[domain]
        report = r["per_class_report"]
        supports = [int(report[c]["support"]) for c in CLASSES]
        assert supports == (REAL_COUNTS if domain == "real_test" else SYN_COUNTS), key
        f1s = []
        recalls = []
        correct = 0.
        for c in CLASSES:
            q = report[c]
            p, rc, f1 = (float(q[k]) for k in ("precision", "recall", "f1-score"))
            expected_f1 = 2 * p * rc / (p + rc) if p + rc else 0.
            close(f1, expected_f1, f"{key}/{c}/f1")
            f1s.append(f1); recalls.append(rc)
            correct += rc * q["support"]
        close(sum(f1s) / 6, r["macro_f1"], f"{key}/macro-f1")
        close(sum(recalls) / 6, r["balanced_accuracy"], f"{key}/balanced-accuracy")
        close(correct / r["n"], r["accuracy"], f"{key}/accuracy")
        for metric in ("macro_f1", "accuracy", "balanced_accuracy", "weighted_f1"):
            close(r[metric], csv_map[key][metric], f"{key}/CSV-{metric}")
        manifest_hashes[domain].add(r["test_manifest_sha256"])
        checksums[(model, experiment)].add(r["checkpoint_sha256"])
    assert all(len(v) == 1 for v in manifest_hashes.values()), "Inconsistent domain manifests"
    assert all(len(v) == 1 for v in checksums.values()), "Checkpoint changes across test domains"
    print("PASS: 36 records; six architectures; 18 fixed checkpoints; two consistent test manifests.")
    print("NOTE: Verifies reported metrics ONLY, not source images, patient independence or GPU reproducibility.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", type=Path,
                        default=Path(__file__).resolve().parents[1] / "results/06_Cross_Domain_Evaluation/benchmark")
    run(parser.parse_args().results)
