- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/797
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/797

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** the numba sparse operator keeps the pixel pairs whose PSF product is negative (bf6ac326).
- **Effect:** evidences were wrong by up to 960 in the reviewer's tests and now match the dense calculation. A PSF without negative values gives the same result as before.

## Original prompt

# The numba sparse operator gives a wrong evidence for a PSF with negative values

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- inversion
- numba
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: for a PSF with negative wings, the log evidence with `apply_sparse_operator_cpu` matches the dense route to 1e-6, and a PSF with none is unchanged.
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-26

`psf_precision_operator_sparse_from` (`autoarray/inversion/inversion/imaging_numba/inversion_imaging_numba_util.py`, about `:246` on `main`) stores a pair of image pixels only `if noise_value > 0.0`. A PSF with negative values has negative pairs, and they are dropped without a warning. The library builds this operator by default for CPU fits (`lazy_sparse_operator: auto`).

Measured on the simulated Euclid lens with a 20 x 20 rectangular source, adding oscillating wings to the PSF. Error in log evidence against the dense route:

- none: 0
- wings 1e-5 of the peak: -0.002
- 1e-4: -0.31
- 1e-3: -33
- 3e-3: -289

Reproduce with `scripts/misc/likelihood_breakdown/negative_psf_pairs.py` in autolens_profiling. No PSF file in the local checkouts has negative values, but reconstructed PSFs from real data can.

The fix is `!= 0.0` on that line. Tried in a scratch copy, it brought every error above to zero (1e-11). Not done yet: a regression test, and a check that a PSF of noisy small negatives does not make the operator too large.

The faster tiled curvature matrix (draft PR on PyAutoArray, `CurvatureTiles`) avoids such PSFs in `is_faster` so that it changes no answer. Once this is fixed, that check can go.

Source: cloud Adaptation shift, 2026-12-26, found while testing the tiled curvature matrix.
