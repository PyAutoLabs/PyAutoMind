# delta_ellipticity: the saved error is always negative, and arctic 2.7 made the value four times larger

Type: bug
Target: autocti
Repos:
- PyAutoCTI
- autocti_workspace
Difficulty: small
Autonomy: supervised
Priority: high
Status: draft
Consequence: judge
Witness: test__save_results and test__delta_ellipticity assert values again; the first asserts a positive half-width equal to (upper - lower) / 2 of the samples, and both fail when the sign or the factor changes.
Review-minutes: 10
Unattended: needs-human
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2, from a test which has no assertion.

## 1. Sign, a clear fault

`af.marginalize` returns `(median, lower, upper)` (`autofit/non_linear/samples/pdf.py:485`). `autocti/model/analysis.py`, lines 87-90, unpacks it as `(median, upper, lower)`, so `(upper - lower) / 2` is negative for every fit. The value goes to `delta_ellipticity.json` as the Israel et al. requirement on the spurious ellipticity. Its size is right, its sign is not. Anything which tests it with `<` against a requirement always passes.

The same swap is in autocti_workspace: `scripts/dataset_1d/results/examples/cti.py:126` and `samples.py:446` (read), and `scripts/dataset_1d/advanced/database/examples/models.py:121` and `156` (to check). The lens and galaxy workspaces have the right order.

## 2. Factor four, for the human

`TrapInstantCapture.delta_ellipticity` of arcticpy 2.7 has a leading `4.0 * density`. Measured with 2.7 against the values the tests held until March 2024:

| | old test | now | ratio |
|---|---|---|---|
| saved half-width, three samples | -0.40364985 | -1.61459940 | 4.000 |
| `CTI1D`, two traps | 0.57029 | 2.28117703 | 4.000 |

The change is in arctic, not in PyAutoCTI. **Decide** whether the factor is meant (then pin the new values) and whether any result or requirement was compared across the two versions.

## 3. Why nobody saw it

Commit `7b5f00e0` (9 March 2024) commented the assertions out "until CTI build moves to new arctic". `test_autocti/model/test_analysis.py` ends without an assertion, and `test_model_util.py::test__delta_ellipticity` is `assert True`. CI now builds arcticpy 2.7, so they can come back. The same commit removed `test__make_result__result_imaging_is_returned`; check whether another test covers it.
