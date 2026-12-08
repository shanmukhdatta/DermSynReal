"""Offline contract tests for the paper-completion prediction adapter.

All rows, labels, groups, probabilities and ZIP archives are synthetic fixtures.
No clinical images, checkpoints, or original prediction exports are required.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ADAPTER_PATH = ROOT / "experiments/paper_completion/00_prepare_real_prediction_rows.py"
spec = importlib.util.spec_from_file_location("paper_prediction_adapter", ADAPTER_PATH)
assert spec and spec.loader
adapter = importlib.util.module_from_spec(spec)
spec.loader.exec_module(adapter)


class PredictionAdapterTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        supports = [216, 87, 148, 429, 232, 345]
        self.labels = [name for name, count in zip(adapter.LABELS, supports)
                       for _ in range(count)]
        assert len(self.labels) == 1457
        self.manifest = pd.DataFrame([
            {"image_id": str(i), "group_id": f"group_{i // 3}",
             "class": label, "split": "test"}
            for i, label in enumerate(self.labels, 1)
        ])
        self.predictions = pd.DataFrame([
            {"relative_path": f"{label}/{i:06d}_synthetic_fixture_{i}.jpg",
             "true_label": label, "pred_label": label}
            for i, label in enumerate(self.labels, 1)
        ])
        self.manifest_path = self.root / "frozen.csv"
        self.manifest.to_csv(self.manifest_path, index=False)

    def test_complete_alignment_and_real_class_supports(self):
        indexed = adapter.strict_manifest(self.manifest_path)
        result = adapter.prepare_one(self.predictions, indexed, "resnet50", "real_only")
        self.assertEqual(len(result), 1457)
        self.assertEqual(result.image_id.nunique(), 1457)
        self.assertEqual(result.y_true.value_counts().reindex(adapter.LABELS).tolist(),
                         [216, 87, 148, 429, 232, 345])
        self.assertEqual(result.group_id.iloc[0], result.group_id.iloc[1])

    def test_manifest_rejects_duplicate_and_missing_groups(self):
        bad = self.manifest.copy()
        bad.loc[1, "image_id"] = bad.loc[0, "image_id"]
        bad.to_csv(self.manifest_path, index=False)
        with self.assertRaises(ValueError):
            adapter.strict_manifest(self.manifest_path)
        bad = self.manifest.copy()
        bad.loc[1, "group_id"] = None
        bad.to_csv(self.manifest_path, index=False)
        with self.assertRaises(ValueError):
            adapter.strict_manifest(self.manifest_path)

    def test_wrong_id_and_changed_true_label_are_rejected(self):
        m = adapter.strict_manifest(self.manifest_path)
        bad = self.predictions.copy()
        bad.loc[0, "relative_path"] = bad.loc[1, "relative_path"]
        with self.assertRaisesRegex(ValueError, "ID-set|duplicated"):
            adapter.prepare_one(bad, m, "resnet50", "mixed")
        bad = self.predictions.copy()
        bad.loc[0, "true_label"] = "Vitiligo"
        with self.assertRaisesRegex(ValueError, "true labels"):
            adapter.prepare_one(bad, m, "resnet50", "mixed")

    def test_incomplete_or_invalid_probabilities_fail_closed(self):
        m = adapter.strict_manifest(self.manifest_path)
        bad = self.predictions.copy()
        bad[f"prob_{adapter.LABELS[0]}"] = 1.0
        with self.assertRaisesRegex(ValueError, "Incomplete class probability"):
            adapter.prepare_one(bad, m, "resnet50", "mixed")
        bad = self.predictions.copy()
        for label in adapter.LABELS:
            bad[f"prob_{label}"] = (bad.true_label == label).astype(float)
        bad.loc[0, f"prob_{adapter.LABELS[0]}"] = -0.2
        with self.assertRaises(ValueError):
            adapter.prepare_one(bad, m, "resnet50", "mixed")

    def make_sources(self):
        result = {}
        payload = self.predictions.to_csv(index=False)
        for model in adapter.MODELS:
            path = self.root / f"{model}.zip"
            with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as z:
                for regime in adapter.REGIMES:
                    z.writestr(f"output/{regime}__real_test_predictions.csv", payload)
            result[model] = path
        metrics = pd.DataFrame([
            {"model": model, "experiment": regime, "test_domain": domain,
             "n": 1457 if domain == "real_test" else 1350, "macro_f1": 1.0}
            for model in adapter.MODELS for regime in adapter.REGIMES
            for domain in ("real_test", "synthetic_test")
        ])
        metrics_path = self.root / "metrics_36_evaluations.csv"
        metrics.to_csv(metrics_path, index=False)
        return result, metrics_path

    def run_adapter(self, sources, metrics_path):
        output = self.root / "private"
        args = ["prediction-adapter.py", "--frozen-real-manifest", str(self.manifest_path),
                "--metrics-csv", str(metrics_path), "--output-private", str(output)]
        for model, path in sources.items():
            args.extend(["--eval", f"{model}={path}"])
        with patch.object(sys, "argv", args):
            adapter.main()
        return output

    def test_full_eighteen_checkpoint_contract_and_integrity_record(self):
        sources, metrics = self.make_sources()
        output = self.run_adapter(sources, metrics)
        rows = pd.read_csv(output / "real_predictions_long.csv")
        self.assertEqual(len(rows), 1457 * 18)
        self.assertEqual(len(rows.groupby(["model", "regime"])), 18)
        integrity = json.loads((output / "INTEGRITY_CHECKS.json").read_text())
        self.assertEqual(integrity["status"], "PASS")
        self.assertEqual(len(integrity["checks"]), 18)
        self.assertEqual(set(integrity["original_eval_zip_sha256"]), set(adapter.MODELS))
        with self.assertRaises(FileExistsError):
            self.run_adapter(sources, metrics)

    def test_nonfinite_published_f1_rejected_before_writing_private_data(self):
        sources, metrics_path = self.make_sources()
        metrics = pd.read_csv(metrics_path)
        metrics.loc[0, "macro_f1"] = float("nan")
        metrics.to_csv(metrics_path, index=False)
        with self.assertRaises(ValueError):
            self.run_adapter(sources, metrics_path)
        self.assertFalse((self.root / "private/real_predictions_long.csv").exists())

    def test_duplicate_original_prediction_export_rejected(self):
        archive = self.root / "duplicate.zip"
        with zipfile.ZipFile(archive, "w") as z:
            z.writestr("a/mixed__real_test_predictions.csv", "relative_path,true_label,pred_label\n")
            z.writestr("b/mixed__real_test_predictions.csv", "relative_path,true_label,pred_label\n")
        with self.assertRaisesRegex(ValueError, "expected one"):
            adapter.read_export(archive, "mixed__real_test_predictions.csv")


if __name__ == "__main__":
    unittest.main()
