- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1919
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1919

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** MultiStart moves a step which leaves the valid models back inside, BFGS and LBFGS get a smooth penalty beyond a magnitude of 0.999, and NUTS and SMC reject invalid models.
- **Note:** MultiStart: every model with an elliptical profile has a new identifier. A MultiStart search which cannot keep its models valid raises an error (human, 2026-12-30: "stop"). Left over: `draft/bug/autofit/three_limits_of_gradient_searches_with_invalid.md`.

## Original prompt

# Keep every gradient search inside the valid models, by search type

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
- PyAutoGalaxy
Themes:
- jax-gradient
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-29
Consequence: judge
Witness: tests of a model whose likelihood rises towards an `ell_comps` magnitude of 1 show that MultiStart, LBFGS and BFGS each finish at a valid model, and that NUTS and SMC store no sample beyond the limit with weight; all fail on main.
Review-minutes: 8
Unattended: ready
Lane: any

BFGS, LBFGS, MultiStart, NUTS and SMC can go to, and finish at, a model which a class declares invalid (`__model_valid__`), for example elliptical components with a magnitude of 1 or more. The likelihood is flat there, so the gradient does not bring them back, and the result cannot be loaded.

## Decision (human, 2026-12-29)

Option A of five: treat each type of search differently.

- **MultiStart:** move the point back to the nearest valid model. `ClipperPriorBoxJoint` in `autofit/non_linear/clipper.py` does this for the classes which declare `__model_ball_constraints__`; it is off by default and becomes the default.
- **LBFGS and BFGS:** a smooth penalty near the limit. scipy bounds cannot express a disk, so these searches refuse the clipper for such a model today.
- **NUTS and SMC:** reject the point, as the nested samplers do.

Not chosen: reject everywhere (minimizers get stuck), a penalty everywhere (changes the posterior of the samplers), other parameters (changes priors and existing results), leave as is with a warning.

## Notes for the plan

- Start after the PyAutoFit and PyAutoGalaxy PRs of the cloud Growth shift of 2026-12-29 are merged (PyAutoLabs/PyAutoMind#675): they add `__model_valid__`.
- Choose the strength of the penalty from a measurement, and show that it does not move a best fit which is well inside the limit.
- Another default clipper changes the identifier of MultiStart fits, so finished ones start again when rerun. Results change for LBFGS and BFGS fits which reach the limit. Say both in the PR.
- The clipper keeps a magnitude of 0.999, and `__model_valid__` allows below 1: check that a clipped point is always valid.
- These choices come from reading the code. The options were not measured against each other.

Source: cloud Growth shift of 2026-12-29. Replaces `draft/research/autofit/how_gradient_searches_treat_invalid_models.md`.

<!-- formalised by the Intake (Conception) Agent on 2026-12-29 from file:/tmp/claude-0/s/144179865618/scratchpad/intake_in.md -->
