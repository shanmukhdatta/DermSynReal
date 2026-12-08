# 00 — Assets Preflight (Research Extensions v2)

Run reviewed on 2026-12-09. This is a verification of existing frozen assets, not a new classifier training experiment.

| Check | Result |
|---|---:|
| Real images (train / val / test) | 6,908 / 1,420 / 1,457 |
| Synthetic images (train / val / test) | 6,282 / 1,348 / 1,350 |
| Group manifests checked | 2/2 |
| Original evaluation exports checked | 36/36 |
| Prediction rows | 50,526 |
| Original checkpoint SHA-256 matches | 18/18 |
| Aggregate/private archive payload checksums verified during review | 14/14 |

All six preflight modules reported EXECUTED. The reviewer independently recomputed all 36 macro-F1 values from the saved private prediction export; maximum absolute difference from the embedded historical reference was approximately 5.6e-16. Predictions had unique model/regime/domain/path keys and the exported predicted labels matched probability argmax.

## Interpretation and limitations

- Checkpoint PASS means saved checkpoint bytes matched the historical reference, not that GPU architecture loading or forward-pass reproducibility was tested. Those checks are next in notebook 01.
- Historical test fingerprints are derived from path, class and file size, not complete original image-byte fingerprints. Group manifests check declared group separation; they do not establish patient identity, independence or clinical validity.
- Real groups are reported by the frozen grouping manifest; synthetic groups are reported using original prompt_group_id, mapped to the extension schema's prompt_family_id. These are declared groups, not independently established semantic equivalence classes.
- The seven aggregate CSVs and original aggregate checksum manifest are the only run payloads published here. Image-level paths, predictions, checkpoint input locations, group identities, weights and private ZIPs are excluded.
- Subsequent extension experiments, external clinical validation and clinician review remain pending. No new clinical or publication-readiness claim is made.
