# The point-source log likelihood is NaN just before two images merge, with the certified solver

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- point-source
Difficulty: medium
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: the reproduction below gives a finite log likelihood at every model where the solver returns four images, and the cluster and point-source tests are unchanged.
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-27

As the source nears the caustic, two images of magnification about 17,600 merge and vanish. In the last 6e-7 of the slice before that, the certified solver still returns four images but the log likelihood is NaN. On the near side it is -141, and beyond the crossing -721.

The strip is very thin: none of 256 prior draws landed in it. The cause was not looked for.

The point-source cell still uses the triangle solver by default. That solver puts steps of up to 0.16 in the log likelihood, which the certified solver removes, so this matters if the default changes. The cluster likelihoods already use the certified solver; whether they can reach such a strip was not tested.

Reproduce, in autolens_profiling: `python scripts/misc/hazards/point_source_image_loss.py --witness results/misc/hazards/point_and_cluster_properties/point_certified.json --output out.json`

Evidence: PyAutoLabs/autolens_profiling#598, `wiki/research/adaptation_point_and_cluster_properties.md`.

Source: cloud Adaptation shift, 2026-12-27.
