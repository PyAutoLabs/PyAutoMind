# Sparse inversion fits the unsubtracted image: retired as already fixed

Not shipped as its own task. PyAutoArray#681 (issue PyAutoArray#680, merged 2026-11-09, commit c6bb06ba) fixed it before pick-up, but this prompt was never closed. Retired 2026-12-24 on the human's instruction, after a cloud Growth run found it stale.

Cause: `InversionImagingSparse.psf_weighted_data` read a weight map made from the original image, so the data vector ignored the light-profile subtraction. It is now formed from the inversion's own data and noise map. The numba path does the same.

Evidence on PyAutoArray main 6a471c8b, simulated `FitImaging` with an off-centre elliptical mask and an asymmetric PSF. "Old code" is the method from before #681 put back on main:

| Lens light | Dense log evidence | Sparse, main | Sparse, old code |
|---|---|---|---|
| Sersic | 132.807 | same | -25946.1 |
| Sersic + linear MGE | 134.097 | same | -330513 |
| Sersic + sky 0.3 | 108.912 | same | -53086 |

- Largest relative difference from dense on main: 1.2e-15 in D, 1.5e-14 in chi-squared, 2.1e-13 in log evidence. The witness asked for 1e-10. This covers NumPy, JAX (eager and jitted) and numba.
- The prompt also asked about interferometers. They have the same seam but already handle it: the fits pass a corrected `sparse_dirty_image`, and agree with dense to 1.6e-11.

Not checked: the original reproducer `check_dv.py`, whose data are on the laptop.

## Original prompt

# Sparse (w-tilde) inversion fits the unsubtracted image when a regular light profile is on the tracer

Type: bug
Target: autoarray
Repos:
- PyAutoArray
Themes:
- inversion
- sparse-operator
- correctness
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: glance
Review-minutes: 3
Unattended: ready
Lane: any
Witness: a regression test with a regular light profile + pixelized source where the sparse-operator and dense inversions agree on D, chi-squared and log_evidence to 1e-10
Filed: 2026-09-12

## Symptom

`InversionImagingSparse.psf_weighted_data` reads `dataset.sparse_operator.weight_map`,
which is `data / noise**2` baked at `apply_sparse_operator` time from the ORIGINAL image.
`FitImaging.galaxies_to_inversion` swaps `data` for `profile_subtracted_image` in the
`DatasetInterface` but passes the operator through unchanged, so the sparse data vector
`D` never sees the subtraction.

Measured 2026-09-11 (400-px rectangular mesh, true-Sersic regular lens light + pixelized
source; reproducer
`~/Code/PyAutoLabs/tmp/matrix_free_247_session_artefacts/_session_2026-09-11_artefacts/lens_light_probe/check_dv.py`):

| leg | inversion class | chi2 | log_evidence |
|---|---|---|---|
| sparse (`apply_sparse_operator`) | `InversionImagingSparse` | 154083 | −38713 |
| dense | `InversionImagingMapping` | 16239 | +31051 |

`max|D_sparse − D_dense| / max|D_dense| = 19.8`. The control with no regular light profile
agrees to 2.2e-16, so all-linear models — and today's production GPU runs, which fit the
plain dataset — are unaffected. Any `apply_sparse_operator` user with a regular lens light
(SLaM after light[1] with the light fixed, foreground-subtracted fits) is silently wrong.

## Fix

Build `psf_weighted_data` from the interface's (subtracted) data — rebuild or pass the
subtracted weight map into the operator rather than reading the one baked from the original
image — and add the regression test named in the witness. Check whether the interferometer
sparse path has the same seam.
