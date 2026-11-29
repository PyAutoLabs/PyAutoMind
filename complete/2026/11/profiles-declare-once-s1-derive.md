## profiles-declare-once-s1-derive
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/785
- completed: 2026-11-29
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/786
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/786
- epic: pyautogalaxy-profiles-declare-each-profile-once (slice 1 of 8)
- summary: Added the private derivation helper `autogalaxy/profiles/_derive.py` (`derived_init_from`, `Derivation`) and `GeometryProfile.__init_subclass__`. It takes the keywords `fixed=`, `defaults=`, `init_from=`, `signature_from=` and `after_init=` on a class statement and compiles a real `__init__` from the parents' signatures; the docstring is the class summary plus the parents' parameter entries (the docs use `autoclass_content = "init"`), and the record is kept on `__derivation__`. Rewrote `light/linear` and `light/snr` as one declaration per class: the variant files went from 1312 to 369 lines (−622 net including the helper). `standard_lp_parent` now walks the MRO to the first non-linear light profile; `lmp_mapping_dict` stays until slice 2. Merged as 8ec186e5.
- witness: identity test 185/185 with the golden file unchanged; numeric_snapshot compare 0 on NumPy and JAX (same keys, baseline taken on 78cff709); test_derive.py 44 passed; full suite 2457 passed; PyAutoLens test_autolens 1161 passed against the branch; CI 3.12, 3.13, nojax and docs-build green.
- traps: black 26.x restyles unrelated lines (multi-line strings, a long dict literal), so revert any hunk you didn't write. `public-names` counts a new non-underscore module as public API, so the helper lives in `_derive.py`. `__derivation__` is inherited by undeclared subclasses (the `linear_operated` ones), so read it with `cls.__dict__`. Exceptions kept: `defaults={"radius_break": 0.01}` on the linear and SNR SersicCore; `fixed={"intensity": 0.1}` on lp_snr.ExponentialSph; `ShapeletPolarSph` hand-written because of its unused `phi`.
- notes: The keywords `init_from` and `signature_from` are implemented and tested on toy classes, ready for slice 2's light-and-mass profiles.

## Original prompt

# Profiles declare-once, slice 1: the derivation helper and the light variants

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: glance
Epic: pyautogalaxy-profiles-declare-each-profile-once
Phase: 1
Witness: `test_autogalaxy/profiles/test_profile_identity.py` (merged in slice 0, PyAutoGalaxy#784) passes unchanged, golden file untouched; `numeric_snapshot.py compare` (Mind evidence folder) reports 0 for every array, before and after on one machine; the `lp_instance_from` / `standard_lp_parent` tests and the full PyAutoGalaxy suite pass; the PyAutoLens unit tests pass against the branch.
Review-minutes: 8
Lane: any
Filed: 2026-11-29
Issued: 2026-11-29
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/785

Slice 1 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profiles_declare_each_profile_once.md`. Read its part A, "What must not change", "Exceptions" and "Decisions" first. The design is closed: class statements with keywords, read by `__init_subclass__` on `GeometryProfile`; parameter documentation derived from the parents.

## What to do

1. **The helper.** Write it in `autogalaxy/profiles/geometry_profiles.py`, or a private module it imports, starting from the prototype `derive.py` in `draft/refactor/autogalaxy/profiles_declare_once_evidence/`.
   - `GeometryProfile.__init_subclass__` accepts `fixed`, `added`, `init_from`, `signature_from`, `defaults` and `after_init`. It does nothing when none is given, and it calls `super().__init_subclass__`.
   - It compiles a real `__init__` with the parent's names, order, defaults and annotations, so that `inspect`, PyAutoFit, the JAX pytree registration and `deflections_memo._init_argument_names_from` see what they see today.
   - It records what the class was derived from, as a class attribute.
2. **Docstrings.**
   - The docs set `autoclass_content = "init"`, so the documentation must be on the generated `__init__`: the class's own one-line docstring, then a `Parameters` section assembled from the parents' entries for the parameters that remain, with the `added` parameters documented by the declaring class.
   - Fix the wrong copies on the way; for example, `lp_snr.SersicSph` documents an `intensity` it does not take.
3. **`light/linear/*.py` and `light/snr/*.py`.**
   - Turn every class that only restates a constructor into a one-declaration class statement, for example `class Sersic(lp.Sersic, LightProfileLinear, fixed={"intensity": 1.0})`.
   - The `Sph` classes become `fixed={"ell_comps": (0.0, 0.0)}` of their parent, keeping today's bases.
   - SNR classes use `added` for `signal_to_noise_ratio`, `fixed={"intensity": 0.0}` and `after_init` for `LightProfileSNR`.
   - Keep the declared exceptions:
     - `lp_linear.ShapeletPolarSph` takes `phi`;
     - `radius_break` differs: 0.01 in `lp_linear.SersicCore` and `lp_snr.SersicCore`, so give them `defaults=`;
     - `lp_snr.ExponentialSph` starts at `intensity = 0.1`; keep it, with a comment;
     - read any `__init__` that does more than pass through before converting it.
   - `light/operated` and `light/linear_operated` are already `pass` classes; leave them.
4. **`standard_lp_parent`.**
   - Read it from the derivation record in `light/linear/abstract.py`.
   - Keep the `lmp_mapping_dict` branch: the `lmp_linear` classes are converted in slice 2, which removes it.
   - The golden file pins today's answers, including that linear `Sph` classes map to the elliptical standard parent (`lp_linear.SersicSph` → `lp.Sersic`). The record must reproduce that, not "fix" it.
5. **Measure.** Report the line count before and after for `light/linear` and `light/snr`.

## Not in this slice

`light_and_mass_profiles.py` and `light_linear_and_mass_profiles.py` (slice 2); `Sph` and fixed-parameter constructors in `light/standard` and `mass/` (slice 3); anything that changes a name, a signature, a prior, an identifier or a computed value; the golden file; the profile tests.
