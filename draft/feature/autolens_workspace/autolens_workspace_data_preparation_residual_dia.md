# autolens_workspace data preparation: residual diagnostics of a model fit for judging…

Type: feature
Target: autolens_workspace
Repos:
- autolens_workspace
- PyAutoReduce
- autoreduce_workspace
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Epic: data-reduction
Consequence: judge
Witness: the data-preparation script runs in smoke and, on a fit of a simulated lens with an injected pixel-scale pattern, puts the excess in the pixel-scale part of the ring table and not the smooth part.
Review-minutes: 9
Unattended: ready
Lane: any

Found by reduce_hst_f814w (wrap-up item 10, a QA check), filed in phase 0 of the `data-reduction`
epic. It needs a lens fit, so by design rule R1 it lives downstream of PyAutoReduce, in
`autolens_workspace/scripts/imaging/data_preparation/`, linking back to autoreduce_workspace.

Residual diagnostics on a model fit: chi-squared in radial rings, split into a smooth part (Gaussian
sigma 1.5 px) and a pixel-scale part. This is what localised the F814W project's remaining quirk: the
1430 / 0946 cores fit worse than the original reduction entirely in pixel-scale residuals (not PSF,
not sub-pixel centring, not the noise Poisson term).

Evidence: `Science/complete/reduce_hst_f814w/wiki/project/2026-12-12-wrap-up-lessons-for-pyautoreduce.md`
item 10, `2026-12-12-pixel-scale-residuals-and-wave2-grids.md`.

<!-- formalised by the Intake (Conception) Agent on 2026-12-12 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/023a84ab-0df3-4ef6-8b1a-35839f47e92b/scratchpad/intake/a10.md -->
