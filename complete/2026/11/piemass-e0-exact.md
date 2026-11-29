## piemass-e0-exact
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/777
- completed: 2026-11-29
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/780
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/780

- **Root cause:** KK Eq. 4.1.2 in `_ci05` / `_ci05f` is (1/√ε)·log(znum/zden), i.e. ∞·log(1) at ε = 0, so `_ellip` clipped ε ≥ 1e-5. Below the clip the profile was a fixed 1e-5 ellipse whose angle followed `ell_comps`, which made the JAX `ell_comps` gradient at e = 0 about 1000× wrong.
- **Fix (PyAutoGalaxy#780):** I* = −i(1−ε²)/2 · log1p(t)/t · v/zden with t = √ε·v/zden (new `_log1p_over_t`, `_v_over_zden`). It is regular at ε = 0 and exactly the circular PIE there; the lower clip is dropped. Accuracy: within 1e-15 of 60-digit mpmath for ε from 0 to 0.95. Values at ε ≥ 1e-5 are unchanged to 7e-14. The gradient at e = 0 matches finite differences to 1e-8.
- **Cost:** ~1.4× (NumPy) and 1.3–2× (JAX), measured on a loaded laptop.
- **Unchanged, documented:** the Hessian (`_mdci05`) and potential (`_pi05`) keep a local 1e-5 floor. The minor-axis points (0, 2·r·√ε) are a removable 0/0 (NaN exactly there, where main gave ±inf; ~250× more accurate nearby).
- **Validation:** new tests (Eq. 4.1.2 unchanged above the old clip, exactly spherical at e = 0, gradient vs Richardson finite differences); `test_autogalaxy` and `test_autolens` pass; smoke 11/11; independent gradient check.

## Original prompt

# PIEMass / dPIEMassB0: meaningful ell_comps gradient below the 1e-5 ellipticity clip

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- autolens_workspace_test
Difficulty: medium
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: a test that `jax.grad` of summed deflections w.r.t. `ell_comps` at e = (0, 0) and at |e| = 1e-7, 1e-6 matches a central finite difference taken at |e| ≥ 1e-4 extrapolated to 0, for PIEMass, dPIEMassB0 and their Sph forms; values unchanged for |e| > 1e-5.
Review-minutes: 14
Unattended: needs-slicing
Lane: any
Issued: 2026-11-29

# PIEMass / dPIEMassB0: meaningful ell_comps gradient below the 1e-5 ellipticity clip

Follow-up from PyAutoGalaxy#774 / #775 (mass-profile centres, last PR), agreed by the human when shipping it ("Ship it", leaving the clip as a documented limitation).

`PIEMass` and `dPIEMassB0` (and their Sph forms) clip |e| at 1e-5 in `_ellip` (`autogalaxy/profiles/mass/total/dual_pseudo_isothermal_mass.py`, ~L358 and ~L664). #775 nudges `ell_comps` off (0, 0) so `jax.grad` is finite at e = 0, but below the clip the profile is a fixed 1e-5 ellipse whose orientation follows `ell_comps`, so the angle derivative is huge and meaningless: grad ≈ (−20, 0) against a true derivative of ≈ (−0.02, −0.23) at e = 0. It is correct for |e| ≳ 1e-5. This matters for gradient-based samplers (NUTS/HMC) on near-circular dPIE galaxies, e.g. cluster members.

What to do: make values and gradients continuous through e = 0. The worker's suggestion was to blend linearly between the e = ±clip evaluations below the clip, which doubles the cost of every `ci05` call; look for a cheaper route first (e.g. a series in e for the circular limit, or evaluating the circular closed form plus a first-order term). Say what it costs in likelihood time (profile with the JAX likelihood scripts in autolens_workspace_test).

Witness: a test that `jax.grad` of summed deflections w.r.t. `ell_comps` at e = (0, 0) and at |e| = 1e-7, 1e-6 matches a central finite difference taken at |e| ≥ 1e-4 extrapolated to 0, for PIEMass, dPIEMassB0 and their Sph forms; values unchanged for |e| > 1e-5.

<!-- formalised by the Intake (Conception) Agent on 2026-11-29 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/2e178117-4431-464d-9817-017634962bbe/scratchpad/piemass_clip.md -->
