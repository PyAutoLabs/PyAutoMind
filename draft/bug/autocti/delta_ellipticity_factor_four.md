# delta_ellipticity of arctic 2.7 is four times the value the tests held

Type: bug
Target: autocti
Repos:
- PyAutoCTI
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Witness: test__delta_ellipticity asserts the confirmed values of CTI1D and CTI2D, in place of assert True.
Review-minutes: 5
Unattended: needs-human
Lane: any
Filed: 2027-01-01

Split from `complete/2027/01/delta-ellipticity-sign.md`: the sign is fixed (PyAutoCTI#141), this is not.

`TrapInstantCapture.delta_ellipticity` of arcticpy 2.7 has a leading `4.0 * density`. Measured with 2.7 against the values the tests held until March 2024:

| | old test | now | ratio |
|---|---|---|---|
| saved half-width, three samples (size only) | 0.40364985 | 1.61459940 | 4.000 |
| `CTI1D`, two traps | 0.57029 | 2.28117703 | 4.000 |

The change is in arctic, not in PyAutoCTI. **Open** (the human, 2027-01-01: "not sure keep placeholder"). Pin no value until somebody who knows arctic confirms the factor.

**Then:** commit `7b5f00e0` (9 March 2024) commented the assertions of `test_model_util.py::test__delta_ellipticity` out, and it is `assert True` now. Put them back with the confirmed values. The same commit removed `test__make_result__result_imaging_is_returned`; check whether another test covers it.
