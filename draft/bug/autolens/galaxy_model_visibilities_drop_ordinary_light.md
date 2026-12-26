# Interferometer fits drop a galaxy's ordinary light from its model visibilities when it also has linear light

Type: bug
Target: PyAutoLens
Repos:
- PyAutoGalaxy
- PyAutoLens
Themes:
- interferometer
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: for a galaxy with one ordinary and one linear light profile, the values of `galaxy_model_visibilities_dict` sum to `model_data` in both libraries, and its peak signal-to-noise matches the same light written as ordinary profiles.
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-26

`galaxy_model_visibilities_dict` returns `{**ordinary, **linear}`, so a galaxy in both dictionaries keeps only its linear part. Its docstring says it is the sum. The lines are `autolens/interferometer/fit_interferometer.py:490` and `autogalaxy/interferometer/fit_interferometer.py:802`.

Reproduced on `main` (PyAutoLens 0309492035d2) with an ordinary Sersic plus a linear Sersic in the lens and an ordinary source:

- `model_data` peaked at 1850.5; `model_data` minus the sum over galaxies peaked at 1546.5.
- The lens's `galaxy_signal_to_noise_map_dict` entry was all zeros. The same light as ordinary profiles peaked at 5431.9.

What it affects: `model_visibilities_of_planes_list`, `model_visibilities_of_galaxies_list` and `galaxy_signal_to_noise_map_dict`, which sets up the S/N adapt images of later pixelized fits (`autogalaxy/analysis/result.py:143`). The fit's own `model_data` is correct. Imaging fits are correct.

PyAutoLens 61458487 fixed the same fault for `galaxy_image_dict` with `_galaxy_image_dict_with_linear_reconstruction`, and missed this. A galaxy with ordinary light and a pixelization should be checked too; that case was not run.

Source: cloud Remodelling shift, 2026-12-26; filed at the human's request.
