- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/750
Joint inversion phase 1b: `DatasetModel` linear map, flux scale and `from_wcs`.

Design notes D8 and D13 on PyAutoArray#733. The dataset-to-reference transform is now
`p_ref = R(θ) L (p − o)` with a fixed 2×2 `grid_linear_map` `L` in `(y, x)` order; `grid_linear_map=None`
reproduces today's grids bit for bit.

- `DatasetModel.transformed_grid_from(grid, xp)` is the only code path applying the transform;
  `FitDataset.grids` uses it for lp / pixelization / blurring grids and their over-sampled grids.
  A fixed map stays a trace-time constant under JAX (`_shift_and_rotate_is_constant` checks `L`).
- `Grid2D` / `Grid2DIrregular.subtracted_and_rotated_from(..., linear_map=None)`: `L` after the shift,
  before the rotation.
- `DatasetModel.from_wcs(jacobian_arcsec_per_px, target_pixel, shape_native, pixel_scales)` returns
  `L = T J S⁻¹` and `o = S (t − c)` (PyAutoReduce frames-manifest Jacobian layout; 0-based `(x, y)` target).
- `flux_scale` is stored only; phase 1's joint inversion reads it as `f_i`.

CI green. Merged by the human's /prm, 2026-12-18 (decision-taken label).

- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/749
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/750

## Original prompt

# Joint inversion phase 1b: a per-dataset linear map and flux scale on `DatasetModel`

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- multi-band
- pixelization
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: in PyAutoArray's unit tests, `DatasetModel.transformed_grid_from` with `grid_linear_map=None` is bit-identical to today's `Grid2D.subtracted_and_rotated_from` path on the lp, pixelization and blurring grids; `DatasetModel.from_wcs` on a synthetic header with known roll, anisotropic scales, skew and an up-down flip matches `astropy.wcs` on the cutout corners to better than 1e-6 arcsec; and the true model through `FitImaging` with a skewed, anisotropic map gives chi-squared per pixel in [0.9, 1.1] while the transposed map gives more than 1.5.
Review-minutes: 20
Unattended: ready
Verified: 2026-12-18 f2fc5152 (PyAutoArray)
Lane: any
Epic: joint-inversion
Phase: 1b
Filed: 2026-12-11

Phase 1b of the `joint-inversion` epic
(`draft/feature/autoarray/joint_inversion_epic.md`). It implements decisions
D8 and D13 of the design note at
https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626706949,
signed off by the human on 2026-12-11 (proposal P2). One PR in @PyAutoArray.
It is independent of phase 1 and may run alongside phase 2; the human asked
for it before the `euclid_detailed` phase 3 science runs.

## Why

The `euclid_detailed` project measured (ledger finding E3) that a rigid offset
plus rotation leaves 0.05–0.3 px across a 201-px cutout within one Euclid VIS
observation and 1.1–2.8 px between observations, because native pixels are
neither square nor orthogonal. A full affine map reaches 0.014 px or better.
The rigid map is adequate for parameter recovery; the affine map matters for
evidence comparisons on real exposures.

## Scope

- `DatasetModel.__init__(..., grid_linear_map=None, flux_scale=1.0)`.
  `grid_linear_map` is a 2×2 matrix `L` in `(y, x)` order; the transform is
  `p_ref = R(θ) L (p − o)` with `o = grid_offset` and `θ = grid_rotation_angle`.
  `None` is the identity and must be byte-identical to today. `L` carries
  anisotropic scales, skew and the up-down flip; `θ` remains an optional small
  residual roll (fixed 0 by default when `L` is given).
- `DatasetModel.transformed_grid_from(grid, xp=np)`: the one code path that
  applies the transform. It replaces the inline `shift_and_rotate` in
  `FitDataset.grids` (`autoarray/fit/fit_dataset.py:186-212`) and is what
  simulators call, so fit and simulation cannot disagree. It applies to the
  lp, pixelization and blurring grids and their over-sampled grids. Data,
  noise map and PSF stay in native pixels (R5.3). Fixed values stay trace-time
  constants under JAX.
- `DatasetModel.from_wcs(jacobian_arcsec_per_px, target_pixel, shape_native, pixel_scales)`:
  builds `L` and `o` from the WCS Jacobian at the lens, as the design note's
  "From a WCS" paragraph specifies (`L = T J S⁻¹`).
- `flux_scale`: a fixed per-dataset calibration scale, read by the joint
  inversion as `f_i` (applied at combine time as `f_i² F_i`, `f_i D_i`). A
  free flux scale is out of scope.

## Tests

The three clauses of the witness, plus: JAX parity of `transformed_grid_from`
with numpy; `det L < 0` (a flip) handled; pytree registration of the new
fields round-trips.

## Out of scope

The joint inversion itself (phase 1); anything in PyAutoGalaxy or PyAutoLens;
workspace examples (phase 3); a free per-dataset flux scale; the PyAutoReduce
manifest change (`complete/2026/12/frames-manifest-jacobian.md`).
