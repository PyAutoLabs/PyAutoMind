# The joint model check misses fixed values which differ within a band

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- multi-band
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: two datasets of one band with fixed regularization coefficients 1 and 100 raise, naming the parameter and both values; equal fixed values still pass.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-24

`joint_model_check` (`@PyAutoGalaxy/autogalaxy/imaging/model/joint/model_check.py`) compares only free parameters. Datasets of one band share the regularization of the band's reference dataset, but two whose `Constant` coefficients are fixed at 1 and 100 pass the check (reproduced 2026-12-24). By the same rule, a fixed source `sersic_index` which differs within a band also passes.

PyAutoLens#982 compares fixed values for the lensing part of the model, and shows the style of error to use.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
