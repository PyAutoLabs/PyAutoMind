# EP starts priors tied across paths at their own width

- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1866
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1867
- merged: 2026-12-17, on the human's "Merge when green"
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1867

### What shipped
- `AbstractDeclarativeFactor.prior_counts` counts a prior once per factor, not once per path. One centre shared by 20 Gaussians started with a cavity 4.47 times too wide (base space), and its first update raised `ProjectionException`.
- Exposed by PyAutoFit#1862: before it, Nautilus ignored the cavity.
- Two Euclid-like lenses, two sweeps: before, 2 of 4 updates succeeded (1.045 +- 0.407); after, 4 of 4 (0.914 +- 0.404); exact product 0.933 +- 0.430.

### Still running
- The five-lens pilots of `stars_dm_slope_hst` (RAL 422662, 422663) use this code from a private copy.

## Original prompt

# EP starts priors tied across paths far too wide, so the first sweep fails

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- graphical-ep
- priors
Difficulty: small
Autonomy: supervised
Priority: high
Status: active
Filed: 2026-12-17
Issued: 2026-12-17
Consequence: glance
Witness: for a model with one UniformPrior tied across 20 components, the first EP cavity equals the prior. Fails on bbe44f5a2.
Review-minutes: 5
Unattended: no
Lane: any

## What happened

`prior_counts` counted a prior once per path, not once per factor, so a source centre shared by 20 Gaussians
started EP with a cavity 4.47 times too wide (base space). Samples landed on the prior limits and the first update
of every such factor raised `ProjectionException`. Hidden until PyAutoFit#1862, because Nautilus ignored the cavity.
Found in `Science/active/stars_dm_slope_hst`, in a two-lens check before rerunning its EP pilots.
