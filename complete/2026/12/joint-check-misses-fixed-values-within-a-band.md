- completed: 2026-12-25
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/924 (merged 80903defd0)
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/924
- approved: merged on the human's message in chat, "yes prm on all"
- shift: cloud Growth run, https://github.com/PyAutoLabs/PyAutoMind/issues/665
- summary: the joint model check raises when fixed regularization, mesh or linear light values differ between datasets of one band. Other fixed profiles may still differ.
- witness: met.

## Original prompt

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
