# P03-F — Nearest neighbors

[P03 index](../README.md) · [Source notebook](../../../../notebooks/08_Research_Extensions/P03_F_Nearest_Neighbors.ipynb)

## Available files

| File | Contents |
| --- | --- |
| [artifact_hashes.json](artifact_hashes.json) | Checksum manifest for the scope of the committed or original producer files; see provenance note. |
| [execution.json](execution.json) | Recorded execution method, status, runtime and package metadata. |
| [independent_dino_nearest_neighbor_summary.csv](independent_dino_nearest_neighbor_summary.csv) | Class-matched real-train versus real-test similarities and exploratory NNDR. |
| [input_provenance.json](input_provenance.json) | Recovered bank hash, cohort and encoder provenance. |
| [nearest_neighbor_metadata.json](nearest_neighbor_metadata.json) | P03-F nearest-neighbor protocol and scope. |

## Recorded method, evidence and limitations

**Status:** executed according to the supplied Kaggle aggregate archive; original aggregate file bytes verified. The source notebook is the supplied runnable implementation, not an authenticated executed notebook with cell outputs.

[Notebook](../../../../notebooks/08_Research_Extensions/P03_F_Nearest_Neighbors.ipynb)

## Protocol

Uses the same recovery-audited independent DINOv2 ViT-B/14 bank (18,765 × 768) as B/C/D. For each class, all 225 frozen synthetic test embeddings were queried against equal-sized, without-replacement real train and real test reference sets (seed 42). Exact cosine nearest neighbors were computed. The full real training class also provides the exploratory nearest-to-second-nearest distance ratio (NNDR). This is a single matched draw, not a statistical hypothesis test.

## Results

| Class | Reference n per split | Synthetic queries | Mean train similarity | Mean test similarity | Train − test |
|---|---:|---:|---:|---:|---:|
| Acne | 216 | 225 | 0.75887 | 0.76268 | -0.00381 |
| Fungal_infection | 87 | 225 | 0.51714 | 0.51030 | +0.00684 |
| Hyper_Pigmentation | 148 | 225 | 0.60126 | 0.58369 | +0.01757 |
| Normal_Skin | 429 | 225 | 0.53876 | 0.52476 | +0.01399 |
| Skin_cancer | 232 | 225 | 0.53315 | 0.55042 | -0.01727 |
| Vitiligo | 345 | 225 | 0.54503 | 0.54460 | +0.00044 |

The equally weighted class mean (also query-weighted since all six classes have 225 queries) is +0.0029596; the mean train and test similarities are 0.5823687 and 0.5794091. There is little average preference for matched training references in this single draw; the sign varies by class. This does not establish absence of memorization, patient independence, membership or privacy.

## Evidence and provenance

- [Original summary CSV](independent_dino_nearest_neighbor_summary.csv)
- [Analysis metadata](nearest_neighbor_metadata.json)
- [Input provenance](input_provenance.json)
- [Execution metadata](execution.json): reported 2.9 s, Python 3.13.18.
- [Original artifact hashes](artifact_hashes.json): all four listed SHA-256 values verified against the supplied ZIP; all five members preserved byte-for-byte.
- Supplied source notebook SHA-256: `269e9bbbafb41521a1dbae8cdcb125451e9d92cba24727e13015495bd798cd70`.
- Bank hash matches the recovery-audited B/C/D bank; the historical producer hash remains unavailable. The private bank was not independently rerun during this archive review. No image paths, row-level matches, images or embeddings are published.
