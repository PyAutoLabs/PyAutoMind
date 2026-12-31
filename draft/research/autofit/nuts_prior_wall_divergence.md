# BlackJAXNUTS and prior support — divergence, not lane death

Type: research
Target: autofit
Repos:
- PyAutoFit
Themes:
- samplers
Difficulty: medium
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Filed: 2026-12-21 (from PyAutoFit#1888 / #1889, the prior-exit coverage audit)

## What this is

The prior-exit coverage audit (PyAutoFit#1888, PR #1889) recorded `BlackJAXNUTS` as
out of scope: it targets the PHYSICAL log posterior from a physical start, so a
trajectory that leaves a `UniformPrior` box meets a `-inf` log posterior. That is a
**divergence** (the proposal is rejected, the step is wasted) rather than the dead
lane the multi-start gradient searches suffer, so `ClipperPriorBox` is the wrong
shape of fix.

## What to find out

- How often NUTS trajectories diverge on prior walls on `imaging/mge` hst
  (divergence rate vs step size, at 2+ seeds), and whether adaptation shrinks the
  step size to cope (which would cost efficiency, not correctness).
- Whether stepping in an unconstrained space (`BijectorLogit`-style transform with
  its log-Jacobian) is the right remedy, as in standard HMC practice.

## Out of scope

- Any default change.

## Tested 2026-12-29: not finished, one chain is missing

By the Adaptation shift of 2026-12-29 (PyAutoLabs/autolens_profiling#603, `wiki/research/adaptation_nuts_prior_walls.md`), on Euclid and not HST. The outcome is **unclear**, because one of the eight counted chains did not finish.

- **No wall near (the shipped cell):** 0 of 400 kept draws diverged. The nearest wall is over 100 standard deviations away.
- **A wall put through the best fit:** 388 of 400 kept draws diverged at it in physical space, and 0 of 400 in logit space.
- **The step size** at the wall was below half in one of two chains, so that part is unclear too.
- **Against a logit default:** with no wall near, one logit chain was 6 to 8 times less efficient.

**Next:** run the missing chain (`shipped`, logit, seed 11; about 10 minutes of one core) with `scripts/imaging/mge/nuts_prior_walls.py`, then `nuts_prior_walls_verdict.py`, and apply the committed rule. If it says yes, the change to consider is an optional `bijector` for `af.BlackJAXNUTS`, off by default. The fault in `BijectorLogit` is fixed (`complete/2026/12/bijectorlogit-inside-the-box.md`).

**A second lead, not tested:** blackjax pulls every variance of its metric towards 0.001. Six parameters here have standard deviations of 0.0004 to 0.002, so the metric may be mostly that floor. Rescaling the parameters may help the shipped cell more than any treatment of walls.
