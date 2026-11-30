- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/802
- completed: 2026-11-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/803
- epic: pyautogalaxy-profile-tests-parametrise (slice 2 of 7)
- summary: `test_autogalaxy/profiles/mass/total/` parametrised in compact one-line rows: 2,315 → 1,747 lines, 135 → 68 functions, 160 → 157 collected. Three AST-identical duplicates removed (`test_isothermal.py::…_isothermal_ell_config_2`, `test_isothermal_cored.py::…_isothermal_core_sph_config_2`, `test_power_law.py::…_power_law_sph_config_3`). Paired component asserts kept separate with their own tolerances; grids unchanged; elliptical-vs-spherical checks became one table per module over the method name; the four Isothermal shear-as-multiple-of-convergence tests became one table with factor columns. `test_power_law_intermediate.py` (already parametrised), xp/spy/JAX, convergence_func and lenstool/model tests left as they were. Test-only.
- witness: check_ledger v2, before at e4f70a84 vs cc2b22e7: comparisons 19,807, plain asserts 438, calls 4,668 atoms on both sides, 0 lost / 0 loosened / 0 new; multiset drops (4 comparisons, 3 calls) equal the three removed duplicates; full test_autogalaxy 2550 passed, 4 skipped; identity golden unchanged; Heart GREEN.
- traps: a test whose local objects appear in a plain-assert repr (the SpyXp xp-forwarding test) must keep its name, or its plain atom shows as lost. Two cases with the same profile and point but differently written expected values (`0.49029 * 1.33333` vs `(1.0 / 0.75) * 0.49029`) are not duplicates.

## Original prompt

# Profile tests parametrise, slice 2: mass/total

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: normal
Consequence: judge
Epic: pyautogalaxy-profile-tests-parametrise
Phase: 2
Witness: `check_ledger.py compare <ledger at e4f70a84> <branch ledger>` (v2) reports 0 comparison, plain-assert and call atoms lost and 0 tolerances loosened; per-module test counts for `test_autogalaxy/profiles/mass/total/` before and after; full `test_autogalaxy` suite passes; `git diff --stat` shows only files under `test_autogalaxy/profiles/mass/total/`; `test_profile_identity.py` and `files/profile_identity.json` byte-identical.
Lane: any
Issued: 2026-11-30
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/802

Slice 2 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profile_tests_parametrise_the_per_v.md`. Read its "What must not change", "The witness" and "Style" sections and the 2026-11-30 progress lines, including the style ruling (compact one-line rows). Slice 1 (`complete/2026/11/profile-tests-parametrise-s1-light.md`, PyAutoGalaxy#801) is the model to copy. This slice changes no source under `autogalaxy/` and no test outside `test_autogalaxy/profiles/mass/total/`.

## Scope

`test_autogalaxy/profiles/mass/total/`: 9 modules, 2,315 lines, 135 test functions, 160 collected tests at c56da9ae (unchanged by slice 1): dual_pseudo_isothermal_mass 24, dual_pseudo_isothermal_potential 11, isothermal 27, isothermal_cored 19, power_law 19, power_law_broken 15, power_law_cored 27, power_law_intermediate 5, power_law_multipole 13.

Measured repetition: 52 functions share one of 22 shapes once constants and the profile class are blanked (power_law alone has 15 in one family). Exact duplicate tests exist in `test_isothermal.py` (`ell_config_1`/`ell_config_2`), `test_isothermal_cored.py` and `test_power_law.py`. Drop each and list it in the PR.

## Style

As slice 1: a table is a list of plain tuples, one case per line, a `# column, ...` comment and readable `ids=[...]`; expected values and tolerances exactly as written; a table with a row over 88 characters sits inside `# fmt: off` / `# fmt: on`. Typical tables here are "deflections at one point for one configuration" with two expected components (`deflections[0, 0]`, `deflections[0, 1]`): keep both approx asserts as they are, each with its own tolerance, rather than merging into one array assert. Keep each grid exactly as today (a point evaluated inside a bigger grid can move the 12th digit). Tests that check one behaviour (xp forwarding, monkeypatch spies, JAX) stay plain functions.

## Witness procedure

1. Before: the full profiles ledger at e4f70a84 (main after slice 1), taken with check_ledger v2 in the canonical checkout.
2. After: the same on the branch, from the slice worktree (`GALAXY=<worktree> run_full.sh after plugin`).
3. `check_ledger.py compare before after` → PASS, 0 lost, 0 loosened; paste it, the per-module counts and the full-suite result in the PR.

## Not in this slice

Any module outside `mass/total/`; library source; new checks.
