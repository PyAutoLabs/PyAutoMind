- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1901
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1901

One of five changes in PyAutoFit#1901, merged on 2026-12-26 on the human's word in chat. The `pending-release` line above covers all five.

- **What changed:** one rule for `check_for_convergence` and `check_size` covers running and resuming, and Zeus counts all its steps rather than those of its last chunk.
- **Witness met:** an Emcee run of 3000 steps, interrupted at 1000 with checking off, reaches 3000 (it stopped at 1000). Zeus asked for 1500 reaches 1500 (it stopped at 500). A converged chain still stops when checking is on.
- **For users (release note):** resumed runs take a different number of steps. A fresh Zeus run can also stop earlier if `iterations_per_full_update` is no larger than `check_size`.
- **Left, not filed:** Zeus does not check `maxcall` when it resumes (by reading).

## Original prompt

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
