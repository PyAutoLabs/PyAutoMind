# Simulating via deflections fails in small-datasets mode

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- ci-smoke
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: glance
Witness: via_deflections_and_galaxies_from runs with PYAUTO_SMALL_DATASETS=1 for imaging and interferometer; output with the mode off is bit-identical.
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-12-24

With `PYAUTO_SMALL_DATASETS=1`, `SimulatorImaging._image_via_deflections_from` (`@PyAutoLens/autolens/imaging/simulator.py`) raises `ValueError: cannot reshape array of size 100 into shape (100,4)` for a 10x10 deflection map. It works with the mode off.

It builds its grid with `over_sample_size=1` and one point per pixel, but the mode gives the grid's `over_sampler` a size of 2. `@PyAutoLens/autolens/interferometer/simulator.py` has the same code; that one was read, not run.

Same cause as the source-plot bug fixed in PyAutoArray#783, which shows one way to fix it.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
