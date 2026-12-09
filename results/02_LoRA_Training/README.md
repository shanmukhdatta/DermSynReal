# Class-specific LoRA training — evidence

Two of six original inference bundles and run records recovered and verified: [Acne](Acne/) and [Vitiligo](Vitiligo/). Both adapter weight digests match their producer manifests; both supplied console logs report successful 500-step completion and frozen train counts. Four remaining classes' bundles and run records are pending. Keep weights and image-level records private.

[Implementation](../../notebooks/02_LoRA_Training/). Console-derived loss tables are rounded observations grouped by optimizer update, not original TensorBoard or validation scalars.
