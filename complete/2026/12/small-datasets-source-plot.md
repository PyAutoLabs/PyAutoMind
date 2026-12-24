## small-datasets-source-plot
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/783 (merged e9b3b7aaba)
- approved: cloud Growth run of 12 bugs, launched by the human 2026-12-24; merged on the human's message "merge the green PRs in the right order"
- review: by the orchestrating session, not a separate review agent; CI green. Before merging, the 15 PRs of the run were merged together and all four library suites run: PyAutoArray, PyAutoGalaxy (3791) and PyAutoLens (1657) passed with no failure; PyAutoFit had only the 18 failures main has in that container. The merged mains equal the tested trees.
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/783
- summary: The interpolated source plot no longer fails to reshape under PYAUTO_SMALL_DATASETS. The witness workspace script was not run (not in the session); a direct plot_mapper script was used. Same cause elsewhere, filed: draft/bug/autolens/simulate_via_deflections_fails_in_small_datasets_mode.md.

## Original prompt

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
