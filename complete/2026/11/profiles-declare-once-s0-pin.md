## profiles-declare-once-s0-pin
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/783
- completed: 2026-11-29
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/784
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/784
- epic: pyautogalaxy-profiles-declare-each-profile-once (slice 0 of 8)
- summary: Added `test_autogalaxy/profiles/test_profile_identity.py` and the golden file `test_autogalaxy/profiles/files/profile_identity.json`. For each of the 184 public names in ag.lp, lp_linear, lp_operated, lp_linear_operated, lp_snr, lp_basis, mp, lmp, lmp_linear and ps, they pin class path, full MRO, signature, every default prior with its parameters (`prior.dict()` without `id`), and the model identifier (146) or today's model error. They also pin `standard_lp_parent` of the 41 linear classes. Merged as 78cff709; test-only, no library source changed.
- witness: 185 tests pass in about 1.6 s. The snapshot under pytest equals the one outside pytest and matches the intake baseline at 800806ef apart from the stricter fields. Mutation checks (a linear prior's sigma, the default of lp.Sersic, the base order of lmp.Sersic, one lmp_mapping_dict entry) each fail the test. Full suite 2413 passed, 11 skipped. CI: 3.12, 3.13 and nojax green.
- regenerate on purpose only: `python -m test_autogalaxy.profiles.test_profile_identity --write`
- traps: defaults that print a memory address or module path are normalised (`LightProfileLinearObjFuncList`). `standard_lp_parent` is read from `cls.__new__(cls)`, because the shapelets need constructor arguments. Linear `Sph` classes map to the elliptical standard parent (lp_linear.SersicSph → lp.Sersic), pinned as is. The local test environment needed numba installed for the full suite.
- notes: Heart dev-ship gate GREEN only after PyAutoLens was attached to the remote session; until then PyAutoLens CI was unreadable and the verdict STALE. The `batch slice` tool refused the 8-slice cut (2–4 child cap) and misread the tiers of slices 4–6, so child prompts are written by hand, one per slice as its predecessor merges.

## Original prompt

# Profiles declare-once, slice 0: pin profile class identity with a golden test

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Epic: pyautogalaxy-profiles-declare-each-profile-once
Phase: 0
Witness: the new `test_autogalaxy/profiles/test_profile_identity.py` passes on unchanged PyAutoGalaxy main against its committed golden file (184 public names, 146 with a model identifier at 800806ef, plus `standard_lp_parent` of every linear class), and the rest of the PyAutoGalaxy suite is unaffected.
Review-minutes: 5
Lane: any
Filed: 2026-11-29
Issued: 2026-11-29
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/783

Slice 0 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profiles_declare_each_profile_once.md`. Read its "What must not change" section first. The design and the four decisions in that prompt are closed. This slice changes no source under `autogalaxy/`.

## What to do

Turn `identity_snapshot.py` (in `draft/refactor/autogalaxy/profiles_declare_once_evidence/`) into a PyAutoGalaxy unit test against a committed golden file, so slices 1 to 7 are checked by CI instead of by a script run by hand.

1. `test_autogalaxy/profiles/test_profile_identity.py`: port `snapshot()` over the ten namespaces (`lp`, `lp_linear`, `lp_operated`, `lp_linear_operated`, `lp_snr`, `lp_basis`, `mp`, `lmp`, `lmp_linear`, `ps`). For each public class, record:
   - the full class path;
   - the MRO with **full** module paths (the baseline shortens them, so the light and mass `chameleon.Chameleon` look the same);
   - `inspect.signature`;
   - prior paths and count;
   - each prior's class and **all** of its parameters (the baseline records Gaussian priors as `GaussianPrior[]`, because mean and sigma are not in `__dict__` under those names);
   - `Identifier(af.Model(cls))`, or the model error when a default model cannot be built.
2. Also record `cls().standard_lp_parent` (its class path) for every `LightProfileLinear` subclass.
3. Compare against the golden file `test_autogalaxy/profiles/files/profile_identity.json` one class and one field at a time, so a failure names the class and the field.
4. Regenerate the golden file only on purpose, through a documented entry point (for example `python -m test_autogalaxy.profiles.test_profile_identity --write`), never as a side effect of a test run.
5. Before committing the golden file:
   - check that the snapshot taken under pytest, where conftest pushes `test_autogalaxy/config`, matches one taken outside pytest;
   - diff it against `identity_baseline.json` (184 names, 146 identifiers). Explain any difference beyond the stricter fields in the PR.
6. Time the test against the unit-test timing gate.

`numeric_snapshot.py` stays a script in the Mind evidence folder: its arrays depend on the platform's maths libraries, so later slices compare before and after on one machine instead of committing them.

## Not in this slice

Any change under `autogalaxy/`; slices 1 to 7 (each is filed when the one before it merges).
