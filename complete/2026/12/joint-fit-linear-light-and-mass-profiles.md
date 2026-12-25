- completed: 2026-12-25
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/985 (merged dd34220c4a), https://github.com/PyAutoLabs/PyAutoGalaxy/pull/925 (merged 11f90fbd34), https://github.com/PyAutoLabs/PyAutoFit/pull/1898 (merged e9afb070b7)
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/985
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/925
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1898
- approved: merged on the human's message in chat, "prm on all three"
- shift: cloud Growth run, https://github.com/PyAutoLabs/PyAutoMind/issues/665
- summary: joint imaging fits accept `al.lmp_linear.*` profiles. The result of such a fit now keeps the mass that was fitted: the human ruled that the mass uses the fixed intensity from the light stage, not the solved one, which a result's tracer had used for both. `lmp_linear.SersicCore` fits change, because their mass ignored the fixed intensity and used 1.
- also shipped: `dPIEPotential` deflections are now the gradient of its potential (PyAutoGalaxy#925). They change by up to 16% at `ell_comps=(0, 0.3)`; the convergence was already right.
- witness: met. Every dataset shares one mass, each band solves its own intensity, and JAX equals NumPy.
- old results: a `tracer.json` saved from an `lmp_linear` fit before this has the wrong mass. Rebuild the fit from its samples.
- not checked: a full SLaM light-dark run; the PRs had no separate review.

## Original prompt

# Joint imaging fits refuse every linear light-and-mass profile

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- multi-band
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a joint fit of two datasets with an al.lmp_linear.Sersic lens passes joint_model_check and gives a finite likelihood, equal under NumPy and JAX.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-24

`joint_model_check` (`@PyAutoLens/autolens/imaging/model/joint/model_check.py`) raises for any joint model with an `al.lmp_linear.*` profile, even when the datasets are built with `base.copy()`:

> The lens model parameter galaxies.lens.mass.pytree_token differs between datasets 0 and 1: ... is 0 and ... is 2.

`pytree_token` is a counter which is unique to each object, not a model parameter. Reproduced 2026-12-24.

PyAutoLens#982 adds `BOOKKEEPING_NAMES`, the attributes the check skips. Adding `"pytree_token"` to it makes this model pass the check (tried). Whether the fit itself then works was not tried: check that too, and that each dataset solves its own intensity while the mass stays shared.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.

## Update, 2026-12-25

Fixed in PyAutoLabs/PyAutoLens#985 (open), which needs PyAutoLabs/PyAutoFit#1898 and PyAutoLabs/PyAutoGalaxy#925 (open) merged first. The human ruled that the mass uses the fixed intensity from the light stage, not the solved one; PyAutoGalaxy#925 makes a result's tracer do so. Close this prompt when PyAutoLens#985 merges.
