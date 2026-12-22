# Joint fits: one fit_combined.png instead of joint_source.png

Type: feature
Target: autolens
Repos:
- PyAutoGalaxy
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: a joint fit writes `fit_combined.png` with one row per dataset and a single source panel at the top right, and no `joint_source.png`
Unattended: ready
Lane: any
Epic: joint-inversion
Filed: 2026-12-22
Issued: 2026-12-22

From the human's Eyes review of the phase 4a figures (autolens_visualization#26):

> Yes, add fit_combined.png for joint fits with the 3 suggestions you made. I think we should remove joint_source.png in favour of this, with just one source panel in the top right (no point repeating stuff and having one source for all makes it clear its a joint fit for users).

> oh I think we should move source reconstructions to the right most panel for the multi band subplot too

The three suggestions: name each dataset in a legend; one symmetric colour scale for every normalized residual panel; a chi-squared column in place of the repeated source plane.

## Changes
- PyAutoGalaxy and PyAutoLens `VisualizerImagingJoint`: write `fit_combined.png`, one row per dataset, with the shared source once at the top right. Remove `joint_source.png`.
- PyAutoLens `subplot_fit_combined` and `subplot_fit_combined_log10` (multi-band factor graphs): the source plane column moves to the far right. Each row keeps its own source.
- The other approved figure fixes: `footprints.png` draws thin mask outlines with the legend outside the data; the `inversion_joint.png` mesh panel draws the triangles; normalized residual colour bars are labelled in sigma.
