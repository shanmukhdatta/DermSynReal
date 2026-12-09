# P03 — Representation quality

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
