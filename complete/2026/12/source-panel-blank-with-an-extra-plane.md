- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/989
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

One of seven fixes in PyAutoLens#989, merged on 2026-12-26 on the human's word in chat. Its pending release is tracked in `galaxy-model-visibilities-drop-ordinary-light.md`.

- **What changed:** the source panel finds the pixelization from its galaxy, not by counting planes.
- **Witness met:** new tests cover a three-plane tracer with a pixelization only in the last plane, and fail without the fix.
- **Left, not filed:** a hand-made fit whose galaxies were copied gets a blank panel; `subplot_detection_fits` always draws plane 1 as the source; `result.py` picks the wrong mapper with two pixelized galaxies in one plane (by reading).

## Original prompt

# The pixelized source panel is blank when there is an extra plane between lens and source

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- visualization
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: for a three-plane tracer with a pixelization only in the last plane, the source panel draws the reconstruction in imaging and interferometer fits; two-plane panels are unchanged.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-26

The source panel picks its mapper as `mapper_list[plane_index - 1]`, which assumes every plane behind the first has one. With a mass-only plane between lens and source there is one mapper and the index is 1. The `IndexError` is caught, so the panel is blank with the warning "list index out of range".

The lines are `autolens/imaging/plot/fit_imaging_plots.py:164` and `:203`, and `autolens/interferometer/plot/fit_interferometer_plots.py:146`. At line 203 the same error silently turns off the interpolated view.

Reproduced on `main` (0309492035d2) for imaging, with a perturber at z=0.7 between z=0.5 and z=1.0. The interferometer copy was read, not run. `autolens/lens/mappings.py:285` already handles the single-mapper case.

Related: the deferred Remodelling finding to share the two `_plot_source_plane` copies waits on this fix.

Source: cloud Remodelling shift, 2026-12-26; filed at the human's request.
