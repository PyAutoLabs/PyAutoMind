Merged 2026-12-08 as PyAutoArray#729 (d39d1b6e2) via human /prm; issue PyAutoArray#728 closed.

What shipped (`autoarray/operators/transformer.py`): `TransformerNUFFT` scales each axis by its own pixel size — `u` (columns) uses `pixel_scales[1]`, `v` (rows) `pixel_scales[0]` — for the NUFFT frequencies and the mask-origin offset. On non-square pixels the old code had ~0.65 relative error against `TransformerDFT`; square-pixel results do not change.

Gates at PR-open: witness NUFFT vs DFT on a (10,12) mask with pixel_scales (0.5,0.25), forward rel 9.9e-13 (main 0.65), new test fails on main; operators 28 passed, inversion+dataset+fit 1645 passed; targeted smoke 9/9; review CLEAN. No change made to the PR before merge.

## Original prompt

# TransformerNUFFT ignores non-square pixel_scales (uses pixel_scales[0] for both axes)

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- interferometer
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: glance
Witness: on an all-false (10, 12) mask with pixel_scales (0.5, 0.25), `TransformerNUFFT.visibilities_from` agrees with `TransformerDFT.visibilities_from` to 1e-10 relative (today ~0.8 relative error), or `TransformerNUFFT` raises a clear error on non-square pixel scales.
Review-minutes: 3
Unattended: ready
Verified: 2026-12-08 8d0e5bf1 (PyAutoArray)
Lane: any
Source: independent review of the PyAutoArray#707 branch (shift 2026-11-26-pm), PRE-EXISTING on main.

`autoarray/operators/transformer.py` `TransformerNUFFT.__init__` builds `pixel_scale_rad` from `self.grid.pixel_scales[0]`
and uses it for both `self._x` (columns) and `self._y` (rows), so non-square pixels give wrong visibilities, dirty images and
mapping-matrix transforms. Fix: scale `_x` by the x pixel scale (`pixel_scales[1]`) and `_y` by the y pixel scale (and the
origin offset of #707 per axis), or refuse non-square pixel scales; add a NUFFT-vs-DFT parity test on a non-square mask.
