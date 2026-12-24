## mcr-helpers-traced-inputs
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/919 (merged ad6365822f)
- approved: cloud Growth run of 12 bugs, launched by the human 2026-12-24; merged on the human's message "merge the green PRs in the right order"
- review: by the orchestrating session, not a separate review agent; CI green. Before merging, the 15 PRs of the run were merged together and all four library suites run: PyAutoArray, PyAutoGalaxy (3791) and PyAutoLens (1657) passed with no failure; PyAutoFit had only the 18 failures main has in that container. The merged mains equal the tested trees.
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/919
- summary: The Ludlow and Duffy mass-concentration helpers can be traced by JAX over any of their inputs. A fourth helper has the same fault, filed: draft/bug/autogalaxy/radius_at_200_arcsec_fails_with_traced_redshift.md.

## Original prompt

# The Ludlow and Duffy mass-concentration helpers fail under JAX when only…

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: A named test jits each helper over each input by itself and matches NumPy, or the helper states which inputs cannot be traced.
Review-minutes: 9
Unattended: ready
Lane: any

Measured on 2026-12-24 with jax 0.12.2 on PyAutoGalaxy f50d9dd5, jitting over one input with the rest fixed numbers:

- `mcr_util.kappa_s_and_scale_radius_for_ludlow`: `mass_at_200` works. `scatter_sigma`, `redshift_object` and `redshift_source` raise a tracer error, because the backend is chosen from the mass only. A model with a fixed mass and free scatter would hit this.
- `mcr_util.kappa_s_and_scale_radius_for_ludlow_gnfw`: by reading, not run, it chooses from the mass and inner slope only.
- `mcr_util.kappa_s_and_scale_radius_for_duffy`: every input fails, including the mass. It never passes `xp`.

These are errors, not wrong numbers. Check first whether the Ludlow concentration supports a traced redshift, and whether Duffy is meant to be NumPy only. `xp_from` in `profiles/mass/abstract/backend.py` is the shared helper. NumPy values must not change.

<!-- formalised by the Intake (Conception) Agent on 2026-12-24 from file:/tmp/claude-0/s/849531692707/scratchpad/ludlow_bug.md -->
