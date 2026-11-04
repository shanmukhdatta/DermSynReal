# DermSynReal paper-facing results guide

This directory contains the empirical basis for **DermSynReal**, a six-model cross-domain study. All 36 `(architecture, training regime, test domain)` records exist and passed reported-metric structural/arithmetic checks. This is *not* a fresh independent GPU rerun or a clinical accuracy validation.

## Study grid

| Architecture | Real-only→Real | Real-only→Synthetic | Synthetic-only→Real | Synthetic-only→Synthetic | Mixed→Real | Mixed→Synthetic |
|---|---:|---:|---:|---:|---:|---:|
| PanDerm Base | 0.9851 | 0.5791 | 0.7181 | 0.9742 | 0.9728 | 0.9712 |
| DINOv2 ViT-B/14 | 0.9791 | 0.5952 | 0.7084 | 0.9606 | 0.9785 | 0.9673 |
| VMamba Tiny S2L5 | 0.9594 | 0.6156 | 0.6730 | 0.9519 | 0.9604 | 0.9563 |
| ConvNeXt V2 Tiny | 0.9593 | 0.5022 | 0.6782 | 0.9470 | 0.9522 | 0.9334 |
| ResNet-50 | 0.9551 | 0.5575 | 0.6765 | 0.9266 | 0.9522 | 0.9379 |
| EfficientNet-B0 | 0.9403 | 0.5707 | 0.6410 | 0.9070 | 0.9345 | 0.8985 |
| **Descriptive mean** | **0.9630** | **0.5700** | **0.6825** | **0.9445** | **0.9584** | **0.9441** |

Values are rounded for presentation. Use exact `macro_f1` from `metrics_36_evaluations.csv` for plots and any re-analysis.

- Real test: **1,457** images, class support **216 / 87 / 148 / 429 / 232 / 345** in fixed class order (Acne, Fungal infection, Hyperpigmentation, Normal skin, Skin cancer, Vitiligo).
- Synthetic test: **1,350** images, **225 per class**.
- The real test and synthetic test have different class priors. These are independent reported evaluation domains; they are not merged into a single test score.
- Five out of six architecture-specific mixed-trained real-test point estimates are lower than their real-only counterparts; VMamba is slightly higher. **No significance or causal explanation has been established.**

## Evidence files and honest status

| File | Verified property | Unverified property |
|---|---|---|
| `metrics_36_evaluations.csv` | All 36 combinations, aggregate arithmetic | Actual checkpoint or image-level replay |
| `six_model_comparison.csv` | Real/synthetic paired domain display | Repeated training-seed variance |
| `per_class_metrics.csv` | Class-wise P/R/F1/support and macro arithmetic | Expert diagnosis |
| `real_test_reproduction_check.csv` | 12/18 exact aggregate matches; six small differences | Why those discrepancies occurred |
| `full_source_metrics.json` | Original reported extended metrics | Recomputed calibration, ECE, AUROC, Brier from per-image probabilities |
| `FINAL_CROSS_DOMAIN_AUDIT.md` | Numerical and structural assessment | Independent external validation |

## Rebuilding paper graphs

The paper's descriptive mean figure must be derived from the exact 36-row metric CSV. Neither training histories nor a confusion matrix can be reconstructed from aggregate macro-F1. Do **not** draw a fabricated loss curve or a synthetic facial image and caption it as a recorded output. For the next four experiments, see [final manuscript gates](../../../docs/FINAL_MANUSCRIPT_COMPLETION_GATES.md).
