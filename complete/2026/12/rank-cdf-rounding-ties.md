## rank-cdf-rounding-ties
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/781
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/782
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/782
- epic: joint-inversion
- repos: PyAutoArray

- **Cause:** a lens which is exactly symmetric about a grid axis traces mirrored pixels to equal coordinates. Border relocation separates a few of them by about 4e-16, and not the same ones in NumPy and JAX. The rank CDF stepped by a whole pixel's weight across that gap. The bug was reported for `RectangularBilinearAdaptImage`; `RectangularBilinearAdaptDensity` had it too.
- **Fix:** coordinates within 1e-12 are put back on one shared coordinate before the CDF is built (`_tied_coordinates_shared_from`). JAX and NumPy agree to 1e-9 for symmetric lenses, where they differed by up to 8e-3.
- **What changes:** nothing for lenses without an exact symmetry (transforms bit-identical for 60 random lenses). At most 0.005 in log evidence for exactly symmetric lenses, in the fits tested.
- **Trap:** the approved plan also gave the points of a tie one shared CDF value in the Density mesh, as in the Image mesh. The full suite caught that it made mesh magnifications on an unlensed grid about 3.5 times less accurate, so the rank staircase was kept and is now pinned by a test.
- **Known, not changed:** the evidence of the Density mesh is noisy at exactly symmetric lenses (about 0.07 rms at steps of 2e-6 in the Einstein radius), as before, because of that staircase.
- **Known, not changed:** JAX moves a free ellipticity or shear of exactly zero by 1e-8 (`_nudge_off_origin`), which changed the evidence of a tiny test dataset by up to 0.02 at the prior medians.
- **Not run:** no independent review.

## Original prompt

# RectangularBilinearAdaptImage: JAX and NumPy give different log evidences

Type: bug
Target: autoarray
Repos:
- PyAutoArray
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Epic: joint-inversion
Filed: 2026-12-23
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/781

Found during joint-inversion phase 7b (2026-12-23). A fit using `RectangularBilinearAdaptImage` gives a different log
evidence under JAX than under NumPy: 0.0009 for an ordinary single-dataset fit before 7b, and 0.0136 for a joint fit of
three exposures after it. The other four rectangular meshes agree to about 1e-10 on the same data, including
`RectangularRTUAdaptImage`, so adapting to an image is not by itself the cause.

Find where the two backends first differ (the mesh weight map, the CDF transform or the mappings) and make them agree,
or explain the difference. The cause has not been investigated.

## Cause and approved plan (2026-12-24)

It needs a lens which is exactly symmetric about a grid axis. Mirrored pixels then trace to equal coordinates, border relocation separates a few of them by up to 4e-16, and not the same ones in NumPy and JAX. The rank CDF steps by a whole pixel's weight across that gap. The weight map and the mappings are otherwise the same in both backends. `RectangularBilinearAdaptDensity` has the same defect (up to 0.008).

The human approved fixing both Bilinear meshes in their own PR. Coordinates within 1e-12 are put back on one shared coordinate before the CDF is built. Fits without an exact symmetry do not change. For exactly symmetric lenses the evidence changes by at most 0.005 in the fits tested.

The approved plan also gave the points of a tie one shared CDF value in `RectangularBilinearAdaptDensity`. That was dropped: it made mesh magnifications on an unlensed grid about 3.5 times less accurate, and changed the evidence of a symmetric lens by several nats.

Found on the way, not changed: JAX moves a free ellipticity or shear of exactly zero by 1e-8 (`_nudge_off_origin`), which changed the evidence of a tiny test dataset by up to 0.02 at the prior medians.
