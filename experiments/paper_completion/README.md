# DermSynReal — publication-completion workspaces

**Evidence state (2026-11-04): NOT_RUN.** The 36 reported checkpoint/domain evaluations and historical real preprocessing are already documented elsewhere. Nothing below is a completed new experiment or a source of real results.

The four workspaces follow the order **01 source/label graph → 02 source/shortcut controls → 03 paired statistics → 04 independent-source evaluation**. Work packages can be developed in parallel where inputs permit, but do not unlock the original real test for model/hyperparameter search.

The result CSVs contain **headers only**. Populate them from actual Kaggle exports with run IDs and content hashes. Never insert fake rows or synthetic clinical images. Keep raw face photos, potentially identifying paths, full patient predictions and private source IDs in authorized storage, not GitHub.

The short and extended paper manuscripts use blank red-marked tables in `paper/compiled_sources/pending_results.tex` and the protocols in `paper/compiled_sources/detailed_protocols.tex`. For each experiment: (1) confirm input lineage, (2) run a smoke/data-contract check, (3) run the actual experiment, (4) export aggregate results and plots, (5) review validity, (6) fill paper table, (7) mark the status ledger. The code index in `docs/NOTEBOOK_AND_EVIDENCE_INDEX.md` is the canonical previous-work map.

A summary of the directly observed macro-F1 results must continue to be sourced from `reports/experiments/2026-11-cross-domain/metrics_36_evaluations.csv`; no prior data are modified here.