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
