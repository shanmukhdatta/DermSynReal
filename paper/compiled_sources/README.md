# DermSynReal — revised current manuscript sources

**Version:** 4 November 2026, section-audited evidence-aware manuscript. These two papers describe **one** historical six-class cross-domain research study; they are not independent duplicate research contributions.

- **Short version:** `short/main.tex` (7 pages locally, two-column 10pt).
- **Detailed version:** `extended/main.tex` (20 pages locally, single-column 11pt).
- **Shared main content:** `shared.tex`.
- **Real results:** existing six-model × three-regime × two-domain macro-F1 table, newly derived class-wise real-test mean F1 table (six architectures) and actual-data mean bar chart.
- **Pending research:** `pending_results.tex` contains red status markers, empty tables and empty reserved figure panels; **no numerical results or loss curves were invented**.
- **Extended protocols:** `detailed_protocols.tex` describes real source/diagnosis lineage graph, source discriminator/shortcut controls, paired grouped statistics, calibration/seed variability and an independent real cohort. `extended_appendix.tex` records existing methodology and reproducibility details.
- `short_extra.tex` provides concise methodological interpretation for the short version.

Compile from the corresponding subdirectory, with `shared.tex`, `pending_results.tex`, `detailed_protocols.tex`, `extended_appendix.tex`, and `short_extra.tex` one directory above:

```bash
cd paper/compiled_sources/short && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
cd ../extended && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

The pre-existing GitHub Actions LaTeX build can compile both variants using these entry points. The experiment workspaces under `experiments/paper_completion/` contain the precise input contracts, planned outputs, **header-only CSV templates** and an unexecuted paired-statistics notebook.

## Scientific status

**Already reported:** real Kaggle 069 split and 36 aggregate evaluations, internally checked for arithmetic/structure. 12/18 real-score replications matched exactly, with six small unresolved differences.

**Not yet established:** clinical adjudication of labels, source-level independence, causation from synthetic artifacts, paired-confidence intervals from actual aligned predictions, repeated independent training seeds, independent-source external generalization, and reviewed synthetic image panels. Red blank slots are deliberate and must remain until actual evidence exists. No actual patient photos or raw private predictions are to be uploaded to GitHub.

[Manuscript gap audit](../../docs/MANUSCRIPT_GAP_AUDIT_2026-11-04.md) · [Next-step guide](../../experiments/paper_completion/EXECUTION_AND_WRITING_GUIDE.md) · [Existing results](../../reports/experiments/2026-11-cross-domain/PAPER_RESULTS_README.md)