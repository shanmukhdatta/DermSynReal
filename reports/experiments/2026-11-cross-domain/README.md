# Six-model cross-domain evaluation — November 2026

This folder contains **aggregate, reported evaluation evidence** for six architectures × three training regimes × two test domains = **36 unique evaluations**.

| File | Contents |
|---|---|
| `metrics_36_evaluations.csv` | 36 reported metric rows, including loss/accuracy/macro-F1/balanced accuracy and manifest/checkpoint digests |
| `six_model_comparison.csv` | 18 model/configuration rows with real and synthetic macro-F1 side by side |
| `per_class_metrics.csv` | Class-wise support, precision, recall and F1 |
| `real_test_reproduction_check.csv` | Earlier versus repeated real-test metrics; 12/18 exact, six small differences |
| `full_source_metrics.json` | Complete original per-class metrics, including calibration values as reported |
| `FINAL_CROSS_DOMAIN_AUDIT.md` | Verification rules, descriptive findings, limits and next audit agenda |

**Verification:** arithmetic and consistency from uploaded metrics, **not** independent re-inference, image SHA verification, patient-level split audit, clinical adjudication or independent-source evaluation. Do not use the phrase "clinically verified" to describe this dataset or these results.

The per-image prediction files and full checkpoint weights were not included in the uploaded aggregate evidence and must be retained in the original Kaggle run artifacts for further audits.

**Fixed test counts:** real 1,457, synthetic 1,350. **Source-domain gap:** real-only and synthetic-only models perform better on their own domains. Do not claim generative shortcut causation until the two planned confounding/source-classifier audits are completed.

Follow [notebook inference index](../../../notebooks/Inference/README.md) and [research status](../../../docs/RESEARCH_STATUS_2026-11.md).
