- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/815
- completed: 2026-12-02
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/816
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/816
- summary: `test_profile_identity.py` recorded `str(inspect.signature(cls))`; Python 3.14 prints `Union[A, B]` as `A | B` and `Optional[X]` as `X | None`, so the golden file (written on 3.12/3.13) failed on 3.14 for the four profiles with unions in their signatures (lp_basis.Basis, lp_linear.LightProfileLinearObjFuncList, mp.InputDeflections, mp.InputPotential; PyAutoHands Python Version Matrix run 46424517429). The recorded signature now goes through `_pep604`, a bracket-aware, recursive rewrite into the 3.14 form; golden regenerated (4 signature lines, nothing else). Test-only, so no release obligation.
- witness: regenerated golden signatures equal the 3.14 CI output byte for byte; new tests pin the 4 CI string pairs (verified identical to the log) and nested/NoneType cases; identity module 190 passed on 3.12 and 3.13; full test_autogalaxy 2552 passed on 3.13; CI green. Not run on a local 3.14 stack (none installed) — the weekly matrix confirms.
- follow-up: `LightProfileLinearObjFuncList.__init__` has `regularization=Optional[AbstractRegularization]` (`=` for `:`), so its default is a typing object; offered as a separate task (changes that class's identity).
- traps: an identity/golden test that stores printed annotations is Python-version dependent; normalise the printed form before comparing.

## Original prompt

# Profile identity test fails on Python 3.14: golden file stores the Union[...] signature repr

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: medium
Status: formalised
Filed: 2026-12-02
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/815
Consequence: judge
Review-minutes: 15
Unattended: no
Lane: any
Witness: `test_autogalaxy/profiles/test_profile_identity.py` passes on Python 3.12, 3.13 and 3.14 against one golden file; the golden file's model identifiers, prior records and MROs are unchanged (only signature text changes form, if at all); a deliberate signature change still fails the test.

## Original request (human, 2026-12-02)

> Plan the 3 bugs

(From the /health review the same day: the PyAutoHands Python Version Matrix failed.)

## What happened

PyAutoHands `Python Version Matrix` (scheduled, run 46424517429, 2026-11-30), job
`unit_tests (3.14, PyAutoGalaxy, test_autogalaxy)`: 4 failed, 2525 passed. Failures include
`test__profile_identity_is_unchanged[mp.InputDeflections]`, `[mp.InputPotential]` and
`[lp_linear.LightProfileLinearObjFuncList]`:

```
signature:
  golden:  "(deflections_y: numpy.ndarray, ..., image_plane_grid: Union[numpy.ndarray, autoarray...Grid2D, ...Grid2DIrregular], ..."
  current: "(deflections_y: numpy.ndarray, ..., image_plane_grid: numpy.ndarray | autoarray...Grid2D | ...Grid2DIrregular, ..."
```

Python 3.14 prints `typing.Union[A, B]` as `A | B` (and `Optional[X]` as `X | None`). The test
records `str(inspect.signature(cls))` (line ~84), so the golden file, written on 3.12/3.13,
differs on 3.14. 3.14 is a supported version (PyAutoGalaxy classifiers; Hands matrix
"Required and supported: 3.12, 3.13, 3.14"), so the weekly matrix stays red until this is fixed.
PyAutoGalaxy's own CI (3.12/3.13) passes.

## Fix (test-only)

Make the recorded signature independent of the Python version: in `_normalise` (or a
dedicated signature formatter), rewrite the annotation text into one canonical form, e.g.
render every `Union[...]`/`Optional[...]` as PEP 604 `A | B` / `X | None`, by formatting
annotations from `typing.get_args` rather than by regex on the printed string. Regenerate the
golden file once with `python -m test_autogalaxy.profiles.test_profile_identity --write` and
review that only signature text changed. Do not weaken the comparison: the identifier, priors
and MRO checks stay exact.

## Check in step

Grep PyAutoLens, PyAutoArray and PyAutoFit for other golden files that store
`inspect.signature` text (same 3.14 failure mode) and list any found in the plan.
