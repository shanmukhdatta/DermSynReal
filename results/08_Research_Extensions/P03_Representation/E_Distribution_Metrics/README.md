# P03-E — Distribution metrics

[P03 index](../README.md) · [Source notebook](../../../../notebooks/08_Research_Extensions/03_Representation_Quality.ipynb)

## Available files

| File | Contents |
| --- | --- |
| [independent_dino_quality_class_summary.csv](independent_dino_quality_class_summary.csv) | Six class-level mean feature-space distribution metrics. |
| [independent_dino_quality_matched_repeats.csv](independent_dino_quality_matched_repeats.csv) | 18 matched-repeat rows across six classes. |

## Recorded method, evidence and limitations

Recovered from the original interrupted P03 run; no new feature extraction or training. The two CSV files are transcriptions of the supplied Kaggle aggregate tables, not authenticated original file bytes. The recovery audit passed artifact structure/count/mean checks, and the transcription was independently checked for 18 repeated rows, six class summaries, three repeats per class, matching sample counts and all 30 summary means. The original producer artifact checksum manifest is unavailable. See [recovery provenance](../A_Recovery/).

Metrics are computed in DINOv2 feature space, not Inception FID/KID. Vitiligo has the highest density (0.333630) and coverage (0.349630) and lowest kernel feature distance (3.872672); Skin cancer has the lowest density (0.017778) and coverage (0.048889). Acne has the lowest Frechet feature distance (1080.300538) but largest kernel feature distance (14.070964). Fungal infection has the highest Frechet feature distance (1941.151567) and smallest matched sample size (87 per domain), limiting cross-class comparisons. Three repeats do not constitute independent external validation. Results are representation-level evidence, not clinical validity.

[Original implementation](../../../../notebooks/08_Research_Extensions/03_Representation_Quality.ipynb)
