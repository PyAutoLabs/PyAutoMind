- completed: 2026-12-25
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/924 (merged 80903defd0)
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/924
- approved: merged on the human's message in chat, "yes prm on all"
- shift: cloud Growth run, https://github.com/PyAutoLabs/PyAutoMind/issues/665
- summary: critical curves on a grid not centred on (0, 0) are the curves of the centred grid, shifted.
- witness: met.

## Original prompt

# Critical curves are cut short on a grid not centred on (0, 0)

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a 6x6 arcsec grid with origin (2.5, 2.5) and a lens at its centre gives the same critical curve, shifted, as the grid and lens at (0, 0); centred grids are bit-identical.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-24

`evaluation_grid` (`@PyAutoGalaxy/autogalaxy/operate/lens_calc.py`) places its grid at `zoom.offset_scaled`, which is relative to the mask's centre and leaves out `mask.origin`. A grid which is itself centred away from (0, 0) is therefore evaluated around (0, 0).

Measured 2026-12-24: 6x6" grid with origin (2.5, 2.5) and a lens at (2.5, 2.5). The critical curve is silently cut at 2.975", when it should reach 3.56" in y and 3.85" in x.

`Grid2D.from_extent` grids fail in the same way, because their origin is recorded as (0, 0). PyAutoLens's `critical_curve_grid_from` (point and weak lensing plots) builds such grids.

`test_evaluation_grid.py` currently pins `origin == zoom.offset_scaled`, so that test needs a deliberate change. This is not the mask-offset bug fixed in PyAutoArray#786: it is the same with and without that fix.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
