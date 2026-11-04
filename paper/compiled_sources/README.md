# Current DermSynReal LaTeX papers — exact compile sources

**Short:** [short/main.tex](short/main.tex) → **six-page research manuscript** on local TeX Live (11pt two-column).  
**Extended:** [extended/main.tex](extended/main.tex) → **13-page methods-rich manuscript** on local TeX Live (11pt single-column).  
Both use the same [shared.tex](shared.tex), plus [short_extra.tex](short_extra.tex) for the short paper and [extended_appendix.tex](extended_appendix.tex) for additional methods.

The papers were compiled locally with TeX Live `pdflatex` twice; their generated charts are original TikZ/PGFPlots constructs derived from the reported results. All data and figure captions distinguish **observed aggregate metrics** from **proposed** additional experiments. Red `[PENDING: ...]` markers are deliberately not removed.

## Compile

From repo root:

```bash
cd paper/compiled_sources/short
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
# or latexmk -pdf main.tex

cd ../extended
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

TeX packages include TikZ/PGFPlots, booktabs, natbib, hyperref, geometry, microtype and the usual AMS packages. The repository Actions workflow can publish the two PDFs as CI build artifacts; PDFs are not necessary to version-control because they are reproducibly generated from the **committed** TeX sources.

## Scientific scope

The short and extended forms are **two renderings of the same DermSynReal study**, not two independent contributions to publish separately. Both use 36 historical aggregate cross-domain reports from [reported metrics](../../reports/experiments/2026-11-cross-domain/PAPER_RESULTS_README.md). The earlier draft under `paper/manuscript/` was prepared before the final six-model run and is archived, not the authoritative measured manuscript.

**No invented empirical illustration:** the PDF includes an *original method diagram* and an *actual-data descriptive macro-F1 plot*. Real training/validation curves, a synthetic face montage, confusion matrices and external source results have not been supplied with verified provenance, so these are explicitly pending. Do not use AI-generated example faces and label them as outputs from the Kaggle experiment.

The unresolved data provenance, group identity, clinical labels, source-vs-domain shortcut models, paired uncertainty and independent evaluation are enumerated in [final paper gates](../../docs/FINAL_MANUSCRIPT_COMPLETION_GATES.md). Authorship, affiliations, publication-ready venue template and professional proofreading remain to be completed.

The companion [CPU-only paper-figures notebook](../../notebooks/Evaluation/09_CrossDomain_Reported_Results_Paper_Figures.ipynb) rebuilds descriptive figures directly from the exact existing CSV and validates the complete 36-record matrix.
