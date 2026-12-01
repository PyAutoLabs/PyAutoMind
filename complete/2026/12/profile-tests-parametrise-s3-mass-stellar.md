- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/804
- completed: 2026-12-01
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/805
- epic: pyautogalaxy-profile-tests-parametrise (slice 3 of 7)
- summary: `test_autogalaxy/profiles/mass/stellar/` parametrised in compact one-line rows: 2,167 → 1,703 lines, 98 → 56 functions, 122 → 120 collected. Two AST-identical duplicates removed from `test_exponential.py` (`test__deflections_2d_via_cse_from__config_2`, `test__convergence_2d_from__exponential_config_5`). Per-configuration CSE-deflection and convergence tests became tables; Sph/elliptical pairs and elliptical-vs-spherical checks became small tables over class or method name; 11 tables inside `# fmt: off`. `test_sersic_cse_accuracy.py` and `test_gaussian_gradient.py` unchanged. Test-only.
- witness: check_ledger v2, before at bfa6621f vs 7babbfe5: comparisons 19,807, plain asserts 438, calls 4,668 atoms on both sides, 0 lost / 0 loosened / 0 new; multiset drops (5 comparisons, 2 calls) equal the two removed duplicates; bfa6621f vs the c56da9ae baseline also 0 lost (slices 1–2 end to end); full test_autogalaxy 2548 passed, 4 skipped; identity golden unchanged; Heart GREEN.
- traps: a resumed worker waited ~4 h on a background test run that an overnight session restart had killed (no pytest process, no progress lines); check the process list and progress file early, stop the worker and finish the witness from the worktree. Scratchpad ledgers do not survive a session restart; keep the cross-slice baseline in Science/scratch.

## Original prompt

# Profile tests parametrise, slice 3: mass/stellar

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: normal
Consequence: judge
Epic: pyautogalaxy-profile-tests-parametrise
Phase: 3
Witness: `check_ledger.py compare <ledger at bfa6621f> <branch ledger>` (v2) reports 0 comparison, plain-assert and call atoms lost and 0 tolerances loosened; per-module test counts for `test_autogalaxy/profiles/mass/stellar/` before and after; full `test_autogalaxy` suite passes; `git diff --stat` shows only files under `test_autogalaxy/profiles/mass/stellar/`; `test_profile_identity.py` and `files/profile_identity.json` byte-identical.
Lane: any
Issued: 2026-12-01
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/804

Slice 3 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profile_tests_parametrise_the_per_v.md`. Read its "What must not change", "The witness" and "Style" sections and its progress lines, including the 2026-11-30 style ruling (compact one-line rows). Slices 1 and 2 (`complete/2026/11/profile-tests-parametrise-s1-light.md`, `…-s2-mass-total.md`; PyAutoGalaxy#801, #803) are the models to copy, slice 2 most closely. This slice changes no source under `autogalaxy/` and no test outside `test_autogalaxy/profiles/mass/stellar/`.

## Scope

`test_autogalaxy/profiles/mass/stellar/`: 9 modules, 2,167 lines, 98 test functions, 122 collected tests at bfa6621f (unchanged since c56da9ae): chameleon 15, dev_vaucouleurs 10, exponential 10, gaussian 23, gaussian_gradient 4, sersic 16, sersic_core 7, sersic_cse_accuracy 19, sersic_gradient 18.

Measured repetition: 40 functions share one of 18 shapes once constants and the profile class are blanked; exponential, dev_vaucouleurs and sersic repeat the same "deflections via CSE at one point" and "convergence at one point" tests per configuration. Known exact duplicate: `test_exponential.py` `test__deflections_2d_via_cse_from__config_1` / `config_2`. Verify every candidate is AST-identical before dropping it, and list each in the PR. `sersic_cse_accuracy` is already parametrised (4 functions, 19 cases) and the gradient modules test JAX gradients; change them only where tests truly repeat.

## Style

As slices 1–2: compact one-line rows (tuples, `# column, ...` comment, readable `ids=[...]`, values and tolerances exactly as written, `# fmt: off` / `# fmt: on` around tables with a row over 88 characters). Keep paired component asserts separate with their own tolerances, every grid as it is, and the name of any test whose local objects appear in a plain-assert repr. Single-behaviour tests (xp forwarding, spies, JAX, timing) stay plain functions. Keep one module per source module (do not fold exponential/dev_vaucouleurs into sersic).

## Witness procedure

1. Before: the full profiles ledger at bfa6621f (main after slice 2), taken with check_ledger v2 in the canonical checkout.
2. After: the same on the branch, from the slice worktree (`GALAXY=<worktree> run_full.sh after plugin`).
3. `check_ledger.py compare before after` → PASS, 0 lost, 0 loosened; paste it, the per-module counts and the full-suite result in the PR.

## Not in this slice

Any module outside `mass/stellar/`; library source; new checks.
