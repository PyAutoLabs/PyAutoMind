# PyAutoGalaxy profile tests: parametrise the per-variant repetition without losing a check

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: too-large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: per slice, `check_ledger.py compare` reports 0 comparison, plain-assert and (class, method, input) call atoms lost and 0 tolerances loosened between the start commit and the branch; per-module test counts before and after; full test_autogalaxy suite passes; test_profile_identity.py and files/profile_identity.json byte-identical.
Review-minutes: 14
Unattended: needs-slicing
Lane: any

## Request (human, 2026-11-30)

"Next task: parametrise the profile tests. `test_autogalaxy/profiles` is about 18,000 lines, and much of it repeats one test per light/mass/linear/SNR/Sph variant. The epic deliberately left it alone while the tests were its safety net. Now the source is stable. Plan it as slices that are safe to land one at a time: one test package per slice (for example light/standard, light/linear and snr, mass/stellar, mass/dark, mass/total, the light-and-mass profiles). The rule for every slice: no assertion is lost or weakened. Every expected value that exists today is still checked, against the same tolerance or a tighter one. The identity golden test stays unchanged as the guard. Give a per-slice witness, for example: the set of (class, method, input, expected value) checks before and after, extracted mechanically, is equal or a superset; the per-module test counts; the full suite passes."

