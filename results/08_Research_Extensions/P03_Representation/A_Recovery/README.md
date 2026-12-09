# P03-A — Recovery

[P03 index](../README.md) · [Source notebook](../../../../notebooks/08_Research_Extensions/P03_00_Previous_Run_Audit.ipynb)

## Available files

| File | Contents |
| --- | --- |
| [P03_previous_run_audit.csv](P03_previous_run_audit.csv) | Recovered audit status table for interrupted original run. |
| [P03_previous_run_audit.json](P03_previous_run_audit.json) | Recovered structured previous-run audit. |
| [independent_dino_encoder_metadata.json](independent_dino_encoder_metadata.json) | Recovered pretrained encoder identity, cohort and fingerprint metadata. |

## Recorded method, evidence and limitations

The interrupted original P03 run produced 18,765 x 768 frozen features, with 9,785 real and 8,980 synthetic images. The subsequent recovery audit reported STRUCTURE PASS and a matching frozen cohort; historical producer bank checksum was unavailable. The recovery SHA-256 is `f306233925a5df273266f5eaf623b9a6c939d67eddfc38ff75acd4dfded0d26f`; B, C and D subsequently independently rechecked this exact bank against the audit hash. The pretrained tensor digest and test fingerprints are preserved in the encoder metadata.

The audit CSV/JSON and encoder metadata in this folder are reconstructions of the user's reported audit and metadata; original standalone Kaggle output bytes are not available here. The exact audit notebook source is preserved. No original producer hash is claimed. The original P03 notebook remains unchanged. The private embedding bank, image identifiers and raw images are intentionally excluded from this public repository. These results do not constitute clinical validation.

The audit records the original run's status, before B/C/D were subsequently executed; it is not the current P03 completion ledger.

[Original implementation](../../../../notebooks/08_Research_Extensions/03_Representation_Quality.ipynb) · [Recovery audit notebook](../../../../notebooks/08_Research_Extensions/P03_00_Previous_Run_Audit.ipynb)
