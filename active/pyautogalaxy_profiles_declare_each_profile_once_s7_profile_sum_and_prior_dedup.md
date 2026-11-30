# Profiles declare-once, slice 7: one sum over a list of mass profiles; prior-config de-duplication

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: glance
Epic: pyautogalaxy-profiles-declare-each-profile-once
Phase: 7
Witness: `test_autogalaxy/profiles/test_profile_identity.py` passes with the golden file untouched; every (public profile class, parameter) pair resolves to an identical raw prior config through autonerves' `JSONPriorConfig.for_class_and_suffix_path` before and after the deletions (type, mean/sigma/limits, `limits` and `width_modifier`); the `Basis`, `Galaxy`, `MassField` and prior-config tests and the full PyAutoGalaxy suite pass; `numeric_snapshot.py compare` reports 0; the PyAutoLens unit tests pass against the branch.
Review-minutes: 5
Lane: any
Filed: 2026-11-30
Issued: 2026-11-30
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/798

Slice 7, the last, of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profiles_declare_each_profile_once.md`: parts E and F. The human asked for it directly after slice 6 merged ("Prm and continue"), so the plan below was filed with the work.

## What to do

1. **Part E.**
   - Add `autogalaxy/profiles/mass/abstract/profile_sum.py` with `deflections_yx_2d_sum_from` (through `deflections_memo`), `convergence_2d_sum_from` and `potential_2d_sum_from` over a list of profiles.
   - `Basis` (sums its whole `profile_list`, as before) and `MassProfileAggregate` (`Galaxy`, `MassField`) call it. Each keeps its own condition and its empty-case zeros.
   - The mass-sheet frame of the stars epic is the next user.
2. **Part F.** Delete the entries in `config/priors/light/linear`, `light/operated` and `light/linear_operated` that the prior lookup would resolve identically without them.
   - Remove whole class entries first, then single parameters within the class entries that differ somewhere.
   - Keep each removal only if all 2,846 (class, parameter) resolutions are unchanged.
   - Result: 131 parameter entries become 21, and 9 files that become empty are deleted. What stays is what differs:
     - the truncated `ell_comps` of `lp_linear.Sersic` and `lp_operated.Sersic`;
     - `sigma` of `lp_operated.Gaussian` and `lp_linear_operated.Gaussian`;
     - the linear shapelets' own entries.
   - The witness compares the raw config. The model identity alone cannot see `width_modifier`, which is read only when priors are passed between searches.
   - Workspace configs are unaffected: a workspace config is searched across the whole class family before the library's.

## Not in this slice

Workspace copies of the prior files (a separate task, not filed); anything that changes a name, a signature, a prior, an identifier or a computed value.