Context: the profiles-declare-once epic (`complete/archive/epics/pyautogalaxy_profiles_declare_each_profile_once.md`, records `complete/2026/11/profiles-declare-once-s{0..7}-*.md`) finished on PyAutoGalaxy main c56da9ae (PR #799). Its ledger said: "the 17,600 lines of profile tests repeat the same pattern per variant and could be parametrised, but tests are the witness for this work and should not move while it is in progress." That condition is now met.

## What is there now

Measured at PyAutoGalaxy main c56da9ae (2026-11-30): 18,013 lines in 91 files, 1,796 collected tests (1,792 pass, 4 skip, 4 min 46 s locally).

| Package | Lines | Test functions | In a repeated shape* | Collapse to |
|---|---|---|---|---|
| light/standard | 984 | 59 | 18 | 7 |
| light/linear | 750 | 31 | 0 | 0 |
| light/shapelets | 133 | 12 | 4 | 2 |
| mass/total | 2,315 | 135 | 52 | 22 |
| mass/stellar | 2,167 | 98 | 40 | 18 |
| mass/dark | 4,362 | 186 | 36 | 14 |
| mass/abstract | 1,622 | 66 | 23 | 8 |
| mass/point, sheets, input | 821 | 62 | 14 | 3 |
| mass/*.py (centre, scaling, rotate) | 1,834 | 67 | 5 | 2 |
| top level (lmp, geometry, basis, ...) | 2,459 | 137 | 7 | 3 |

*Same test body once numeric constants and the `ag.lp.*`/`ag.mp.*`/`ag.lmp.*` class are blanked. That is a lower bound: tests that also differ in tolerance or which element they index are near-repeats this count misses. There are also exact duplicates (for example `mass/stellar/test_exponential.py` `config_1` and `config_2` are identical; also in `test_isothermal.py`, `test_isothermal_cored.py`, `test_power_law.py`, `mass/abstract/test_mge.py`, `test_model_constraint.py`).

Two things the measurement shows that the request assumed otherwise:

- `light/linear` has no per-variant repetition. There are no per-variant test files for `lp_linear`, `lp_snr`, `lp_operated` or `lmp_linear`; their tests exercise the linear mechanism itself. `light/test_snr.py` is two tests.
- `mass/test_centre_accuracy.py` (1,339 lines) and `test_centre_behaviour.py` are already parametrised (34 of 42 and 7 of 7 functions). They are left alone.

Assertion styles in use: `pytest.approx` (about 1,000 calls), `np.testing.assert_allclose` (25), `np.testing.assert_array_almost_equal` (8), `np.allclose` (4), `np.array_equal` (7), `np.testing.assert_array_equal` (1), and plain `assert` on shapes, types, booleans and exact values.

## What must not change

1. **No check is lost or weakened.** Every comparison the suite makes today is still made after the slice, on the same computed value, against the same expected value, with the same or a tighter tolerance.
2. **`test_profile_identity.py` and `files/profile_identity.json` are byte-identical.** `test_derive.py` is not touched either (it tests the derivation mechanism, not a variant).
3. **No library source changes.** `autogalaxy/` is untouched; a slice that finds a library bug files it, it does not fix it.
4. **Each slice passes the full `test_autogalaxy` suite** and the PyAutoLens unit tests are not affected (test-only change; confirm nothing imports from `test_autogalaxy/profiles`).

## The witness

A pytest plugin, `check_ledger.py`, kept beside this prompt in `draft/refactor/autogalaxy/profiles_tests_parametrise_evidence/` (not committed to PyAutoGalaxy), loaded with `-p check_ledger`. It writes three ledgers for one run of a test directory:

1. **Comparison ledger.** It wraps `pytest.approx` (`__eq__` sees the actual value), `np.testing.assert_allclose`, `assert_array_almost_equal`, `assert_array_equal`, `np.allclose`, `np.isclose` and `np.array_equal`. Each comparison is split into per-element atoms `(actual, expected, rel, abs)`, with `actual` rounded to 12 significant digits. The computed value identifies the class, method and input that produced it, so regrouping (two scalar asserts becoming one array assert, a function becoming a parametrised case) produces the same atoms. Tolerance is read from the resolved approx object, so positional `rel` and default `abs` are compared as they actually apply.
2. **Plain-assert ledger.** `pytest_assertion_pass` (run with `-o enable_assertion_pass_hook=true`) records the value line of each passing plain `assert` (for example `(3,) == (3,)`, `True`).
3. **Call ledger.** Every public `*_from` method of every profile class in `ag.lp`, `lp_linear`, `lp_operated`, `lp_linear_operated`, `lp_snr`, `lp_basis`, `mp`, `lmp`, `lmp_linear` and `ps` is wrapped to record `(class path, method, instance __dict__, input fingerprint)`. This is the (class, method, input) set the request names. Recording skips JAX tracers.

`check_ledger.py compare before/ after/` passes when, for each ledger, every atom before is present after (a superset), and every comparison atom after carries a tolerance no looser than before. It prints the per-module test counts before and after, the number of exact-duplicate atoms collapsed, and every atom lost or loosened (any one fails the slice).

Controls, run once when the plugin is written and recorded in the evidence README:

- two runs on unchanged main give identical ledgers;
- the suite's pass/skip outcome is the same with the plugin on and off;
- negative control: on a scratch copy, deleting one assertion and loosening one tolerance are each reported by `compare`.

Each slice's PR carries: the `compare` output (0 lost, 0 loosened), the per-module test counts before and after, the full-suite result, `git diff --stat` showing only the slice's test files, and the identity golden file unchanged. Before is taken from the slice's start commit and after from the branch, against the same installed library (check `autogalaxy.__file__`).

## Slices

One PyAutoGalaxy PR each. They touch different files and can land in any order after slice 0.

0. **The witness.** Write `check_ledger.py`, run the three controls, take the full-suite baseline at the start commit. No PyAutoGalaxy PR.
1. **Light**: `light/standard`, `light/shapelets`, `light/linear`, `light/test_snr.py`, `light/test_decorators.py` (about 1,990 lines, 110 functions). Pilot slice: it settles the parametrisation style the others copy.
2. **Mass total**: `mass/total` (2,315 lines, 135 functions; the most repetition).
3. **Mass stellar**: `mass/stellar` (2,167 lines, 98 functions).
4. **Mass dark, NFW family**: `test_nfw.py`, `test_nfw_truncated*.py`, `test_nfw_mcr.py`, `test_nfw_scatter.py`, `test_nfw_virial_mass_conc.py` (about 2,400 lines).
5. **Mass dark, the rest**: `test_abstract.py`, `test_gnfw*.py`, `test_cnfw.py`, `test_kaplinghat.py`, `test_yang24.py`, `test_ludlow16.py` (about 1,970 lines).
6. **Mass abstract, point, sheets and input**, plus `mass/test_scaling_relations.py` and `test_transform_rotate_back.py` (about 2,720 lines).
7. **Top level**: `test_light_and_mass_profiles.py` and the other top-level modules except `test_profile_identity.py` and `test_derive.py`. Low measured repetition; this slice only goes ahead if the slice-0 baseline shows enough to justify it.

## Style

- One test module per source module stays (`mass/stellar/test_exponential.py` keeps its own file); repetition inside a module becomes `pytest.mark.parametrize` tables of `pytest.param(..., id=...)`, with readable ids naming the class and configuration.
- An exact duplicate test is dropped. The ledgers are sets, so it stays at 0 lost; the PR lists each one dropped.
- A shared helper is added only where several modules in the same slice would otherwise repeat it, inside that test package.
- `black` 26 restyles unrelated lines (epic trap); since whole test files are rewritten this matters less, but keep each diff to the slice's files.

## Not in this task

Library source; `test_profile_identity.py`, `files/profile_identity.json`, `test_derive.py`; the already-parametrised centre tests; adding new checks beyond what is needed to keep a value checked; tests outside `test_autogalaxy/profiles`.

<!-- formalised by the Intake (Conception) Agent on 2026-11-30 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/fe610eb1-ab5b-4cfb-a11e-3298ad317609/scratchpad/intake_raw.md -->

## Decisions (ruled by the maintainer, 2026-11-30)

The maintainer approved this plan as written ("ok i approve of it and whatnot"), including the style choices under "Style": one test module per source module stays, repetition becomes `pytest.param` tables with readable ids, exact duplicates are dropped and listed in each PR, and slice 7 goes ahead only if the slice-0 baseline justifies it. Tier and merge mode: effective level supervised; merge mode human /prm for every slice PR.

How the epic runs: this file is the ledger. Slice 0 (the witness) produces evidence only, in `draft/refactor/autogalaxy/profiles_tests_parametrise_evidence/`, with no PyAutoGalaxy issue or PR. Slices 1 to 7 each get a child prompt (`Epic: pyautogalaxy-profile-tests-parametrise`, `Phase: <n>`) and a PyAutoGalaxy issue and PR. A child's "before" ledger is taken at the commit the slice starts from.

## Progress

- 2026-11-30: plan approved; epic registered; slice 0 started.
- 2026-11-30: slice 0 done. `check_ledger.py` in `profiles_tests_parametrise_evidence/` (README there). Baseline at c56da9ae: 19,807 comparison atoms (45,470 with duplicates), 437 plain-assert atoms, 4,668 call atoms (118 classes, 328 class/method pairs); nothing unrecordable except 164 calls under JAX tracing (skipped by design). Controls: two runs (PYTHONHASHSEED 1 and 2) byte-identical; 1792 passed / 4 skipped with and without the plugin, no test changes outcome; negative control on a copy of `mass/total/test_isothermal.py` reports the deleted approx and plain asserts as lost and the loosened tolerance as loosened, and a pure regrouping (scalar asserts merged, tests parametrised, a duplicate dropped) as 0 lost. Overhead about 25%. Shows as lost by design: merging plain exact asserts, switching assertion style (approx to assert_allclose), a different evaluation path that moves the 12th digit, renaming a test whose local objects appear in a repr. Slice 1 child filed (now `complete/2026/11/profile-tests-parametrise-s1-light.md`).
- 2026-11-30: slice 1 first pass (pytest.param style, 7f14e2b5): 110 → 75 functions but only 2,007 → 1,966 lines, because black puts each `pytest.param(...)` on six lines. check_ledger v2 (fresh rewrite, `<ROOT>`, `<epoch>`) gives 0 lost / 0 loosened for it. **Style ruling (maintainer, 2026-11-30): compact one-line rows.** A table is a list of plain tuples, one case per line, with a comment naming the columns and the ids in `ids=[...]`; expected values and tolerances stay as written. A table with a row over 88 characters is wrapped in `# fmt: off` / `# fmt: on` so black cannot spread it. This replaces the `pytest.param(..., id=...)` line under "Style" for every slice; slice 1 is redone in it before its PR.
- 2026-11-30: slice 1 redone in compact rows (cea58000) and opened as PyAutoGalaxy#801: light/ 110 → 75 functions, 2,007 → 1,797 lines, 115 collected tests unchanged per module; check_ledger v2 vs baseline_c56da9ae_v2 0 lost / 0 loosened / 0 new on all three ledgers; full test_autogalaxy 2553 passed, 4 skipped; Heart GREEN. Awaiting human /prm. Next: slice 2 (mass/total) child prompt, filed when #801 merges.
- 2026-11-30: slice 1 merged (PyAutoGalaxy#801, e4f70a84); record `complete/2026/11/profile-tests-parametrise-s1-light.md`. Next: file the slice 2 (mass/total) child prompt with its before ledger taken at e4f70a84.
- 2026-11-30: slice 2 (mass/total) opened as PyAutoGalaxy#803 (cc2b22e7): 2,315 → 1,747 lines, 135 → 68 functions, 160 → 157 collected (three AST-identical duplicates removed); check_ledger v2 before at e4f70a84 vs branch 0 lost / 0 loosened / 0 new; full test_autogalaxy 2550 passed, 4 skipped; Heart GREEN. Awaiting human /prm.
- 2026-11-30: slice 2 merged (PyAutoGalaxy#803, bfa6621f); record `complete/2026/11/profile-tests-parametrise-s2-mass-total.md`. Running total after slices 1–2: about 780 lines and 102 functions removed, every check kept. Next: slice 3 (mass/stellar) child prompt, before ledger at bfa6621f.
- 2026-12-01: slice 3 (mass/stellar) opened as PyAutoGalaxy#805 (7babbfe5): 2,167 → 1,703 lines, 98 → 56 functions, 122 → 120 collected (two AST-identical duplicates in test_exponential.py removed); check_ledger v2 before at bfa6621f vs branch 0 lost / 0 loosened / 0 new; bfa6621f vs the c56da9ae baseline also 0 lost (slices 1-2 end to end); full test_autogalaxy 2548 passed, 4 skipped; Heart GREEN. The worker stalled for ~4 h waiting on a background run lost in the overnight session restart; the parent stopped it and finished the witness from its worktree edits. Awaiting human /prm.
- 2026-12-01: slice 3 merged (PyAutoGalaxy#805, 0d427c06); record `complete/2026/12/profile-tests-parametrise-s3-mass-stellar.md`. Running total after slices 1–3: about 1,240 lines and 144 functions removed, every check kept. Next: slice 4 (mass/dark NFW family) child prompt, before ledger at 0d427c06.
- 2026-12-01: slice 4 (mass/dark NFW family) opened as PyAutoGalaxy#807 (2543df5f): nine test_nfw*.py modules 2,424 → 2,124 lines, 107 → 73 functions, 131 collected unchanged (no duplicates); four modules changed, five left (no repetition or already parametrised); check_ledger v2 before at 0d427c06 vs branch 0 lost / 0 loosened / 0 new; 0d427c06 vs c56da9ae baseline also 0 lost (slices 1-3 end to end); full test_autogalaxy 2548 passed, 4 skipped; Heart GREEN. Fresh worker, all runs foreground, no stall. Awaiting human /prm.
- 2026-12-01: slice 4 merged (PyAutoGalaxy#807, 3eb44e09); record `complete/2026/12/profile-tests-parametrise-s4-mass-dark-nfw.md`. Running total after slices 1–4: about 1,540 lines and 178 functions removed, every check kept. Next: slice 5 (mass/dark rest: abstract, gnfw, cnfw, kaplinghat, yang24, ludlow16) child prompt, before ledger at 3eb44e09.
- 2026-12-01: slice 5 (mass/dark rest) opened as PyAutoGalaxy#809 (4f313e9c): seven modules 1,938 → 1,766 lines, 79 → 60 functions, 162 collected unchanged; only test_abstract.py and test_gnfw.py changed; check_ledger v2 before at 3eb44e09 vs branch 0 lost / 0 loosened / 0 new; 3eb44e09 vs c56da9ae baseline also 0 lost (slices 1-4 end to end); full test_autogalaxy 2548 passed, 4 skipped; Heart GREEN. Found, not changed: `coord_func_f` r<1 asserts `pytest.approx(1.52069, 1.86967, 1.0e-4)` (rel 187%, near-vacuous) — offered as a separate bug task. Awaiting human /prm.
- 2026-12-01: slice 5 merged (PyAutoGalaxy#809, 2aeee26e); record `complete/2026/12/profile-tests-parametrise-s5-mass-dark-rest.md`. Running total after slices 1–5: about 1,710 lines and 197 functions removed, every check kept. The coord_func_f assert slice 5 found is fixed outside the epic (PyAutoGalaxy#810). Next: slice 6 (mass abstract/point/sheets/input + scaling_relations, transform_rotate_back).
- 2026-12-01: the coord_func_f assert slice 5 found is fixed (PyAutoGalaxy#811, 520e1e54; record `complete/2026/12/coord-func-f-approx-fix.md`). Future slices' before ledgers start from main after it, so that assert's atoms are the corrected ones.
- 2026-12-01: slice 6 (mass abstract/point/sheets/input) opened as PyAutoGalaxy#813 (ed231c9a): 15 modules 2,724 → 2,116 lines, 146 → 91 functions, 154 → 153 collected (one AST-identical duplicate in test_mge.py removed); seven modules changed, eight left (mechanism, single, class-based or no repetition); check_ledger v2 before at 520e1e54 vs branch 0 lost / 0 loosened / 0 new; full test_autogalaxy 2547 passed, 4 skipped; Heart GREEN; no bugs spotted. Awaiting human /prm.
- 2026-12-01: slice 6 merged (PyAutoGalaxy#813, 5e532c7a); record `complete/2026/12/profile-tests-parametrise-s6-mass-abstract-point-sheets-input.md`. Running total after slices 1–6: about 2,320 lines and 252 functions removed from test_autogalaxy/profiles, every check kept (plus the separate coord_func_f fix #811). Next: decide slice 7 (top level) from its measured repetition.
- 2026-12-01: **slice 7 not done (maintainer ruling, 2026-12-01: "Close the epic").** Measured at 5e532c7a: the eight top-level modules (2,046 lines, 121 functions) have only 5 functions in repeated shapes (2 tables) and 1 exact duplicate, all in `test_model_constraint.py` — about 30 lines, not worth a PR. **Epic COMPLETE.**

## Outcome (2026-12-01)

`test_autogalaxy/profiles` went from 18,013 to 15,691 lines (−2,322) and about 250 fewer test functions, with every check kept: `check_ledger.py` v2 reported 0 comparison, plain-assert and call atoms lost and 0 tolerances loosened on every slice, and each slice's start commit compared with the c56da9ae baseline stayed clean end to end. Ten exact duplicate tests were removed (collected 1,796 → 1,790).

| Slice | Scope | PR | Lines | Functions |
|---|---|---|---|---|
| 0 | witness `check_ledger.py` (v1, then v2) + controls | — (Mind evidence) | | |
| 1 | light | PyAutoGalaxy#801 | 2,007 → 1,797 | 110 → 75 |
| 2 | mass/total | #803 | 2,315 → 1,747 | 135 → 68 |
| 3 | mass/stellar | #805 | 2,167 → 1,703 | 98 → 56 |
| 4 | mass/dark NFW family | #807 | 2,424 → 2,124 | 107 → 73 |
| 5 | mass/dark rest | #809 | 1,938 → 1,766 | 79 → 60 |
| 6 | mass abstract/point/sheets/input | #813 | 2,724 → 2,116 | 146 → 91 |
| 7 | top level | not done (too little repetition) | | |

Found on the way and fixed outside the epic: the `coord_func_f` assert with a 187% relative tolerance (PyAutoGalaxy#811; record `complete/2026/12/coord-func-f-approx-fix.md`).

Lessons, kept in the slice records: compact one-line rows (black spreads `pytest.param`); pytest's rewritten-.pyc cache ignores `enable_assertion_pass_hook` (check_ledger v2 forces fresh rewriting); keep grids, paired asserts, assertion style and repr-visible test names unchanged; workers run tests in the foreground with progress lines (a resumed worker stalled for hours on a background run lost to a session restart); a bug found inside a slice is filed separately, never fixed in it.

## Retired from epics.md (2026-12-01)

## pyautogalaxy-profile-tests-parametrise
- title: PyAutoGalaxy profile tests — parametrise the per-variant repetition in test_autogalaxy/profiles (~18,000 lines) without losing or loosening a single check, one test package per slice, with the identity golden test unchanged as the guard
- ledger: draft/refactor/autogalaxy/pyautogalaxy_profile_tests_parametrise_the_per_v.md
- status: COMPLETE 2026-12-01 — slices 0-6 merged in PyAutoGalaxy (#801 light, #803 mass/total, #805 mass/stellar, #807 mass/dark NFW, #809 mass/dark rest, #813 mass abstract/point/sheets/input); slice 7 not done (too little repetition, maintainer ruling); test_autogalaxy/profiles 18,013 → 15,691 lines, every check kept (check_ledger v2 0 lost / 0 loosened each slice); coord_func_f assert bug found and fixed separately (#811); records complete/2026/1{1,2}/profile-tests-parametrise-s{1..6}-*.md
- notes: eight slices from the ledger's `## Slices`: 0 witness (Mind evidence only, no PR) → 1 light → 2 mass/total → 3 mass/stellar → 4 mass/dark NFW family → 5 mass/dark rest → 6 mass abstract/point/sheets/input → 7 top level (only if the baseline justifies it). Slices 1–7 touch disjoint files and can land in any order after 0; each is one PyAutoGalaxy PR, human /prm. Witness per slice: `check_ledger.py compare` 0 lost / 0 loosened, per-module counts, full suite, identity golden byte-identical. Follows epic pyautogalaxy-profiles-declare-each-profile-once (complete/archive/epics/).
