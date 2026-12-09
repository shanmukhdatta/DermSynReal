"""Verify original aggregate payloads against their producer SHA-256 manifests."""
import argparse
import hashlib
import json
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--allow-missing-original-figures", action="store_true",
                    help="Allow only the four original P04 PNGs not transferred to GitHub.")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1] / "results" / "08_Research_Extensions"
allowed = {"risk_coverage_synthetic.png", "risk_coverage_real.png",
           "reported_macro_f1_heatmap.png", "frozen_classifier_recognizability.png"}
manifests = sorted(root.glob("*/artifact_hashes.json"))
if len(manifests) < 5:
    raise SystemExit("Missing original phase manifests")
ok = 0
missing = []
errors = []
for manifest in manifests:
    for name, expected in json.loads(manifest.read_text()).items():
        p = manifest.parent / name
        if not p.is_file():
            if (args.allow_missing_original_figures
                and manifest.parent.name == "P04_Statistics" and name in allowed):
                missing.append(str(p.relative_to(root)))
            else:
                errors.append(f"Missing: {p}")
        elif hashlib.sha256(p.read_bytes()).hexdigest() != expected:
            errors.append(f"Digest mismatch: {p}")
        else:
            ok += 1
print(f"Verified {ok} original payloads; {len(missing)} explicitly absent figures.")
for entry in missing:
    print("Original figure in local backup:", entry)
if errors:
    raise SystemExit("\n".join(errors))
