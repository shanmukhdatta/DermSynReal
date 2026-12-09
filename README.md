# DermSynReal — facial dermatology research

Notebook-first research repository for real and synthetic six-class facial image classification. **Structural consolidation snapshot, 9 December 2026.** Not a clinical diagnostic system.

The original study uses frozen real and synthetic datasets, six classifiers, three training regimes and two test domains. The newer base-face and inpainting experiments are exploratory and did not produce the evaluated benchmark.

## Research workflow

| Stage | Implementation | Evidence |
|---|---|---|
| Real-image preprocessing | [Notebooks](notebooks/01_Real_Preprocessing/) | [Results](results/01_Real_Preprocessing/) |
| Class-specific LoRA training | [Notebooks](notebooks/02_LoRA_Training/) | [Results](results/02_LoRA_Training/) |
| Six-class synthetic generation | [Notebooks](notebooks/03_Synthetic_Generation/) | [Results](results/03_Synthetic_Generation/) |
| Synthetic preprocessing | [Notebooks](notebooks/04_Synthetic_Preprocessing/) | [Results](results/04_Synthetic_Preprocessing/) |
| Classifier training | [Notebooks](notebooks/05_Classifier_Training/) | [Results](results/05_Classifier_Training/) |
| Cross-domain evaluation | [Notebooks](notebooks/06_Cross_Domain_Evaluation/) | [Results](results/06_Cross_Domain_Evaluation/) |
| Historical diagnostic audits | [Notebooks](notebooks/07_Diagnostic_Audits/) | [Results](results/07_Diagnostic_Audits/) |
| Research extensions P00–P05 | [Notebooks](notebooks/08_Research_Extensions/) | [Results](results/08_Research_Extensions/) |

- [Original disease prompt banks](prompts/) — 1,800 authored prompts, 360 prompt families.
- [Data access and provenance](data/) — frozen datasets, declared source registry, private-data policy.
- [Original benchmark](results/06_Cross_Domain_Evaluation/benchmark/) — all 36 evaluations.
- [Exploratory generation](exploratory/) — RealVisXL, SDXL and FLUX pilots.
- [Evidence ledger](reports/EVIDENCE_LEDGER.csv) and [complete migration registry](reports/ARTIFACT_REGISTRY.csv).
- [Reproducibility](REPRODUCIBILITY.md) and [provisional final research report](reports/FINAL_RESEARCH_REPORT.md).
- [Manuscript sources](paper/) — existing drafts, not a final submission.

The complete original 2,241-file tree is preserved at [archive/pre-cleanup](https://github.com/shanmukhdatta/DermSynReal/tree/archive/pre-cleanup), commit `99bbd1751c73c0777bf30daf3606d25decb1e2e3`. Original measured tables and active experiment notebook implementations are retained by Git blob identity except explicit path-only changes recorded in the registry. Earlier generation validation scripts are preserved with the legacy notebooks they validate, not presented as tests of the corrected notebooks.

Run `python scripts/validate_cross_domain_results.py` and `python scripts/verify_aggregates.py --allow-missing-original-figures` from the repository root. Existing reusable modules remain in `src/`; notebooks are the primary implementation. No full GPU replay or clinical clearance is claimed. P03 results A–F have been recovered or executed and committed; four original figures and the optional G audit remain pending, with H deferred. Missing historical run reports will be added after verification. No new private images, weights, predictions or embeddings are published.
