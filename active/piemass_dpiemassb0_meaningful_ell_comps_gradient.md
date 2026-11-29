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
