# Reproducibility — current scope

The original 2,241 files remain accessible at [archive/pre-cleanup](https://github.com/shanmukhdatta/DermSynReal/tree/archive/pre-cleanup). The migration registry records original Git blob SHA and destination for every original file. Pinned historical source URLs intentionally remain unchanged.

## Offline checks (no GPU)

```bash
PYTHONPATH=src python -m unittest discover -s tests -p 'test_*.py' -v
python scripts/validate_cross_domain_results.py
python scripts/verify_aggregates.py --allow-missing-original-figures
python scripts/verify_migration.py
```

The migration check requires the original commit locally (a full clone contains it). Strict aggregate verification requires four original P04 PNGs in their result folder. Do not overwrite original checksums.

Recomputing experiments requires original frozen datasets, approved checkpoints, exact saved configurations and compatible runtime. [Historical launch notes](reports/historical/Research_Extensions/RUN_NOTES.md) describe the extensions. Notebook defaults may differ from executed settings. Keep private data and weights private. No independent GPU replay or clinical clearance is claimed.
