- completed: 2026-12-25
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/771
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/772 (merged b13b00f9f9)
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/772
- approved: merged on the human's message in chat, "make sure on all PyAuto repos all prs are merged up to tondate"
- summary: `MaternAdaptKernel` and `MaternAdaptPowerKernel` now default to `jitter_relative=True`, which adds 1e-8 of each pixel's own variance instead of a fixed 1e-8. Failed fits went from 92 to 0 of 1,200 points in NumPy and from 58 to 0 of 800 in JAX.
- behaviour change: fits with these two classes get a new model identifier, so an unfinished or stored fit starts again. `jitter_relative=False` restores the old behaviour.

## Original prompt

# Matern kernels fail at small coefficients and large scales: make the jitter relative by default

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoGalaxy
Themes:
- pixelization
Epic: regularization-evidence-precision
Phase: 2
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: MaternAdaptKernel and MaternAdaptPowerKernel give a finite evidence at every point of the default prior on Delaunay and rectangular meshes, imaging and interferometer, NumPy and JAX; the evidence change at the coefficients of ordinary fits is tabulated for the human.
Review-minutes: 8
Unattended: ready
Lane: any
Issued: 2026-12-22
Filed: 2026-12-22
Source: PyAutoLabs/PyAutoArray#766 (evidence and scripts: Science/scratch/adapt_evidence_failures/)

## Original request (verbatim, all phases)

> I think we do option b, we make sure that fixes AdaptSplitZerothPower, we ensure this is ok in JAX, then sort Matern and then ask if the *Power classes should be the default hereaffter (e.g. flexiblity improves models)

## What

With the default absolute jitter, 38 of 600 points across the default prior fail (coefficients below about 0.03 with scales above about 30). With `jitter_relative=True`, which already exists, 0 of 600 fail (Delaunay, NumPy). Decide whether to make it the default, and for which kernel classes.

## Check

- The evidence change: up to about 4 at large coefficients in the first test, near zero at ordinary ones.
- Whether changing the default changes `af.Model` identifiers of stored fits.
- Rectangular meshes and JAX, not yet tested.
- Whether the default prior on `scale` (1e-6 to 1e6) is sensible.
