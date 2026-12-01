- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/812
- completed: 2026-12-01
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/813
- epic: pyautogalaxy-profile-tests-parametrise (slice 6 of 7)
- summary: `test_autogalaxy/profiles/mass/` abstract, point, sheets and input modules (plus scaling_relations, transform_rotate_back) parametrised in compact one-line rows: 15 modules, 2,724 → 2,116 lines, 146 → 91 functions, 154 → 153 collected. One AST-identical duplicate removed (`abstract/test_mge.py::test__exponential_convergence_2d_via_mge_from__mass_to_light_1`). Changed: test_mge (28 → 7), test_abstract (15 → 9), test_point (6 → 1), test_smbh_binary (13 → 4), test_external_potential (14 → 8), test_external_shear (8 → 5), test_mass_sheet (9 → 4). Unchanged on purpose: deflections_memo, vmapped_deflections (mechanism tests), smbh (single), input ×3 (no repeated shape), scaling_relations, transform_rotate_back (class-based). A per-row tolerance column keeps `abs=` vs rel rows exact in test_mass_sheet. Test-only.
- witness: check_ledger v2, before at 520e1e54 vs ed231c9a: 0 lost / 0 loosened / 0 new on comparisons (19,807), plain asserts (438) and calls (4,668); multiset drops equal the removed duplicate; full test_autogalaxy 2547 passed, 4 skipped; identity golden unchanged; Heart GREEN; no bugs spotted.
- traps: when rows of one table carry different tolerance kinds (abs vs rel), pass a `dict(abs=…)` / `dict(rel=…)` column into `approx(**tol)` rather than unifying them. Files already not black-clean at main are not reformatted beyond the slice's lines.

## Original prompt

# Profile tests parametrise, slice 6: mass abstract, point, sheets, input

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: normal
Consequence: judge
Epic: pyautogalaxy-profile-tests-parametrise
Phase: 6
Witness: `check_ledger.py compare <ledger at 520e1e54> <branch ledger>` (v2) reports 0 comparison, plain-assert and call atoms lost and 0 tolerances loosened; per-module test counts for the fifteen modules before and after; full `test_autogalaxy` suite passes; `git diff --stat` shows only the modules below; `test_profile_identity.py` and `files/profile_identity.json` byte-identical.
Lane: any
Issued: 2026-12-01
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/812

Slice 6 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profile_tests_parametrise_the_per_v.md`. Read its "What must not change", "The witness" and "Style" sections and its progress lines, including the 2026-11-30 style ruling (compact one-line rows). Slices 4 and 5 (`complete/2026/12/profile-tests-parametrise-s4-mass-dark-nfw.md`, `…-s5-mass-dark-rest.md`; PyAutoGalaxy#807, #809) are the closest models. This slice changes no source under `autogalaxy/` and no test outside the modules below.

## Scope

Under `test_autogalaxy/profiles/mass/`: `abstract/` (`test_abstract.py`, `test_deflections_memo.py`, `test_mge.py`, `test_vmapped_deflections.py`), `point/` (`test_point.py`, `test_smbh.py`, `test_smbh_binary.py`), `sheets/` (`test_external_potential.py`, `test_external_shear.py`, `test_mass_sheet.py`), `input/` (`test_gaussian_random_field.py`, `test_input_deflections.py`, `test_input_potential.py`), and `test_scaling_relations.py`, `test_transform_rotate_back.py`. 15 modules, 2,724 lines, 154 collected tests at 520e1e54 (main after slice 5 and the coord_func_f fix #811).

Collected per module: abstract 20, deflections_memo 19, mge 28, vmapped_deflections 7, gaussian_random_field 3, input_deflections 3, input_potential 5, point 6, smbh 1, smbh_binary 13, external_potential 14, external_shear 8, mass_sheet 9, scaling_relations 6, transform_rotate_back 12.

One AST-identical duplicate at 520e1e54: `abstract/test_mge.py` `test__exponential_convergence_2d_via_mge_from__config_2` / `…__mass_to_light_1`. Verify before dropping it and list it in the PR. `test_mge.py` holds most of the repetition (13 functions in repeated shapes); `point/test_point.py` and `test_smbh_binary.py` also repeat. `test_deflections_memo.py` and `test_vmapped_deflections.py` test the memo and vmap mechanisms (mostly single-behaviour), and `test_scaling_relations.py` and `test_transform_rotate_back.py` are class-based. Do not force any of them. Leave `mass/test_centre_accuracy.py`, `test_centre_behaviour.py` (already parametrised) and `centre_audit.py` (not a test module) alone.

## Style

As slices 1–5: compact one-line rows (tuples, `# column, ...` comment, readable `ids=[...]`, values and tolerances exactly as written, `# fmt: off` / `# fmt: on` around tables with a row over 88 characters). Keep paired component asserts separate with their own tolerances, every grid as it is, assertion style as it is, the name of any test whose local objects appear in a plain-assert repr, and loops that would change the collected count if turned into parametrize. Single-behaviour tests (xp forwarding, spies, memo, JAX, vmap, gradients) stay plain functions. Keep one module per source module. A bug found on the way is filed separately, never fixed in the slice.

## Witness procedure

1. Before: the full profiles ledger at 520e1e54, taken with check_ledger v2 in the canonical checkout.
2. After: the same on the branch, from the slice worktree (`GALAXY=<worktree> run_full.sh after plugin`).
3. `check_ledger.py compare before after` → PASS, 0 lost, 0 loosened; paste it, the per-module counts and the full-suite result in the PR.

## Not in this slice

The centre tests and `centre_audit.py`; packages done in slices 1–5; top-level `test_autogalaxy/profiles/*.py` (slice 7); library source; new checks.
