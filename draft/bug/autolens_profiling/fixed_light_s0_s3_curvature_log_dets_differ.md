# The fixed lens light scripts stop: two systems that should match have different log determinants

Type: bug
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- inversion
Difficulty: medium
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: the command below runs past the mapper-block check with `--pins fp64`, and a note says which change made the two systems differ.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-27

`fixed_light_library.py` compares the source part of `F + λH` with the lens light free (S0) and fixed (S3). The two should be the same matrix. On Euclid with the rectangular mesh they are not, and the script stops:

`python scripts/imaging/pixelized/fixed_light_library.py --mesh rectangular --instrument euclid --dataset euclid`

`log_det_curvature_reg`: S0 2993.52, S3 3085.71 (3 % apart, limit 1e-6). `fixed_light.py --mesh rectangular --instrument euclid` stops the same way, at 9 %.

`main` of 2026-12-27 does this with the libraries from before and after PyAutoArray#797, so that is not the cause. The log determinant of `λH` alone agrees exactly. Not looked for: the cause, or whether the other meshes and instruments do it.

Source: found while fixing the CI of PyAutoLabs/autolens_profiling#598, 2026-12-27.
