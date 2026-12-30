- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/996
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/996

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** All four potential correction fits subtract the ordinary light profiles of the lens.
- **Note:** For the release notes: if that light was already subtracted from the data and is still on `lens_start`, it is now subtracted twice.

## Original prompt

# Potential correction ignores ordinary light profiles of the lens

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- potential-correction
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: with dpsi pinned to 0, the evidence of `FitDpsiSrcImaging` for a lens with an `lp.Sersic` equals `FitImaging.log_evidence` of the same model to 1e-8, or the model is refused with a clear error; the same holds for the iterative and interferometer fits.
Review-minutes: 6
Unattended: ready
Lane: any
Filed: 2026-12-29

An ordinary (not linear) light profile on `lens_start` has no effect in any joint fit of the source and the potential correction, and there is no message. **The result is silently wrong:** the light stays in the data, so the source and the potential have to explain it.

Confirmed on `main` by a separate reviewer: the evidence of the one-shot imaging fit is -13.686702923089635 with and without an `lp.Sersic`. The other fits behave the same way.

The cause is in `autolens/potential_correction/fit.py`: `data_vector` uses the raw data, not the data with the image of the lens light subtracted.

Either subtract the light, blurred by the PSF, from the data, or refuse such a model as linear light without a regularization is refused.

Source: cloud Growth shift of 2026-12-29.
