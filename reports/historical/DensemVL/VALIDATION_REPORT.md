# DensemVL handoff validation report — 2026-11-04

## Verified actions

- **Scope safety:** four handoff commits were compared against the preexisting main commit `515ed7dbb043ba385949b5e987a268b8e0a752fa`; **28 of 28 changed files are new paths inside `DensemVL/`**. No preexisting notebooks, research scripts, manuscript, prompts, reports or unrelated COMPASS files were edited.
- **Original notebook inventory:** **63/63** canonical `notebooks/**/*.ipynb` files were retrieved from GitHub, parsed as Jupyter JSON and checked for cell structure. None stores execution outputs. This is a **JSON/code-presence audit**, not a GPU execution test or full Python syntax validation.
- **Sanitized audit source archiving:** **5/5** additional chat-provided `DensemVL/audits/*.ipynb` files were opened again after commit and parsed as Jupyter `nbformat 4` JSON, with **zero embedded execution outputs** and zero markdown attachments. The overnight source is *user-executed with separate private output*, while the other four are **CODE ONLY**.
- **Total notebook sources now in repo:** **68** = 63 original canonical notebooks (unchanged) + 5 sanitized diagnostic sources.
- **Documentation link integrity:** all **19 Markdown files** in the new folder were scanned for relative Markdown link targets against GitHub's actual recursive tree; **zero broken relative targets**.
- **Numeric evidence:** 36 reported aggregate evaluations, 18 real-test plus 18 synthetic-test evaluations, 216 per-class rows, all expected model/condition keys and supports; aggregate domain/regime means independently recomputed from supplied CSVs. These checks do **not** independently rerun the model checkpoints.
- **Eight-page draft:** `paper.md` contains **~2,145 words**, a target eight-page allocation including figures/tables/references, and explicitly unfilled method/intervention evidence. **Actual PDF pagination has not yet been checked** because this is Markdown rather than a rendered conference template.
- **Original-source registry:** nine class-level source declarations from the user's separate source audit have been documented; per-image source identity, license and clinical labels remain UNVERIFIED.
- **Privacy:** original executed notebook outputs and images have not been copied to GitHub; sanitized sources omit execution outputs and attachments.

## Handoff evidence limitations

A clean notebook file does not guarantee Kaggle runtime execution, dependency compatibility, correct predictions or absence of scientific confounds. The executed four-audit suite's status `ALL_FOUR_EXECUTED` is not a `scientific_clearance` pass. True patient independence, source provenance, synthetic prompt-family independence, clinical label validation, matched per-image uncertainty and external validation remain outstanding; see [OPEN_EVIDENCE.md](OPEN_EVIDENCE.md).

## Navigation

[README.md](README.md) · [STATUS_AND_REPOSITORY_AUDIT.md](STATUS_AND_REPOSITORY_AUDIT.md) · [NOTEBOOK_REGISTRY.csv](NOTEBOOK_REGISTRY.csv) · [audits/README.md](audits/README.md) · [RESULTS.md](RESULTS.md) · [FUTURE_IMPLEMENTATION.md](FUTURE_IMPLEMENTATION.md) · [paper.md](paper.md).
