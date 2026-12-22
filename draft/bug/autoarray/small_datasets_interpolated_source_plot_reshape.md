# Interpolated source plot fails to reshape under PYAUTO_SMALL_DATASETS

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Difficulty: small
Autonomy: safe
Priority: low
Status: formalised
Consequence: glance
Witness: `autolens_workspace/scripts/multi_dataset/features/wavelength_dependence/pixelization.py` under the smoke profile logs no "Could not plot the source-plane via the Mapper"
Filed: 2026-12-22

Under the smoke profile (`PYAUTO_SMALL_DATASETS=1`), `interpolated_reconstruction_from` in `autoarray/plot/inversion.py` raises `ValueError: cannot reshape array of size 640000 into shape (400,400)`. `plot_mapper` catches it and logs a warning, so the source panel is missing and nothing fails. With full datasets the same script plots correctly.

The image has four values per pixel of the 400 x 400 grid, which is built with `over_sample_size=1` and `respect_small_datasets=False`. Suspected, not confirmed: small-dataset mode still changes the grid's over-sampling. Seen 2026-12-22 while building joint inversion phase 7, for a Delaunay mesh; other meshes were not checked.
