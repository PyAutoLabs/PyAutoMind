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
