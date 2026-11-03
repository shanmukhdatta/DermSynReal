# Repository verification and evidence status — 2026-11-04

## Audit performed against the actual GitHub main branch

**63 notebooks** under `notebooks/` were individually retrieved and checked for valid Jupyter JSON and cell arrays; **63/63 passed structure checks**, **0/63 had stored execution outputs**. This is a source-preservation audit, **not** a Kaggle GPU replay or a full Python execution test. The existing GitHub repository had no `DensemVL/` folder before this handoff. Existing notebooks, report tables, prompts, scripts, manuscripts and a separate contemporaneous COMPASS commit have been preserved. See [NOTEBOOK_REGISTRY.csv](NOTEBOOK_REGISTRY.csv) for the complete 63-row path list.

### What is present in GitHub

| Item | Count / status | Evidence |
|---|---|---|
| Canonical frozen real preprocessing | **1** current, plus older alternate | `notebooks/Preprocessing/Real_Data/DermaLens_Real_Dedup_GroupSplit_Kaggle.ipynb` |
| Synthetic preprocessing | **4** notebooks, multiple workflow variants | `notebooks/Preprocessing/Synthetic_Data/` |
| Class-specific generator and LoRA notebooks | **24**, four per disease | `notebooks/Generation/<class>/01–04` |
| Development classifier training | **6** notebooks | `notebooks/Training/01–06` |
| Final classifier training | **12** notebooks, two per backbone | `notebooks/Training/FinalRuns/` |
| Final cross-domain inference | **6** notebooks | `notebooks/Inference/CrossDomain/` |
| Evaluator / QA / report notebooks | **9** | `notebooks/Evaluation/` |
| All notebook files | **63** | All JSON-valid; 0 embedded outputs |
| Public cross-domain results | **36** evaluation rows | `reports/experiments/2026-11-cross-domain/` |
| Manuscript sources | Already present | `paper/dermsynreal_manuscript.tex` and `paper/manuscript/` |
| Reusable code | Already present | `scripts/`, `src/dermsynreal/`, `prompts/` |

### What is confirmed by supplied external execution evidence

- **REPORTED:** six architecture families × three regimes, with 36 metric records; aggregate arithmetic, support, manifest and SHA-field consistency verified.
- **EXECUTED AUDIT:** user's executed overnight notebook and 37-file ZIP, four stages succeeded, matching real SHA, split checks, metadata-only confounding, binary real/synthetic source probes and descriptive analysis. The file is held privately outside public GitHub.
- **REPORTED ORIGINAL PREPROCESSING:** Kaggle 069 run produced the real frozen 9,785/6,908/1,420/1,457 image counts; overnight audit independently reverified original SHA and identified groups.
- **REPORTED GENERATION AND LoRA:** six class corrected code variants exist, but actual per-class production checkpoint files/accepted manifests are not stored publicly.

### What is NOT demonstrably present or completed

- The **separate** original-site source-classifier audit notebook from the 'Skin dataset resume' project and its executed outputs were not part of this repo's 63 notebooks. Source declarations are summarized in [DATA_COLLECTION.md](DATA_COLLECTION.md) without copying its private image records.
- User-provided **overnight audit**, **controlled CNN source classifier** and **Phase 6–8 diagnostic notebooks** were shared as downloadable Kaggle files in conversation but **not part of the canonical pre-handoff GitHub notebook inventory**. Their code/data status is in [KAGGLE_EXECUTION.md](KAGGLE_EXECUTION.md); do not falsely declare them GitHub-executed. They may later be versioned after private outputs are stripped.
- No original 18-checkpoint binary artifacts, 36 per-image prediction arrays, full generator revision ledger, definitive patient IDs, independent site assignment for every real image, or clinical-review proofs were supplied to the public Git.
- Phase 6/7/8 *example local smoke-result ZIPs* are **not actual user Kaggle execution evidence** and must never be entered as completed experiments.

### Critical caution

A notebook named `FULL` with execution outputs stripped is **not** a verification that it ran on a T4. Likewise, 36 numeric report records prove internally consistent metrics, **not** model weight reproduction or independent clinical reliability. Code and evidence are explicitly separated throughout DensemVL.
