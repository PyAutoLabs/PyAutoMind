- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/931
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/931

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** `ag.FitImaging` has `subtracted_signal_to_noise_maps_of_galaxies_dict`, so the default adapt images can be made from its results.
- **Known difference:** PyAutoGalaxy subtracts the sky background from these maps, and PyAutoLens keeps it.

## Original prompt

# ag.FitImaging lacks the maps of the default adapt images

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- adapt-images
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: `ag.AdaptImages.from_result` with its default settings works on the result of an `ag.AnalysisImaging` fit, and its maps match a direct calculation; PyAutoLens results are unchanged.
Review-minutes: 8
Unattended: ready
Lane: any

By default adapt images are signal-to-noise maps. `autogalaxy/analysis/result.py` (about line 138) reads them from `subtracted_signal_to_noise_maps_of_galaxies_dict` of the fit. Only PyAutoLens's `FitImaging` defines it, so a PyAutoGalaxy imaging result raises `AttributeError`.

Confirmed on `main` on 2026-12-27: `ag.FitImaging` has no such attribute.

Mirror `autolens/imaging/fit_imaging.py` (about line 299), or move the property to a shared place. Check `ag.FitInterferometer` and the PyAutoGalaxy workspace scripts that chain pixelized searches: find out how they avoid this today.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/fit_imaging_lacks_the_signal_to_noise_maps_of_adapt_images.md -->
