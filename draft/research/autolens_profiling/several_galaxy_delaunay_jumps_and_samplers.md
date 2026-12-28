# Do the large Delaunay jumps with several galaxies disturb a nested sampler?

Type: research
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the jumps are measured at the exact truth and at a second ordinary point, and a Nautilus fit of the several-galaxy Delaunay cell is compared over at least 5 seeds with the same fit on a fixed triangulation, in evidence and in the lens parameters.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-28

In the several-galaxy Delaunay likelihood (HST) the log likelihood jumps by 4 to 53, with a median of 19, between models that are the same to 2e-11. All 12 jumps followed are one edge of the triangulation flipping. For one lens the largest reported was 2.6, for a group 3.4.

A jump of 0.1 does not matter to nested sampling. One of 19 may. That was not tested, and why the jumps are larger here is not known.

## Do

1. Measure them at the exact truth. That run was planned but got no core. If they are small there, the best fit is hardly affected.
2. Find why they are larger than for one lens: HST resolution, or having two lenses. Run one lens at HST.
3. Only then the sampler comparison.

Another session is working on the jumps of the natural-neighbour mesh (`draft/research/autoarray/delaunaynn_likelihood_steps_from_split_areas.md`). Read its result first.

Source: cloud Adaptation shift, 2026-12-28 (PyAutoLabs/autolens_profiling#602). Note: `wiki/research/adaptation_multi_galaxy_pixelized_properties.md`.
