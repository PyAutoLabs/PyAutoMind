## Outcome

Merged https://github.com/PyAutoLabs/PyAutoReduce/pull/86 (368712d, 2026-12-04); issue
https://github.com/PyAutoLabs/PyAutoReduce/issues/85 closed.

`TargetSpec.noise_calibration` (default `"empirical"`): the HST AstroDrizzle noise map is
`sqrt(k^2/W + max(sci,0)/t)` with k = sigma_5 / RMS(1/sqrt(W)) measured on blank sky of the
full mosaic (`rms.measure_background_scale`), recorded in `reduction.json`; `"ivm"` (k = 1);
`"ivm_times_r"` reproduces the pre-change R x IVM maps bit for bit. The R x IVM maps were about
23% above sigma_5 on real ACS F814W mosaics.

## Evidence

Science project `reduce_hst_f814w`, page `wiki/project/2026-12-03-session2-noise-calibration.md`:
k = 1.134 / 1.167 / 1.099 (slacs0946+1006 / slacs1430+4105 / slacs0252+0039); background term /
sigma_5 = 0.990 on all three; data.fits and ivm_times_r noise identical to the pre-change run;
like-for-like autocorrelation agrees with sigma_5 within 0.4%. Tests 322 passed (23 new); PR CI
green on 3.12 and 3.13. Heart read STALE at ship (PyAutoReduce not polled); shipped with
James's go-ahead.

## Residuals and follow-ups

- Full map / sigma_5 = 1.044 on slacs1430+4105 under the independent Session 1 mask: sky
  pedestal in the Poisson term + that mask's bias. Filed:
  `draft/bug/autoreduce/residual_sky_pedestal_enters_the_hst_noise.md`.
- Flat 3 px autocorrelation sum +7% (background plateau at 2 to 4 px); James chose sigma_5.
- Workspace guides re-filed:
  `draft/feature/autoreduce_workspace/update_autoreduce_workspace_guides_for_targetspe.md`.
- Not touched: JWST (`noise_map_from_error` still applies R), Keck.
- `draft/research/pyautoreduce/acceptance_noise_rebaseline.md` is largely answered by the
  design-doc appendix; left standing for James to retire.

## Original prompt

# The HST noise map applies Casertano R on top of an IVM…

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: medium
Autonomy: supervised
Priority: high (scales every chi-squared and evidence difference)
Status: formalised
Issued: 2026-12-03
Consequence: judge
Witness: with noise_calibration="empirical", blank-sky noise map / sigma_5 = 1.00 within 3% on the three SLACS reductions, and "ivm_times_r" reproduces the Session 1 default maps exactly
Review-minutes: 2
Unattended: ready
Lane: wsl-data

# The HST noise map applies Casertano R on top of an IVM weight that already exceeds the pixel RMS

Drafted by a Session 1 agent (reduce_hst_f814w, 2026-12-03); decision (James) added and filed through
`/intake` by the Session 2 agent (Opus 5.5), 2026-12-03.

Type: bug
Target: pyautoreduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: medium
Priority: high (scales every chi-squared and evidence difference)
Autonomy: supervised
Lane: wsl-data
Witness: with noise_calibration="empirical", blank-sky noise map / sigma_5 = 1.00 within 3% on the three SLACS reductions, and "ivm_times_r" reproduces the Session 1 default maps exactly

## Defect

`autoreduce/noise/rms.py:68` returns `R * sqrt(max(sci,0)/t + 1/W)` with R = 1.364 at pixfrac
0.8 (`rms.py:20-40`, applied from `pipeline.py:468-473`). R converts a *measured* drizzled pixel
scatter into the uncorrelated-equivalent noise; the code applies it to `1/sqrt(W)`, which is
not the pixel scatter.

## Evidence (T1, measured on the three default mosaics, main 442813e)

