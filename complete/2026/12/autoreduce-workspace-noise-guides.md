## autoreduce-workspace-noise-guides
- issue: https://github.com/PyAutoLabs/autoreduce_workspace/issues/10
- completed: 2026-12-04
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/11
- summary: autoreduce_workspace guides updated for the PyAutoReduce#86 empirical HST noise default (k measured on blank sky to match sigma_5; R recorded as reference only). 13 files: noise_maps.py rewritten; hst_acs/step_by_step.py noise-by-hand measures k (hand/shipped = 1.0000); start_here.py, dials.py, target_spec.py gain the dial and the measured 2-5% legacy comparison; WFC3 IR/UVIS closures on sigma_5; Keck wording only. Merged as 8e17282. 9 of 11 scripts ran locally; the 2 WFC3/UVIS scripts fail at MAST acquisition (pre-existing, separate session), so the UVIS edits are untested. Heart dev-ship was STALE (repo not polled), opened and merged on human command. Finding: WFC3/IR k = 0.864 with R = 2.37 (cross-check agrees to 0.3%), unvalidated beyond one run. Not changed: llms.txt and AGENTS.md describe noise_maps.py as "the Casertano R factor" (incomplete, not wrong).

## Original prompt

# Update autoreduce_workspace guides for TargetSpec.noise_calibration

Type: feature
Target: autoreduce_workspace
Repos:
- autoreduce_workspace
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Issued: 2026-12-04
Consequence: judge
Witness: the three named scripts run without error against PyAutoReduce main, and none states that the shipped HST noise map applies the Casertano R by default
Review-minutes: 9
Unattended: ready
Lane: any

# Update autoreduce_workspace guides for TargetSpec.noise_calibration

Re-filed remainder of noise-empirical-calibration (PyAutoReduce#85, merged as PR #86,
368712d, 2026-12-04) by the /prm close-out. Record: `complete/2026/12/noise-empirical-calibration.md`.

Type: feature
Target: autoreduce_workspace
Repos:
- autoreduce_workspace
Themes:
- reduce
Difficulty: small
Priority: normal
Autonomy: supervised
Lane: any
Witness: the three named scripts run without error against PyAutoReduce main, and none states that the shipped HST noise map applies the Casertano R by default

## What changed upstream

PyAutoReduce now defaults to `TargetSpec.noise_calibration="empirical"` on the HST
AstroDrizzle path: `sigma = sqrt(k^2/W + max(sci,0)/t)` with k measured on blank sky and
recorded in `reduction.json` `noise.background_scale`; `"ivm"` (k = 1) and `"ivm_times_r"`
(the old R x IVM recipe, bit for bit) remain. `reduction.json` `noise.correlated_noise_factor`
now means the factor applied (1.0 unless `"ivm_times_r"`); the Casertano R moved to
`noise.casertano_r_reference` (still also `drizzle.correlated_noise_factor`). The R x IVM maps
were about 23% high on real ACS F814W mosaics (design doc parity appendix, 2026-12-03).

## Scripts to update

- `scripts/guides/noise_maps.py`: presents R as the correction applied to every resampled
  noise map; rewrite around the dial, k and the blank-sky measurement.
- `scripts/hst_wfc3_ir/step_by_step.py` (lines ~220-273): reads
  `provenance["noise"]["correlated_noise_factor"]` as R and compares it with the sky RMS;
  switch to `casertano_r_reference` / `background_scale` as appropriate.
- `scripts/keck_nirc2/start_here.py` (lines ~276, 313): Keck noise is unchanged (still R);
  check the wording only.
- `scripts/hst_acs/dials.py` (~115, 285): reads `drizzle.correlated_noise_factor`, still valid;
  consider adding the new dial to the dials tour.

<!-- formalised by the Intake (Conception) Agent on 2026-12-04 from file:/tmp/claude-1000/-home-jammy-Science/17758874-cdae-4ead-a826-d4834452d60e/scratchpad/ws_prompt.md -->
