# Sparse and dense log L mismatch with a non-linear lens light: retired as already fixed

Not shipped as its own task. It is the same fault as `sparse_inversion_ignores_profile_subtracted_image`, fixed by PyAutoArray#681 (merged 2026-11-09, a week after this was filed). Retired 2026-12-24 on the human's instruction, after a cloud Growth run found it stale.

Evidence on PyAutoArray main 6a471c8b, the prompt's setup rebuilt on simulated data (3.5" mask, os_lp=4, os_pix=1, `RectangularBilinearAdaptImage` 20x20 + Constant, border relocator, Sersic light). "Old code" is the method from before #681 put back on main:

| Library | Dense log evidence | Largest relative difference, sparse on main | Sparse, old code |
|---|---|---|---|
| PyAutoLens | 3447.190 | 2.4e-15 | -10733.5 |
| PyAutoGalaxy | -4338.680 | 9.1e-14 | -67902.5 |

- The witness asked for 1e-8 relative.
- The "No blurring_image provided" warning is not the cause. It is still raised where the two paths agree.

Not checked: the original `repro.py` and the `jax_test` data, which are on the laptop.

## Original prompt

# Imaging sparse-operator path gives a very different log L from dense when the lens light is a non-linear light profile

Type: bug
Target: autoarray
Repos:
- PyAutoArray
Themes:
- source-reconstruction
Difficulty: medium
Autonomy: supervised
Priority: medium
Status: formalised
Consequence: judge
Witness: on autolens_workspace_test jax_test imaging with a standard (non-linear) Sersic lens light + rectangular pixelized source, `dataset.apply_sparse_operator()` and the dense path give the same figure of merit to <= 1e-8 relative (or the mismatch is shown to be a documented, raised-on misuse)
Review-minutes: 5
Unattended: never
Lane: any
Filed: 2026-11-02

Seen during PyAutoArray#671 (not chased). Repro `Science/scratch/rectangular_gradient_rtu_sparse_2026-11-02/repro.py` (no MGE env var → Sersic lens light): `jax_test` imaging, mask 3.5", os_lp=4 / os_pix=1, `RectangularBilinearAdaptImage` 20x20 + Constant reg, border relocator.

- dense log L −933.3, sparse log L −52010.3 (Bilinear); RTU 20x20 dense vs sparse similar gap.
- The sparse run warns `convolver.py:1053: UserWarning: No blurring_image provided. Only the direct image will be convolved.`
- With MGE (linear) lens light, dense and sparse agree exactly (658.576549), so the gap is in how the sparse path handles a non-linear lens-light image (blurring / subtraction), not in the mapper.

First step: compare the profile-subtracted image fed to the inversion on the two paths, and check whether the sparse path drops the blurring-region light.
