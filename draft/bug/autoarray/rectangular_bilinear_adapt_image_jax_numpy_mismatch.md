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

Found during joint-inversion phase 7b (2026-12-23). A fit using `RectangularBilinearAdaptImage` gives a different log
evidence under JAX than under NumPy: 0.0009 for an ordinary single-dataset fit before 7b, and 0.0136 for a joint fit of
three exposures after it. The other four rectangular meshes agree to about 1e-10 on the same data, including
`RectangularRTUAdaptImage`, so adapting to an image is not by itself the cause.

Find where the two backends first differ (the mesh weight map, the CDF transform or the mappings) and make them agree,
or explain the difference. The cause has not been investigated.
