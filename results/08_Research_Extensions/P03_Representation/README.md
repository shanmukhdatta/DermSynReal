# P03 — Representation quality

[Extension index](../README.md) · [Original source notebook](../../../notebooks/08_Research_Extensions/03_Representation_Quality.ipynb) · [Recovery audit notebook](../../../notebooks/08_Research_Extensions/P03_00_Previous_Run_Audit.ipynb)

## Subpages

| Part | Source | Evidence page |
| --- | --- | --- |
| P03-A — Recovery | [Notebook](../../../notebooks/08_Research_Extensions/P03_00_Previous_Run_Audit.ipynb) | [Results](A_Recovery/README.md) |
| P03-B — Independent source classifier | [Notebook](../../../notebooks/08_Research_Extensions/P03_B_Source_Classifier_Fixed.ipynb) | [Results](B_Source_Classifier/README.md) |
| P03-C — UMAP | [Notebook](../../../notebooks/08_Research_Extensions/P03_C_UMAP.ipynb) | [Results](C_UMAP/README.md) |
| P03-D — t-SNE | [Notebook](../../../notebooks/08_Research_Extensions/P03_D_tSNE.ipynb) | [Results](D_tSNE/README.md) |
| P03-E — Distribution metrics | [Notebook](../../../notebooks/08_Research_Extensions/03_Representation_Quality.ipynb) | [Results](E_Distribution_Metrics/README.md) |
| P03-F — Nearest neighbors | [Notebook](../../../notebooks/08_Research_Extensions/P03_F_Nearest_Neighbors.ipynb) | [Results](F_Nearest_Neighbors/README.md) |
| G — Independent near-duplicate screen | Original P03 source | Optional, not executed in the reviewed evidence |
| H — Checkpoint representation analyses | Original P03 source | Deferred |

## Recorded scope and evidence boundaries

Recovered the interrupted original experiment without rerunning feature extraction. The same recovery-audited DINOv2 ViT-B/14 bank (18,765 x 768) was reused by all subsequent B/C/D/F notebooks.

| Stage | Evidence | Status |
|---|---|---|
| A | [Recovery audit and encoder provenance](A_Recovery/) | Cohort matched; historical producer bank hash unavailable |
| B | [Independent source classifier](B_Source_Classifier/) | Executed; accuracy 98.62%, AUROC 0.99847; two PNGs pending transfer |
| C | [UMAP](C_UMAP/) | Executed; 2,807 test embeddings; one PNG pending transfer |
| D | [t-SNE](D_tSNE/) | Executed; 2,807 test embeddings; one PNG pending transfer |
| E | [Distribution metrics](E_Distribution_Metrics/) | Recovered; 18 repeats and six summaries |
| F | [Nearest neighbors](F_Nearest_Neighbors/) | Executed; 1,350 queries; mean train minus test similarity +0.00296 |
| G | Near-duplicate screening | Optional independent screen; pending |
| H | P01 checkpoint analyses | Deferred |

The probe shows strong linear separability of the real and synthetic domains, despite partial qualitative overlap in the projections. Vitiligo has greatest feature-space coverage (34.96%); Skin cancer lowest (4.89%). Metrics are DINOv2 feature distances, not Inception FID/KID; clinical validity and patient independence remain unverified.

A/E aggregate values are transcriptions, not authenticated original standalone bytes. B/C/D original notebook and text bytes were checked; all 15 producer-manifest artifact entries (including four figures) matched their supplied archives. The four original PNGs are still pending transfer. P03-F's five archive members and supplied source notebook were preserved byte-for-byte; four producer-listed SHA-256 checks passed. The nearest-neighbor comparison is descriptive and cannot establish membership, identity, or privacy guarantees. Only safe aggregate artifacts are published; no private bank, raw images, image-level predictions or group manifests.

[Source notebooks](../../../notebooks/08_Research_Extensions/).
