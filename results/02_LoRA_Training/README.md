# Class-specific LoRA training — evidence

Three of six original inference bundles and run records recovered and verified: [Acne](Acne/), [Vitiligo](Vitiligo/) and [Hyperpigmentation](Hyperpigmentation/). All three adapter weight digests match their producer manifests; all three matching supplied console logs report successful 500-step completion and frozen train counts. Fungal infection, normal skin and skin cancer bundles and run records remain pending. Keep weights and image-level records private.

[Implementation](../../notebooks/02_LoRA_Training/). Console-derived loss tables are rounded observations grouped by optimizer update, not original TensorBoard or validation scalars.
