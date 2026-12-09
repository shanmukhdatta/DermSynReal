# Hyperpigmentation adapter and training evidence

Run `full_20261031T085109Z_22`, 31 October 2026. The original [adapter manifest](adapter_manifest.json) and [bundle verification](bundle_verification.json) verify the saved adapter weight digest. Weights remain outside Git.

- [command.json](command.json) and [run_status.json](run_status.json): supplied run configuration, script digest, dependency versions and exit code 0. Reconstructed from pasted JSON; original file bytes are not independently verified.
- [train_log_supplied.md](train_log_supplied.md): matching complete pasted console log recovered from the preceding message, preserved byte-for-byte relative to that attachment. The repeated Acne log supplied with the inference ZIP was excluded.
- [training_console_summary.json](training_console_summary.json), [microbatch losses](training_console_microbatch_loss.csv) and [optimizer-group losses](training_console_step_loss.csv): derived from the correct console log.

Saved configuration: SD2.1 Base, UNet LoRA rank 16, 512 resolution, 771 real-train images (matches P00), batch 1, gradient accumulation 4, constant LR 0.0001, fp16, seed 42, 500 steps. The console reports three scheduled epochs, 500/500 optimizer updates and successful final adapter export. Start-to-finish duration from supplied timestamps: 17 min 44.455 sec; displayed training progress elapsed 16 min 43 sec.

The parser removes 500 repeated optimizer-boundary postfixes and one final repetition, leaving 1,998 rounded console loss observations; updates 193 and 386 contain three microbatches, with four per remaining update. Mean console loss is 0.14734876 across observations and 0.14740447 across optimizer-group means. These arithmetic means are not original TensorBoard scalars or validation loss. No independent replay, convergence, clinical validity or actual production generation use is established. No rerun required.
