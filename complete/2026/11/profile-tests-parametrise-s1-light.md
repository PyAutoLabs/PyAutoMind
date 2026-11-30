- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/800
- completed: 2026-11-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/801
- epic: pyautogalaxy-profile-tests-parametrise (slice 1 of 7)
- summary: `test_autogalaxy/profiles/light/` parametrised in the compact one-line-row style (maintainer ruling 2026-11-30): a table is a list of plain tuples, one case per line, a `# column, ...` comment and readable `ids=[...]`; tables with a row over 88 characters sit inside `# fmt: off` / `# fmt: on`. 110 → 75 test functions, 2,007 → 1,797 lines, 115 collected tests unchanged in all 20 modules. `light/linear/`, `sersic_core`, the multipole modules and `point_source` left unchanged on purpose. No exact duplicates found. Test-only; merged as e4f70a84.
- witness: check_ledger v2 (evidence folder) before at c56da9ae vs cea58000: comparisons 19,807, plain asserts 438, calls 4,668 atoms on both sides, 0 lost / 0 loosened / 0 new; collected/passed/skipped 1796/1792/4 both sides; full test_autogalaxy 2553 passed, 4 skipped; identity golden unchanged; Heart GREEN; CI 3.12, 3.13, nojax green.
- traps: black spreads each `pytest.param(...)` over six lines, which ate the first pass's saving (2,007 → 1,966); compact rows fixed it. check_ledger v1 missed plain asserts in modules pytest had cached as .pyc from a plain run (the cache ignores enable_assertion_pass_hook); v2 forces fresh rewriting, maps the checkout root to <ROOT> and masks epoch timestamps. Points kept as the same grids: evaluating a point inside a bigger grid can move the 12th digit and show as lost.

## Original prompt

# Profile tests parametrise, slice 1: light

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: normal
Consequence: judge
Epic: pyautogalaxy-profile-tests-parametrise
Phase: 1
Witness: `check_ledger.py compare <start-commit ledger> <branch ledger>` reports 0 comparison, plain-assert and call atoms lost and 0 tolerances loosened; per-module test counts for `test_autogalaxy/profiles/light/` before and after; full `test_autogalaxy` suite passes; `git diff --stat` shows only files under `test_autogalaxy/profiles/light/`; `test_profile_identity.py` and `files/profile_identity.json` byte-identical.
Lane: any
Issued: 2026-11-30
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/800

Slice 1 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profile_tests_parametrise_the_per_v.md`. Read its "What must not change", "The witness" and "Style" sections first; the plan and style were approved on 2026-11-30 and are closed. This slice changes no source under `autogalaxy/` and no test outside `test_autogalaxy/profiles/light/`.

It is the pilot: the parametrisation style it lands is the one slices 2 to 7 copy, so keep it plain.

## Scope

`test_autogalaxy/profiles/light/`: `standard/` (13 modules), `shapelets/` (3), `linear/` (3), `test_snr.py`, `test_decorators.py`. About 1,990 lines, 110 test functions and 115 collected tests in 20 modules at c56da9ae (slice-0 baseline; the per-module counts are in `tests.json` of the baseline ledger).

Measured repetition: in `light/standard`, 18 functions share one of 7 shapes once constants and the profile class are blanked (Gaussian, Eff, Chameleon, Moffat, Sersic each have three or four "image at one point for one configuration" tests); `shapelets/test_exponential.py` has 4 in 2 shapes. `light/linear` has no per-variant repetition (it tests the linear mechanism), so expect little change there; do not force it.

## Style (from the ledger, made concrete)

Per module, the single-point image checks become one table of compact one-line rows (maintainer ruling 2026-11-30, replacing `pytest.param`):

```python
# kwargs, point, expected, rel
@pytest.mark.parametrize(
    "kwargs, point, expected, rel",
    [
        (dict(intensity=1.0, sigma=1.0), (0.0, 1.0), 0.60653, 1e-2),
        (dict(intensity=2.0, sigma=1.0), (0.0, 1.0), 2.0 * 0.60653, 1e-2),
        ...
    ],
    ids=["sigma_1", "intensity_2_scales_linearly", ...],
)
def test__image_2d_from(kwargs, point, expected, rel):
    lp = ag.lp.Gaussian(centre=(0.0, 0.0), ell_comps=(0.0, 0.0), **kwargs)
    image = lp.image_2d_from(grid=ag.Grid2DIrregular([point]))
    assert image == pytest.approx(expected, rel)
```

- One case per line. If any row of a table is over 88 characters, wrap the table in `# fmt: off` / `# fmt: on` so black cannot spread it (black is not enforced in CI).
- Keep each expected value and tolerance exactly as written today (`2.0 * 0.60653` stays an expression, not a pre-computed literal, so the reader sees the scaling claim).
- Keep one module per source module; ids name the configuration.
- Tests that are about one behaviour (decorators, the linear mechanism, SNR) stay as plain functions unless two or more are the same shape.
- Drop exact duplicates and list them in the PR.

## Witness procedure

1. At the slice's start commit, run the profile tests with the plugin from `draft/refactor/autogalaxy/profiles_tests_parametrise_evidence/` (see its README) into `before/`. If the start commit is c56da9ae, the baseline kept at `Science/scratch/profile_tests_parametrise/baseline_c56da9ae/` can be used (taken with the same `check_ledger.py`).
2. On the branch, run the same into `after/`, against the same installed library (check `autogalaxy.__file__`).
3. `python check_ledger.py compare before/ after/` → 0 lost, 0 loosened. Paste its output, the per-module counts and the full-suite result into the PR.

## Not in this slice

Any module outside `light/`; library source; new checks beyond keeping each value checked.
