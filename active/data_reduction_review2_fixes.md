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