Blank-sky 20 x 20 px blocks on the full mosaic (sources masked by segmentation + 5 px dilation,
> 6" from the lens, weight std/mean < 0.1 within the block). Medians over blocks; 16-84 % in
brackets. `sigma_n` = std of n x n block sums / n (mean-subtracted, dof-corrected), i.e. the
per-pixel noise a chi-squared on scale n sees.

| | slacs0946+1006 | slacs1430+4105 | slacs0252+0039 |
|---|---|---|---|
| blocks | 21172 | 19809 | 21554 |
| pixel RMS (e-/s) | 0.00819 | 0.00600 | 0.00630 |
| median 1/sqrt(W) | 0.01012 | 0.00724 | 0.00790 |
| 1/sqrt(W) / RMS | 1.238 [1.17, 1.31] | 1.209 [1.14, 1.28] | 1.265 [1.20, 1.33] |
| shipped noise / RMS | 1.717 [1.63, 1.81] | 1.715 | 1.744 |
| sigma_5 / RMS | 1.388 | 1.386 | 1.370 |
| sigma_10 / RMS | 1.458 | 1.471 | 1.452 |
| sigma_20 / RMS (40 px blocks) | 1.554 | 1.596 | 1.557 |
| adjacent-pixel corr x / y | 0.186 / 0.188 | 0.199 / 0.183 | 0.181 / 0.183 |
| R applied | 1.364 | 1.364 | 1.364 |

- If the shipped recipe were right, 1/sqrt(W) / RMS would be 1.0 and shipped / RMS would be
  1.364. Measured: 1.21 to 1.27 and 1.72 to 1.74. **Inconsistent with the shipped recipe.**
- A1 predicted 1/sqrt(W) / RMS = 1.364 and shipped / RMS = 1.86. Measured 1.21 to 1.27 and
  1.72 to 1.74. **Inconsistent with the exact A1 numbers**; the measured values lie between
  the two hypotheses.
- At the drizzle-correlation scale (5 x 5 sums) the uncorrelated-equivalent noise is
  1.37 to 1.39 x RMS, which is R x RMS within 2 %. So R correctly describes the pixel-scale
  correlation, and the noise a chi-squared sees is 1.37 / 1.24 = about 1.10 x 1/sqrt(W)
  (0946), not 1.364 x. The shipped map is about 1.24 x (0946: 1.717 / 1.388) above
  sigma_5; the R-free map is about 0.89 x of it.
- sigma_n keeps rising past n = 5 (1.45 at 10, 1.55 to 1.60 at 20): there is noise power on
  scales beyond the drizzle kernel that neither recipe models (cause not identified; candidates:
  unmasked faint sources, sky structure, CTE-correction noise).
- Legacy parity (T4, 0.5" to 3" annulus, registered): shipped noise / legacy noise = 1.325,
  1.329, 1.305; R-free / legacy = 0.971, 0.974, 0.957. With sky-subtracted data flux ratios of
  1.002, 1.002, 1.004, the legacy maps sit 3 to 5 % above the R-free IVM noise. Legacy
  noise / legacy blank-sky pixel RMS = 1.447, 1.440, 1.486.

Tables: `results/tables/t1_noise_default.json`, `t4_legacy_default.json`; script
`scripts/t1_noise.py`.

## Decision (James, 2026-12-03)

"Calibrate to measured: scale the weight-map noise so its blank-sky level equals the block-sum
noise, and record the scalar in reduction.json." The target is `sigma_5` (5 x 5 block sums,
the drizzle-correlation scale; about 7% above legacy). The rise at 10 and 20 px is background
structure that a per-pixel noise map should not absorb: record those ratios, do not calibrate
to them.

## Fix

1. Recipe (`autoreduce/noise/rms.py`, HST AstroDrizzle path only):
   `sigma_i = sqrt(k^2 / W_i + max(sci_i, 0) / t)`. `k` scales the background (weight-map)
   term only; no R in the product. The source Poisson term is unchanged (per-pixel effective
   exposure, finding A3, is a separate fix).
2. Measure `k` on the full mosaic in the noise stage: mask sources (dilated) and a 6" circle
   on the target; tile blank sky into blocks with no masked pixel and near-uniform full-depth
   weight; per block `sigma_5` (std of 5 x 5 sums / 5, dof-corrected) over RMS of
   `1/sqrt(W)`; `k` = median ratio. Too few clean blocks: raise, naming
   `noise_calibration="ivm"` as the opt-out. No silent fallback.
3. Dial `TargetSpec.noise_calibration`: `"empirical"` (new default), `"ivm"` (k = 1, no R),
   `"ivm_times_r"` (old behaviour exactly).
4. `reduction.json` `noise` block: mode, `background_scale`, pixel RMS, median `1/sqrt(W)`,
   `sigma_5`, `sigma_10`, adjacent-pixel correlation x / y, number of blocks, block size,
   Casertano R as a reference, and R from the blank-sky autocorrelation (lags within 3 px) as
   a cross-check. Update the refactor witnesses that byte-compare `reduction.json`.
5. Tests (numpy only): known k recovered on synthetic correlated noise; the three modes; the
   too-few-blocks failure; `"ivm_times_r"` reproduces today's output bit for bit.
6. Docs: `rms.py` module docstring (finding C13); `docs/design/hst_acs_pipeline.md` stage 4
   and the parity appendix, replacing the spike and 2026-07-09 readings with these
   measurements; say plainly the R x IVM maps were about 23% high.
7. Leave alone and say so in the PR: the JWST path (`noise_map_from_error` also applies R),
   Keck, and the workspace (`autoreduce_workspace/scripts/guides/noise_maps.py` follow-up via
   `/start_workspace` after the library PR merges).

Full brief: `~/Science/Science/scratch/pyautoreduce_f814w_handoff_2026-12-03/SESSION2.md`.

## Witness

On the three SLACS reductions with `noise_calibration="empirical"`, blank-sky noise map /
`sigma_5` = 1.00 within 3%; k about 1.12, 1.15, 1.08 (0946, 1430, 0252); `"ivm_times_r"`
reproduces the Session 1 default maps exactly; `data.fits` identical across the three modes.

<!-- formalised by the Intake (Conception) Agent on 2026-12-03 from file:/home/jammy/Science/Science/development/reduce_hst_f814w/wiki/project/drafts/bug_noise_casertano_r_on_ivm.md -->
