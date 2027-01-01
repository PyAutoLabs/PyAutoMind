- completed: 2027-01-01
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/942
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/942

Ruled by the human on 2026-12-31 ("yes", one default; 0.025 confirmed with "3 yes that's fine"). Merged on the human's `/prm`. Reviewed by a separate agent.

- **What changed:** all 15 cored profile classes have a default `radius_break` of 0.025, which model fits already used.
- **For users:** a cored profile made by hand without `radius_break` is brighter as a whole (1.05, 1.36 and 2.12 times at a Sersic index of 1, 2 and 4, for an effective radius of 0.6), and the deflections of the mass versions grow by about the same. Free cored profiles in a model fit are unchanged. A model with a fixed cored profile made by hand gets a new identifier, so its fit starts again.
- **Not done:** the guides which quote old values, `draft/docs/autolens_workspace/linear_light_profile_guides_quote_old_values.md`.

## Original prompt

# Give every cored light profile one default radius_break, 0.025

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: every `SersicCore` and `ExponentialCore` class, in `lp`, `lp_linear`, `lp_snr`, `lmp` and `lmp_linear` and their spherical forms, has a `radius_break` of 0.025 when built with defaults, equal to that of its `af.Model`; a test compares the two for each class.
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-12-31

**Decided by the human, 2026-12-31:** one default for all. The value was not named. 0.025 is proposed, for the reason below.

Checked on the branch of PyAutoGalaxy#939, for all 13 cored classes:

| | Built by hand | As an `af.Model` |
|---|---|---|
| `lp.SersicCore` | 0.025 | 0.025 |
| the other 12 | 0.01 | 0.025 |

The models take 0.025 from the prior configs. So 0.025 changes no model-fit, and makes a profile built by hand agree with the fitted one. Today a dataset simulated with `lp.SersicCore` and fitted by hand with `lp_linear.SersicCore` uses two different cores.

**What changes:** image, mass and likelihood of 14 classes (the 12, `mp.SersicCore` and `mp.SersicCoreSph`) when built by hand without a `radius_break`. autolens_workspace has about 40 such calls, of which few set it, so check the guides which quote values. The November refactor kept the difference on purpose, so that no result changed: say in the PR that this one does.

Source: cloud shift 2026-12-31-pm, work on PyAutoGalaxy#939.

**Built on 2026-12-31, in PyAutoGalaxy#942, waiting for CI and `/prm`:** branch `claude/quirky-mayer-ohrtpo`, head 23366b3f2. Do not start it again. Independently reviewed, clean. The PR must say:
- `intensity` is the value at the break radius, so the whole profile changes, not only its core. From 0.01 to 0.025, at an effective radius of 0.6, the image is 1.05, 1.36 and 2.12 times brighter for a Sersic index of 1, 2 and 4, and the deflections of the mass versions grow by about the same.
- Free cored profiles in a model fit keep their identifier. A model with a fixed cored profile made by hand without `radius_break` gets a new one, so its fit starts again.
