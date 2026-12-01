- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/806
- completed: 2026-12-01
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/807
- epic: pyautogalaxy-profile-tests-parametrise (slice 4 of 7)
- summary: the nine NFW-family modules of `test_autogalaxy/profiles/mass/dark/` (`test_nfw*.py`) parametrised in compact one-line rows: 2,424 → 2,124 lines, 107 → 73 functions, 131 collected unchanged (no duplicates in this family). Changed: `test_nfw.py` (30 → 12 functions), `test_nfw_truncated.py` (35 → 25), `test_nfw_scatter.py` (8 → 3), `test_nfw_truncated_mcr_scatter.py` (3 → 2). Unchanged on purpose: `test_nfw_mcr.py`, `test_nfw_truncated_mcr.py` (each test a different class and asserts), `test_nfw_truncated_scale_radius.py`, `test_nfw_truncated_small_radius.py` (already parametrised; JAX/float32 single-behaviour tests), `test_nfw_virial_mass_conc.py`. Rows inline `factor * value` expressions in the original order of operations, with the derivation kept as a comment. Test-only.
- witness: check_ledger v2, before at 0d427c06 vs 2543df5f: comparisons 19,807, plain asserts 438, calls 4,668 atoms on both sides, 0 lost / 0 loosened / 0 new; 0d427c06 vs the c56da9ae baseline also 0 lost (slices 1–3 end to end); full test_autogalaxy 2548 passed, 4 skipped; identity golden unchanged; Heart GREEN.
- traps: loops that would change the collected count if turned into parametrize (e.g. `mass_ratio_…_various_concentrations`) stay loops. A fresh worktree's first compile raises SyntaxWarnings from untouched library docstrings, so the warning count rises; that is not a test change.

## Original prompt

# Profile tests parametrise, slice 4: mass/dark, NFW family

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: normal
Consequence: judge
Epic: pyautogalaxy-profile-tests-parametrise
Phase: 4
Witness: `check_ledger.py compare <ledger at 0d427c06> <branch ledger>` (v2) reports 0 comparison, plain-assert and call atoms lost and 0 tolerances loosened; per-module test counts for the nine NFW-family modules before and after; full `test_autogalaxy` suite passes; `git diff --stat` shows only `test_autogalaxy/profiles/mass/dark/test_nfw*.py`; `test_profile_identity.py` and `files/profile_identity.json` byte-identical.
Lane: any
Issued: 2026-12-01
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/806

Slice 4 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profile_tests_parametrise_the_per_v.md`. Read its "What must not change", "The witness" and "Style" sections and its progress lines, including the 2026-11-30 style ruling (compact one-line rows). Slices 2 and 3 (`complete/2026/11/profile-tests-parametrise-s2-mass-total.md`, `complete/2026/12/profile-tests-parametrise-s3-mass-stellar.md`; PyAutoGalaxy#803, #805) are the closest models. This slice changes no source under `autogalaxy/` and no test outside the nine modules below.

## Scope

`test_autogalaxy/profiles/mass/dark/test_nfw*.py`: 9 modules, 2,424 lines, 107 test functions, 131 collected tests at 0d427c06 (unchanged since c56da9ae): nfw 30, nfw_mcr 12, nfw_scatter 8, nfw_truncated 51, nfw_truncated_mcr 4, nfw_truncated_mcr_scatter 5, nfw_truncated_scale_radius 9, nfw_truncated_small_radius 10, nfw_virial_mass_conc 2.

No AST-identical duplicate tests were found in these modules at 0d427c06, so collected counts should not drop. `test_nfw.py` and `test_nfw_truncated.py` hold most of the repetition (per-configuration deflections, convergence, potential, and CSE/MGE agreement checks). Several modules already use `parametrize`; the MCR and scatter modules check parameter conversions and may need little change. Do not force it.

## Style

As slices 1–3: compact one-line rows (tuples, `# column, ...` comment, readable `ids=[...]`, values and tolerances exactly as written, `# fmt: off` / `# fmt: on` around tables with a row over 88 characters). Keep paired component asserts separate with their own tolerances, every grid as it is, assertion style as it is (approx stays approx, `assert_allclose` stays `assert_allclose`), and the name of any test whose local objects appear in a plain-assert repr. Single-behaviour tests (xp forwarding, spies, JAX, gradients) stay plain functions. Keep one module per source module.

## Witness procedure

1. Before: the full profiles ledger at 0d427c06 (main after slice 3), taken with check_ledger v2 in the canonical checkout.
2. After: the same on the branch, from the slice worktree (`GALAXY=<worktree> run_full.sh after plugin`).
3. `check_ledger.py compare before after` → PASS, 0 lost, 0 loosened; paste it, the per-module counts and the full-suite result in the PR.

## Not in this slice

The other mass/dark modules (abstract, gnfw, cnfw, kaplinghat, yang24, ludlow16: slice 5); library source; new checks.
