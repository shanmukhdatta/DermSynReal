# Kaggle audit notebook source archive

These five notebooks are **sanitized source-code copies** from the conversation, retained for research continuity. All code-cell outputs, embedded figures, execution counts and environment metadata have been removed. Do not expect them to reproduce an execution without the required input Kaggle datasets/checkpoints; check the dataset config cells. Do **not** publish private Kaggle result ZIPs here.

| Archived code | Actual evidence status | Intended use |
|---|---|---|
| [Overnight_4_Audits_EXECUTED_SOURCE_SANITIZED.ipynb](Overnight_4_Audits_EXECUTED_SOURCE_SANITIZED.ipynb) | **EXECUTED** by user; original executed notebook and 37-item results ZIP supplied privately; source archived without outputs | Real integrity, metadata disease shortcuts, binary real/synthetic source, 36-aggregate statistics |
| [05_Controlled_Source_CNN_CODE_ONLY.ipynb](05_Controlled_Source_CNN_CODE_ONLY.ipynb) | **CODE ONLY**; local smoke tests, no actual full Kaggle result supplied | Standardized-versus-blurred source CNN. Do not conflate with executed overnight lightweight detector |
| [06_pHash_Prompt_Integrity_CODE_ONLY.ipynb](06_pHash_Prompt_Integrity_CODE_ONLY.ipynb) | **CODE ONLY**, no user Kaggle output supplied | Original pHash method reconciliation and synthetic prompt ID audit. Prompt ID separation ≠ full family separation |
| [07_Surrogate_Shortcut_Views_CODE_ONLY.ipynb](07_Surrogate_Shortcut_Views_CODE_ONLY.ipynb) | **CODE ONLY**, not a six-backbone result | New surrogate models on full/center/outer views; currently hold in favor of evaluating original checkpoint shortcut reliance |
| [08_Statistics_Paired_Analysis_CODE_ONLY.ipynb](08_Statistics_Paired_Analysis_CODE_ONLY.ipynb) | **CODE ONLY**, incomplete without original predictions | Aggregate and optional paired group bootstrap; never claim CIs without matching image-level predictions |

**Core original experiment notebooks remain** in the repository's canonical `notebooks/` tree (63 validated JSON files at handoff); see [../NOTEBOOK_REGISTRY.csv](../NOTEBOOK_REGISTRY.csv). These five new archived copies are **additional** to those 63, so the repo now has 68 research notebooks.

For all five, use original private Kaggle dataset versions, run modes, frozen split IDs, and output logs. Never infer a successful actual run from a notebook filename, successful local fixture, or cleared outputs. See [../KAGGLE_EXECUTION.md](../KAGGLE_EXECUTION.md).
