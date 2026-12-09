# 07 — Historical diagnostic audits

[Notebook index](../README.md) · [Evidence page](../../results/07_Diagnostic_Audits/README.md)

## Notebook files

| File | Analysis in the source | Execution evidence |
| --- | --- | --- |
| [Overnight_4_Audits_EXECUTED_SOURCE_SANITIZED.ipynb](Overnight_4_Audits_EXECUTED_SOURCE_SANITIZED.ipynb) | Four stages: integrity screening, real acquisition metadata, balanced source discrimination, and descriptive comparison of the original 36 evaluations. | Historical executed report; original aggregate archive absent from the reviewed tree. |
| [05_Controlled_Source_CNN_CODE_ONLY.ipynb](05_Controlled_Source_CNN_CODE_ONLY.ipynb) | Binary real/synthetic source CNN after common JPEG preprocessing, comparing standardized and blurred views. | CODE ONLY |
| [06_pHash_Prompt_Integrity_CODE_ONLY.ipynb](06_pHash_Prompt_Integrity_CODE_ONLY.ipynb) | Reuse real pHash/group manifest; audit prompt-ID separation and synthetic cross-split similarity. | CODE ONLY |
| [07_Surrogate_Shortcut_Views_CODE_ONLY.ipynb](07_Surrogate_Shortcut_Views_CODE_ONLY.ipynb) | Train matched lightweight real-data CNNs for full, center and outer-ring views; not the six original classifiers. | CODE ONLY |
| [08_Statistics_Paired_Analysis_CODE_ONLY.ipynb](08_Statistics_Paired_Analysis_CODE_ONLY.ipynb) | Aggregate checks and optional prediction-level paired visual-group analysis with original exports. | CODE ONLY |

## Evidence and relationships

The overnight source uses the same frozen real and synthetic data; it does not train the six original classifiers. The four later source notebooks have distinct input requirements recorded in their introductions. Their output contracts are not measured results.

Read the [historical DensemVL narrative](../../reports/historical/DensemVL/RESULTS.md), [P01 historical metadata record](../../results/08_Research_Extensions/P01_Integrity/historical_metadata_audit.csv), [original benchmark](../../results/06_Cross_Domain_Evaluation/benchmark/README.md) and the [later P01–P04 extensions](../../results/README.md#08--research-extensions). Keep these packages distinct. A later similar analysis does not establish execution of a CODE ONLY notebook.

pHash candidates are not confirmed duplicates or patient identities, and outer-ring pixels are not exclusively background. No clinical clearance is claimed.
