# P03-B — independent source classifier

Completed in 5.5 seconds. Frozen DINOv2 ViT-B/14 embeddings; train-only StandardScaler and LogisticRegression (C=1, max_iter=1000); class-matched domains, 3,600 training and 2,252 test images. Test accuracy 98.6234%, AUROC 0.9984683, macro F1 98.6234%. Strong linear real/synthetic domain separability; not a measure of clinical validity or downstream disease classification accuracy.

Real visual groups and recorded class-specific synthetic prompt groups passed non-crossing split checks; patient independence and prompt-family semantics are not independently established. Historical embedding producer hash unavailable; audit hash pinned.

All seven producer artifact hashes match the supplied aggregate ZIP. Exact notebook and aggregate text bytes retained; two PNGs are pending transfer. The complete original checksum manifest is `producer_artifact_hashes.json`; `artifact_hashes.json` covers only the committed result artifacts. No private images, embeddings, predictions or manifests published.

[Notebook](../../../../notebooks/08_Research_Extensions/P03_B_Source_Classifier_Fixed.ipynb)
