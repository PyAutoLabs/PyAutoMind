# Should PyAutoFit's Dynesty take more than 5 walk steps by default?

Type: research
Target: autofit
Repos:
- PyAutoFit
- autofit_inference
Themes:
- samplers
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the ln Z error and the evaluations of DynestyStatic on `gaussian_x3_blend` are known for 5, 30 and 100 walk steps at the same number of live points, and the human has decided the default of `walks`; the code and `docs/cookbooks/search.md` show the same value.
Review-minutes: 6
Unattended: ready
Lane: any
Filed: 2026-12-29

PyAutoFit sets `walks=5` for Dynesty. dynesty's own rule for a random walk is 20 plus the number of free parameters. `docs/cookbooks/search.md` shows `walks=25, facc=0.5`, where the code has 5 and 0.2.

On the blended three Gaussians (10 parameters), Dynesty with 5 steps mostly gets ln Z wrong:

| DynestyStatic | Accepted | Mean ln Z error | Scatter | Evaluations, median |
|---|---:|---:|---:|---:|
| 200 live points, 5 steps | 3 of 15 | -3.3 nat | 4.9 nat | 64 thousand |
| 400 live points, 30 steps | 10 of 15 | +0.1 nat | 1.1 nat | 705 thousand |

**Not separated:** the test changed both values, so how much comes from the steps is not known. Test that first, with the live points fixed.

**The human decides** the default. `walks` is part of the search identifier, so unfinished Dynesty fits would no longer resume into their folders. More steps also cost more evaluations: about 11 times more here, with twice the live points. Nautilus passes the same problem on 50 of 50 seeds with 19 thousand.

PyAutoFit#1917 changes the same files, so wait for it.

Source: cloud Adaptation shift, 2026-12-29 (PyAutoLabs/autofit_inference#29). Note: `wiki/research/adaptation_dynesty_settings_blend.md`.
