# Should the gradient check also fail on jumps in the likelihood?

Type: research
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- gradients
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: every likelihood that passes the gradient check has a step hunt beside it, and a note tells the human how many hide jumps and what adding the hunt costs.
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-27

Asked whether a pass should also require no jumps, the human said: "ideally no but I guess investigate it" (2026-12-27, in chat).

The check passes on RTU (`RectangularRTUAdaptImage`), yet its log likelihood jumps by 2.8 between two almost identical models. The check needs only three step sizes in a row to agree, and small ones do not reach the jump.

A first look, the same evening:

- 12 of the 77 stored gradient checks pass: six likelihoods, each on CPU and GPU.
- Smoothness checks exist for five of the six, and found no jump: cluster source plane, group MGE, several-galaxy MGE, weak lensing, and the point source in the source plane (which has spikes). The harder several-galaxy MGE has none.
- So the only known passes that hide jumps are RTU and the uniform mesh, from the shift. Neither is among the stored checks.
- The stored finite differences cannot settle it alone. At coarse steps a jump and strong curvature look the same: a simple rule flagged likelihoods known to be smooth.

Suggested: leave pass and fail as they are, and record the largest jump from a step hunt (`scripts/misc/hazards/step_hunt.py`) beside each result, so that a pass with jumps can be seen.

Evidence: PyAutoLabs/autolens_profiling#598, `wiki/research/adaptation_gradient_rectangular.md`.

Source: cloud Adaptation shift, 2026-12-27.
