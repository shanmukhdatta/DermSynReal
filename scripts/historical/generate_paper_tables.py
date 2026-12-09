#!/usr/bin/env python3
"""Print a Markdown 36-result matrix and macro-F1 summary from canonical CSV."""
import csv
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[2]
csv_path = root / "results" / "06_Cross_Domain_Evaluation" / "benchmark" / "metrics_36_evaluations.csv"
with csv_path.open(newline="", encoding="utf-8") as handle:
    rows = list(csv.DictReader(handle))
assert len(rows) == 36, "Expected 36 source records"
models = [
    ("panderm_base", "PanDerm Base"),
    ("dinov2_vitb14", "DINOv2 ViT-B/14"),
    ("vmamba_tiny_s2l5", "VMamba Tiny S2L5"),
    ("convnextv2_tiny", "ConvNeXt V2 Tiny"),
    ("resnet50", "ResNet-50"),
    ("efficientnet_b0", "EfficientNet-B0"),
]
keys = [("real_only", "real_test"), ("real_only", "synthetic_test"),
        ("synthetic_only", "real_test"), ("synthetic_only", "synthetic_test"),
        ("mixed", "real_test"), ("mixed", "synthetic_test")]
table = {(r["model"], r["experiment"], r["test_domain"]): float(r["macro_f1"]) for r in rows}
assert len(table) == 36
assert set(table) == {(m, e, d) for m, _ in models for e, d in keys}
print("| Backbone | Real→Real | Real→Synth | Synth→Real | Synth→Synth | Mixed→Real | Mixed→Synth |")
print("|---|---:|---:|---:|---:|---:|---:|")
for model, label in models:
    scores = [table[model, e, d] for e, d in keys]
    print("| " + label + " | " + " | ".join(f"{x:.4f}" for x in scores) + " |")
print("\n| Training | Mean real test macro-F1 | Mean synthetic test macro-F1 |\n|---|---:|---:|")
for regime in ("real_only", "synthetic_only", "mixed"):
    means = []
    for domain in ("real_test", "synthetic_test"):
        means.append(sum(table[m, regime, domain] for m, _ in models) / 6)
    print(f"| {regime} | {means[0]:.7f} | {means[1]:.7f} |")
print("\nSource: 36 reported cross-domain evaluation records; these means do not imply significance.")
