# P03-D — t-SNE

[P03 index](../README.md) · [Source notebook](../../../../notebooks/08_Research_Extensions/P03_D_tSNE.ipynb)

## Available files

| File | Contents |
| --- | --- |
| [artifact_hashes.json](artifact_hashes.json) | Checksum manifest for the scope of the committed or original producer files; see provenance note. |
| [execution.json](execution.json) | Recorded execution method, status, runtime and package metadata. |
| [independent_dino_tsne_metadata.json](independent_dino_tsne_metadata.json) | Joint t-SNE projection parameters and counts. |
| [input_provenance.json](input_provenance.json) | Recovered bank hash, cohort and encoder provenance. |
| [producer_artifact_hashes.json](producer_artifact_hashes.json) | Preserved complete producer checksum manifest, including original figures that may not be committed. |

## Recorded method, evidence and limitations

Executed in 18.2 seconds. One joint t-SNE projection of all 2,807 frozen test embeddings (1,457 real and 1,350 synthetic), PCA 50 components, perplexity 30, seed 42. Qualitative visualization of domain separation, not a statistical test. It is consistent with the independent source probe but does not establish clinical validity.

All four producer artifact hashes match the supplied aggregate ZIP. Exact notebook and text artifacts retained; the original PNG is pending transfer. `producer_artifact_hashes.json` preserves the complete original manifest; `artifact_hashes.json` covers committed result artifacts only. Historical bank producer hash unavailable; recovery hash and cohort verified. No private row-level data published.

[Notebook](../../../../notebooks/08_Research_Extensions/P03_D_tSNE.ipynb)
