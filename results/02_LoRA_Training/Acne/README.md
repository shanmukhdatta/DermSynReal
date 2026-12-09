# Acne adapter evidence

Original FULL inference bundle received 9 December 2026. The ZIP passed CRC validation and the actual weight SHA-256 exactly matches the producer's [adapter manifest](adapter_manifest.json). [Verification record](bundle_verification.json).

The manifest records community-hosted SD 2.1 Base at an exact revision, epsilon prediction, UNet LoRA rank 16, resolution 512, 500 configured steps, Diffusers 0.35.1 and FULL mode. The weight tensor header was inspected (256 tensors); no model inference or training was repeated. The weight and original ZIP are retained outside public Git.

The bundle does not contain training losses, actual train-image count, command.json, environment.json or run_status.json; recover those from the saved full training run, not by rerunning. The generation notebook separately loads the external cgDDI textual inversion embedding (hcarrion/acne-cystic); the adapter bundle does not establish the exact external revision or prove production generation use.
