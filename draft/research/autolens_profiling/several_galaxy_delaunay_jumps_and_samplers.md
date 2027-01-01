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

The joint likelihoods of several datasets jump too (measured 2027-01-01, one lens). All 15 jumps followed are one edge flipping, and holding the triangulation leaves at most 2e-6:

| Largest jump | Colour-regularized, two bands | Same wavelength |
|---|---:|---:|
| Anywhere looked | 181 | 7.4 |
| Near a good model | 3.9 | 0.13 |

So the colour likelihood is the second candidate for step 3. Numbers: `results/misc/likelihood_breakdown/multi_dataset_joint_one_factorization_2026_12_31/README.md` in autolens_profiling.

## Do

1. Measure them at the exact truth. That run was planned but got no core. If they are small there, the best fit is hardly affected.
2. Find why they are larger than for one lens: HST resolution, or having two lenses. Run one lens at HST.
3. Only then the sampler comparison.

The jumps of the natural-neighbour mesh were looked at in `complete/2026/12/delaunaynn-smooth-options.md`. Read it first.

Source: cloud Adaptation shift, 2026-12-28 (PyAutoLabs/autolens_profiling#602). Note: `wiki/research/adaptation_multi_galaxy_pixelized_properties.md`.
