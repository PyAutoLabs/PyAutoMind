# Group subhalo sensitivity script fails the JAX trace preflight (free H0/Om0)

Type: bug
Target: autolens_workspace
Repos:
- autolens_workspace
Themes:
- lens
- release
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Issued: 2026-12-08
Consequence: glance
Witness: scripts/group/features/advanced/subhalo/sensitivity/start_here.py passes under the release profile (PYAUTO_TEST_MODE=1, PYAUTO_SKIP_FIT_OUTPUT=0, PYAUTO_SKIP_VISUALIZATION=0) inside the 1800s cap, and the next Heart Release Integrate autolens/group shard is green

Request (human, health chat, 2026-12-08): "Yeah do that continue" — fix the Heart RED
reason "release validation FAILED (stage integrate)".

## Evidence

- Heart Release Integrate run 47810327120 (2026-12-07): the only failing script in
  `integrate / run_scripts (3.12, autolens, group)` is
  `scripts/group/features/advanced/subhalo/sensitivity/start_here.py`, FAIL (3.6s) on
  the first run and the Stage 3 retry: "This is the trace preflight ... the likelihood of
  AnalysisImaging (use_jax=True) must be traceable by jax.jit".
- Reproduced locally: `TracerArrayConversionError` at
  `autogalaxy/cosmology/model.py:596` (`H0 = xp.asarray(self.H0)`), reached from
  `dPIEMassSph.__init__` -> `_b0_from_lenstool_sigma`.
- Cause: the companions' `af.Model(al.mp.dPIEMassSph)` fixes centre, r_core, r_cut and
  both redshifts but leaves `H0` and `Om0` as free priors (prior count 9 -> they are
  sampled), so the cosmology is traced through the NumPy path.
- Siblings already pin them: `group/start_here.py` lines 283-284 and 312-313,
  `weak/features/strong_lensing/a2744.py` (`mass.H0 = 67.66`, `mass.Om0 = 0.30966`).
- Script added 2026-12-06 (1813f891, 53cd8e51; complete/2026/12/group-subhalo-sensitivity.md).
  The per-PR smoke profile does not reach the preflight, so PR CI stayed green.

## Fix

1. Pin `mass.H0 = 67.66` and `mass.Om0 = 0.30966` on the companions' `dPIEMassSph`
   model, with the sibling's comment ("pinned: model constants, not parameters to sample").
2. Measure the script under the release profile against the 1800s cap. With the pin, a
   local scratch run cleared the preflight and ran >900s still on cell 1 of the 3x3 grid
   (`number_of_steps = 3`). If it does not fit, reduce `number_of_steps` to 2 (as the
   imaging sibling does) and update the prose that names the bin centres
   (-4.0, 0.0, +4.0 arcsec).
3. After merge, re-run Heart Release Integrate and refresh Heart.

Corrective path: Heart RED, AUTONOMY.md "Corrective-PR exception for Heart RED".
