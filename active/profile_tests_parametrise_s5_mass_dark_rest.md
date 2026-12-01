# Profile tests parametrise, slice 5: mass/dark, the rest

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: normal
Consequence: judge
Epic: pyautogalaxy-profile-tests-parametrise
Phase: 5
Witness: `check_ledger.py compare <ledger at 3eb44e09> <branch ledger>` (v2) reports 0 comparison, plain-assert and call atoms lost and 0 tolerances loosened; per-module test counts for the seven modules before and after; full `test_autogalaxy` suite passes; `git diff --stat` shows only the seven `mass/dark` modules below; `test_profile_identity.py` and `files/profile_identity.json` byte-identical.
Lane: any
Issued: 2026-12-01
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/808

Slice 5 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profile_tests_parametrise_the_per_v.md`. Read its "What must not change", "The witness" and "Style" sections and its progress lines, including the 2026-11-30 style ruling (compact one-line rows). Slices 3 and 4 (`complete/2026/12/profile-tests-parametrise-s3-mass-stellar.md`, `…-s4-mass-dark-nfw.md`; PyAutoGalaxy#805, #807) are the closest models. This slice changes no source under `autogalaxy/` and no test outside the seven modules below.

## Scope

`test_autogalaxy/profiles/mass/dark/`, all modules except `test_nfw*.py` (slice 4): `test_abstract.py`, `test_cnfw.py`, `test_gnfw.py`, `test_gnfw_virial_mass_conc.py`, `test_kaplinghat.py`, `test_ludlow16.py`, `test_yang24.py`. 1,938 lines, 79 test functions, 162 collected tests at 3eb44e09 (unchanged since c56da9ae): abstract 26, cnfw 3, gnfw 33, gnfw_virial_mass_conc 54, kaplinghat 18, ludlow16 10, yang24 18.

No AST-identical duplicate tests were found at 3eb44e09, so collected counts should not drop. `test_abstract.py` holds most of the repetition (14 of its 26 functions share a shape). `gnfw_virial_mass_conc` and `ludlow16` are already parametrised; kaplinghat and yang24 mix numeric checks with JAX and `assert_allclose` tests. Do not force it.

## Style

As slices 1–4: compact one-line rows (tuples, `# column, ...` comment, readable `ids=[...]`, values and tolerances exactly as written, `# fmt: off` / `# fmt: on` around tables with a row over 88 characters). Keep paired component asserts separate with their own tolerances, every grid as it is, assertion style as it is (approx stays approx, `assert_allclose` stays `assert_allclose`), the name of any test whose local objects appear in a plain-assert repr, and loops that would change the collected count if turned into parametrize. Single-behaviour tests (xp forwarding, spies, JAX, gradients) stay plain functions. Keep one module per source module.

## Witness procedure

1. Before: the full profiles ledger at 3eb44e09 (main after slice 4), taken with check_ledger v2 in the canonical checkout.
2. After: the same on the branch, from the slice worktree (`GALAXY=<worktree> run_full.sh after plugin`).
3. `check_ledger.py compare before after` → PASS, 0 lost, 0 loosened; paste it, the per-module counts and the full-suite result in the PR.

## Not in this slice

`test_nfw*.py` (slice 4); other packages; library source; new checks.
