# coord_func_f test asserts with a 187% tolerance

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: trivial
Autonomy: supervised
Priority: normal
Consequence: judge
Witness: `test_autogalaxy/profiles/mass/dark/test_abstract.py` coord_func_f (r < 1) asserts `pytest.approx([1.52069, 1.86967], 1.0e-4)` and passes (true values [1.52069199, 1.86967572], relative errors 1.3e-6 and 3.1e-6); full `test_autogalaxy` passes; check_ledger v2 compare shows only this assert's atoms changing (first element tightened, second element's old atom with expected 1.52069 replaced by expected 1.86967 at rel 1e-4).
Lane: any
Filed: 2026-12-01
Issued: 2026-12-01
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/810

## Request (human, 2026-12-01)

"Do this task here: “Fix near-vacuous coord_func_f assert in NFW test”" — flagged during the profile-tests parametrisation epic, slice 5 (PyAutoGalaxy#809).

`test_autogalaxy/profiles/mass/dark/test_abstract.py` (line 24 at main 3eb44e09) tests `ag.mp.NFWTruncatedSph(centre=(0.0, 0.0), kappa_s=2.0, scale_radius=10.0, truncation_radius=3.0).coord_func_f(grid_radius=np.array([0.5, 1.0 / 3.0]))` with `assert coord_f == pytest.approx(1.52069, 1.86967, 1.0e-4)`. pytest.approx is `(expected, rel, abs)`, so both elements are compared with 1.52069 at rel 1.86967 (187%) and abs 1e-4: a near-vacuous check. The intent is `pytest.approx([1.52069, 1.86967], 1.0e-4)`.

## Approved plan (2026-12-01)

1. Change that one assert to `pytest.approx([1.52069, 1.86967], 1.0e-4)`. Nothing else.
2. Verify: the module and full `test_autogalaxy` pass; check_ledger v2 compare against the start commit shows the expected single change (explained in the PR).
3. Branch from main **after** PyAutoGalaxy#809 (slice 5, which rewrites neighbouring lines of the same file) merges, to avoid a conflict.

Survey done 2026-12-01: this is the only `approx` with three positional numbers, or with a non-power-of-ten value in the tolerance slot, across the test suites of PyAutoGalaxy, PyAutoLens, PyAutoArray, PyAutoFit and PyAutoCTI (the `1e-1` tolerances found are deliberate; `5e-5` in cosmology/test_model.py is a real tolerance). True values computed at 3eb44e09: [1.52069199, 1.86967572].
