# 06 — Cross-domain evaluation: evidence

[Results index](../README.md) · [Source notebooks](../../notebooks/06_Cross_Domain_Evaluation/README.md)

## Original benchmark subpage

Open [benchmark/README.md](benchmark/README.md) for the complete file inventory. The preserved tables contain 36 model/regime/domain evaluations and 216 per-class rows; the historical reproduction table contains 18 real-test comparisons.

| File | Use |
| --- | --- |
| [metrics_36_evaluations.csv](benchmark/metrics_36_evaluations.csv) | Exact aggregate metric values. |
| [per_class_metrics.csv](benchmark/per_class_metrics.csv) | Class-level results. |
| [real_test_reproduction_check.csv](benchmark/real_test_reproduction_check.csv) | Historical reproduction discrepancies. |
| [FINAL_CROSS_DOMAIN_AUDIT.md](benchmark/FINAL_CROSS_DOMAIN_AUDIT.md) | Reported-metric audit. |

For later validation of prediction exports and statistics, navigate to [P00](../08_Research_Extensions/P00_Preflight/README.md) and [P04](../08_Research_Extensions/P04_Statistics/README.md). Distinguish original reported values from later recomputation. Do not reconstruct private predictions, training histories or confusion matrices from aggregate macro-F1.
