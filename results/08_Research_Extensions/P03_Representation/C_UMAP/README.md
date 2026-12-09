# P03-C — UMAP

[P03 index](../README.md) · [Source notebook](../../../../notebooks/08_Research_Extensions/P03_C_UMAP.ipynb)

## Available files

| File | Contents |
| --- | --- |
| [artifact_hashes.json](artifact_hashes.json) | Checksum manifest for the scope of the committed or original producer files; see provenance note. |
| [execution.json](execution.json) | Recorded execution method, status, runtime and package metadata. |
| [independent_dino_umap_metadata.json](independent_dino_umap_metadata.json) | Joint UMAP projection parameters and counts. |
| [input_provenance.json](input_provenance.json) | Recovered bank hash, cohort and encoder provenance. |
| [producer_artifact_hashes.json](producer_artifact_hashes.json) | Preserved complete producer checksum manifest, including original figures that may not be committed. |

## Recorded method, evidence and limitations

Executed in 82.4 seconds on the recovered DINOv2 bank. A single joint UMAP projection of 2,807 frozen test images (1,457 real, 1,350 synthetic), after PCA to 50 components (68.82% explained variance), uses 30 neighbors, min_dist 0.15 and seed 42.

The source ZIP's four artifact hashes were independently checked. The original notebook source and three text results are preserved byte-for-byte; `producer_artifact_hashes.json` preserves the complete original manifest. The original PNG is verified in the supplied ZIP but is not yet committed; `artifact_hashes.json` covers published result files only. No row-level data or embeddings are published.

Qualitative visual review: substantial real/synthetic separation, especially Normal Skin and Skin cancer; partial overlap in Acne, Hyper Pigmentation and Vitiligo. This supports but does not independently prove the domain gap measured by the source probe. The visualization is not a statistical or clinical test. Historical producer bank hash unavailable; recovery SHA-256 and cohort verified.

[Notebook](../../../../notebooks/08_Research_Extensions/P03_C_UMAP.ipynb)
