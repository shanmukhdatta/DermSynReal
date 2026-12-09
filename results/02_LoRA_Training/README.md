# Class-specific LoRA training — evidence

Five of six original inference bundles and run records recovered and verified: [Acne](Acne/), [Vitiligo](Vitiligo/), [Hyperpigmentation](Hyperpigmentation/), [Normal Skin](Normal_Skin/) and [Fungal Infection](Fungal_Infection/). All five adapter weight digests match their producer manifests; all five matching supplied console logs report successful 500-step completion and frozen train counts. Skin Cancer bundle and run records remain pending. Keep weights and image-level records private.

[Implementation](../../notebooks/02_LoRA_Training/). Console-derived loss tables are rounded observations grouped by optimizer update, not original TensorBoard or validation scalars.
