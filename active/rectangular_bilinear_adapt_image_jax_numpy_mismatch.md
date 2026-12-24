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

The human approved fixing both Bilinear meshes in their own PR: coordinates within 1e-12 are tied, and every point of a tie takes the CDF of the whole tie. Fits without an exact symmetry are bit-identical. For exactly symmetric lenses the evidence changes, by 3.8 in one `RectangularBilinearAdaptDensity` test and by less than 0.001 for `RectangularBilinearAdaptImage`.

Found on the way, not changed: JAX moves a free ellipticity or shear of exactly zero by 1e-8 (`_nudge_off_origin`), which changed the evidence of a tiny test dataset by up to 0.02 at the prior medians.
