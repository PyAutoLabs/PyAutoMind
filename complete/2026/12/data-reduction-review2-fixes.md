Blockers and group A of the second Astra review of the data-reduction epic (review fixes, group B,
phase 5, phase 6a), ruled "fix blockers and A" by the human on 2026-12-13.

- Blocker 1: the library PSF (stdpsf) now injects a common count rate (x EXPTIME for electron arrays)
  and reproduces the science IVM weights. Measured: AstroDrizzle IVM never reads ERR; it is
  flat^2/(dark + sky*flat + RN^2) x EXPTIME^2/scale^4, and globalmin+match uses the global-minimum sky.
- Blocker 2: the ACS focus fit uses the star-fit DQ policy (saturated cores refused).
- Group A: full-WCS grid check, absolute drizzle paths, safe library download/cache, footprint panel,
  held-out vs in-sample report labels, applied vs measured k, stale frames on reruns, matched-fit
  minimums, Gaia cache validation, weight type per backend, focus record; workspace: ACS walkthrough
  after work/ cleanup, WFC3 PSF default text, UVIS legends. The human added: S/N panel starts at 0.

Witness: slacs0946 F814W stdpsf kernel within 1.1e-3 of the 6a kernel; held-out 1.403 vs 1.402.
598 tests pass. CI was red once (a new test imported drizzlepac); fixed by a skip (8082f72).

Open: group B (findings 5 mixed SM3/SM4, 12 maturity note text, 13 reproduction-evidence checks)
awaits a ruling. Also filed this session: north-up switch follow-ups
(`draft/bug/autoreduce/nirc2_mosaic_wcs_must_stop_claiming_north_up_before_default_switch.md`,
`draft/docs/autoreduce/orientation_wording_when_north_up_default_ships.md`).

- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/119
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/120
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/18

## Original prompt

# Data reduction: fix the second Astra review's blockers and group A

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
- autoreduce_workspace
Themes:
- reduce
- psf
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: each fixed finding has a regression test that fails on the old code; a two-exposure unequal-duration library PSF test weights by exposure time; the ACS step_by_step walkthrough runs to the end against a prepared reduction; one F814W stdpsf witness lens (equal exposures) gives a kernel unchanged within float tolerance.
Lane: wsl-data
Epic: data-reduction
Filed: 2026-12-13
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/119

Second Astra review of the data-reduction epic (review fixes, group B, phase 5, phase 6a):
`Science/scratch/data_reduction_astra_review_2/astra_review.md`, triage `TRIAGE.md` there.
The human ruled (2026-12-13): "Fix blockers and A". Group B (findings 5, 12, 13) waits for a ruling.

## Scope
Blockers:
1. Library PSF mis-weights unequal-duration ACS/UVIS exposures (fixed injected counts on electron
   arrays; ERR=1 with IVM). Inject a common count rate x EXPTIME; reproduce the science weights.
2. ACS focus fit uses the science DQ policy (336, incl. saturated 256); use `star_fit_dq_policy`.
Group A: 3 (ACS step_by_step walkthrough fails after work/ deletion; final_scale None; sky term),
4 (`_check_same_grid` ignores CD/PC, default rtol), 6 (relative work_dir paths after chdir),
7 (download cache: shared .part, truncation, manifest races), 8 (footprint panel east flip, RA wrap),
9 (report labels in-sample scores as held-out; rebuilt vs delivered kernel), 10 (report shows
measured k as applied for ivm runs), 11 (stale frames/ products on reruns), 14 (matched fit
underdetermined), 15 (Gaia cache NaN radius / optional columns), 16 (library cache counted as
evictable), 17 (WHTTYPE for JWST/NIRC2), 18 (WFC3 start_here default text; UVIS figure panel titles
-> legends), 19 (focus dof and fallback focus record).

Added by the human mid-task (2026-12-13): "signal to noise cant be negative but the colorbar is" -
the reduction.png S/N panel runs from 0 (negatives clipped) on a sequential colormap.
