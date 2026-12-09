# P03-B — Independent source classifier

[P03 index](../README.md) · [Source notebook](../../../../notebooks/08_Research_Extensions/P03_B_Source_Classifier_Fixed.ipynb)

## Available files

| File | Contents |
| --- | --- |
| [artifact_hashes.json](artifact_hashes.json) | Checksum manifest for the scope of the committed or original producer files; see provenance note. |
| [execution.json](execution.json) | Recorded execution method, status, runtime and package metadata. |
| [independent_dino_source_probe.csv](independent_dino_source_probe.csv) | Overall and classwise real/synthetic probe scores. |
| [input_provenance.json](input_provenance.json) | Recovered bank hash, cohort and encoder provenance. |
| [producer_artifact_hashes.json](producer_artifact_hashes.json) | Preserved complete producer checksum manifest, including original figures that may not be committed. |
| [source_probe_metadata.json](source_probe_metadata.json) | Matching, preprocessing/model, group verification and method metadata. |
| [source_probe_sample_counts.csv](source_probe_sample_counts.csv) | Source probe cohort counts. |

## Recorded method, evidence and limitations

Completed in 5.5 seconds. Frozen DINOv2 ViT-B/14 embeddings; train-only StandardScaler and LogisticRegression (C=1, max_iter=1000); class-matched domains, 3,600 training and 2,252 test images. Test accuracy 98.6234%, AUROC 0.9984683, macro F1 98.6234%. Strong linear real/synthetic domain separability; not a measure of clinical validity or downstream disease classification accuracy.

Real visual groups and recorded class-specific synthetic prompt groups passed non-crossing split checks; patient independence and prompt-family semantics are not independently established. Historical embedding producer hash unavailable; audit hash pinned.

All seven producer artifact hashes match the supplied aggregate ZIP. Exact notebook and aggregate text bytes retained; two PNGs are pending transfer. The complete original checksum manifest is `producer_artifact_hashes.json`; `artifact_hashes.json` covers only the committed result artifacts. No private images, embeddings, predictions or manifests published.

[Notebook](../../../../notebooks/08_Research_Extensions/P03_B_Source_Classifier_Fixed.ipynb)
