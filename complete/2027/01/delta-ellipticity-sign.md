- completed: 2027-01-01
- library-pr: https://github.com/PyAutoLabs/PyAutoCTI/pull/141
- workspace-pr: https://github.com/PyAutoLabs/autocti_workspace/pull/55

Fixed from chat, no issue. Merged on the human's command ("prm and merge once CI is green"). No independent review.

- **What changed:** `save_results_combined` read `(median, lower, upper)` of `af.marginalize` as `(median, upper, lower)`, so the error in `delta_ellipticity.json` was negative for every fit. It is positive now, with the same size. Three examples of autocti_workspace had the same swap, in four places.
- **The test** had no assertion. It now compares with the samples and pins no value.
- **Files saved before** have the right size and the wrong sign; "below the requirement" checks made on them passed whatever the value.
- **Not done:** the factor of four, `draft/bug/autocti/delta_ellipticity_factor_four.md`.

## Original prompt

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
Witness: test__save_results asserts a positive half-width equal to (upper - lower) / 2 of the samples and fails when the sign changes; test__delta_ellipticity stays a placeholder.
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

The change is in arctic, not in PyAutoCTI. **Open** (the human, 2027-01-01: "not sure keep placeholder"). Pin no value of `delta_ellipticity` and leave `test__delta_ellipticity` as the placeholder it is, until somebody who knows arctic confirms the factor. The sign of section 1 does not wait for this: its test compares with the samples, not with a fixed number.

## 3. Why nobody saw it

Commit `7b5f00e0` (9 March 2024) commented the assertions out "until CTI build moves to new arctic". `test_autocti/model/test_analysis.py` ends without an assertion, and `test_model_util.py::test__delta_ellipticity` is `assert True`. CI now builds arcticpy 2.7, but the values wait for section 2. The same commit removed `test__make_result__result_imaging_is_returned`; check whether another test covers it.
