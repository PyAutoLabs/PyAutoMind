# A resumed Emcee or Zeus run stops early even with convergence checking off

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- sampler
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: an Emcee run of 3000 steps interrupted at 1000, with `check_for_convergence=False`, reaches 3000 steps when resumed; with checking on, a converged chain still stops.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-26

On resume, `autofit/non_linear/search/mcmc/emcee/search.py:202` and `zeus/search.py:201` set `iterations_remaining = 0` when `samples.converged` is true. Neither looks at `auto_correlation_settings.check_for_convergence`. The sampling loop does check it, and also requires `iteration > check_size`.

Reproduced for Emcee on `main` (13fa2013ce91): 20 walkers, `nsteps=3000`, checking off. An uninterrupted run took 3000 steps. A run interrupted at 1000 did no more steps when resumed. The test used loose thresholds (`required_length=20`, `change_threshold=0.2`).

Zeus has the same code but was not run, because `zeus-mcmc` was not installed.

Related: the approved Remodelling finding to share the Emcee and Zeus burn-in and thinning rule touches the same two files.

Source: cloud Remodelling shift, 2026-12-26; filed at the human's request.
