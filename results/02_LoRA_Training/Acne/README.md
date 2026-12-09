# Acne adapter and training evidence

Run `full_20261031T085233Z_22`, 31 October 2026. Original [adapter manifest](adapter_manifest.json) and [bundle verification](bundle_verification.json) verify the saved LoRA weight digest. Weights remain outside Git.

## Recovered original training evidence

- [command.json](command.json): supplied configuration, script digest, versions, train count and exact invocation. [run_status.json](run_status.json): exit code 0. Both are reconstructed from pasted JSON; original file bytes are not independently verified.
- [train_log_supplied.md](train_log_supplied.md): full pasted console log, preserved as supplied (not original raw terminal file).
- [training_console_summary.json](training_console_summary.json): derived integrity checks and loss statistics.
- [training_console_microbatch_loss.csv](training_console_microbatch_loss.csv) and [training_console_step_loss.csv](training_console_step_loss.csv): derived from the log; 1,998 non-repeated observations grouped into 500 optimizer updates.

Actual saved configuration: SD2.1 Base, UNet LoRA rank 16, 512 resolution, 1,046 real-train images (matches P00), batch 1, accumulation 4, constant LR 0.0001, seed 42, fp16, 500 steps. Console reports two scheduled epochs, completion at 500/500 and final weight export. Start-to-finish duration from supplied timestamps: 23 min 5.676 sec; displayed training progress elapsed 22 min 7 sec. Checkpoints saved every 100 steps.

The progress bar repeats the previous postfix at each optimizer boundary. Those 500 repetitions and the final repeated line were removed. Accumulation groups contain four microbatch observations except the two at the end of the first 1,046-image epoch (update 262). The last value of each group matches the next updated progress postfix. Arithmetic means are approximate because console values are rounded, and they are not the official TensorBoard train_loss series. No held-out validation loss, convergence proof, or clinical quality claim follows from this log.

The generation notebook separately loads cgDDI textual inversion (`hcarrion/acne-cystic`); its exact production revision/use still needs generation evidence. No rerun required.
