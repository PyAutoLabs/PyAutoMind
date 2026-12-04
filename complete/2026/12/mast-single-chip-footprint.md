# MAST query keeps direct exposures with single-chip footprints

Merged 2026-12-04: PyAutoReduce#88 (ceb8eb9), closes PyAutoReduce#87.

**Cause.** MAST cone searches match on `s_region`. The direct WFC3/UVIS F390W association
rows for SDSS J0252+0039 (`ibzi01010`/`ibzi02010`, program 12898) carry a one-chip
footprint 0.6-1' from the target, so the 0.5' cone returned only HAP rows and the
direct-only hygiene left none. Widening the radius alone pulls in a DARK
(`ic7479010`, program 13076, intentType calibration).

**Fix.** `autoreduce/acquire/mast.py`: query a cone padded by `FOOTPRINT_PAD_ARCMIN` (3'),
keep rows whose centre is within the requested radius or whose footprint contains the
target (`covers_target`, `footprint_contains`, `parse_s_region`), drop calibration-intent
rows. New `test_autoreduce/test_mast_selection.py`.

**Evidence.** 328 tests passed; Witness PASS (UVIS F390W -> ibzi01010, ibzi02010); ACS
J0008-0004 and WFC3/IR J0252 selections unchanged vs main; `hst_wfc3_uvis/start_here.py`
and `step_by_step.py` (workspace 8e17282) run end to end: 8 exposures, noise floor /
sigma_5 = 0.971, sky RMS 0.00221 e-/s vs published 0.002 (1.106), weight uniformity 0.094.
Heart dev-ship STALE (PyAutoReduce not polled), PR opened with human approval.

## Original prompt

# MAST query misses direct exposures whose footprint covers one chip

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: mast.query_exposures(43.188375, 0.666222, instruments.get('wfc3_uvis'), 'F390W') returns ibzi01010 and ibzi02010 (program 12898) and no calibration rows
Review-minutes: 3
Unattended: ready
Lane: wsl-data
Issued: 2026-12-04

Filed by an Opus 5.5 session on James's instruction, 2026-12-04, after diagnosis.

## Symptom

`autoreduce_workspace/scripts/hst_wfc3_uvis/start_here.py` and `step_by_step.py` fail at
acquire against PyAutoReduce main (368712d):

    LookupError: no direct WFC3/UVIS F390W observations at (43.188375, 0.666222) within 0.5 arcmin

## Diagnosis

Coordinates and filter are correct (SDSS J0252+0039, Bayer et al. 2018 F390W = program 12898,
visits ibzi01/ibzi02, 2 x 2276 s). MAST cone searches match on the footprint (`s_region`). The
direct association rows `ibzi01010`/`ibzi02010` carry a single-chip polygon whose nearest edge
is 0.6-1 arcmin from the target (target sits on the other UVIS chip; their `s_ra/s_dec` are
0.18" from target). At 0.5 arcmin only HAP rows (two-chip polygons) match, and the direct-only
filter then removes everything. Widening the radius alone is unsafe: at 1 arcmin a DARK
calibration row (`ic7479010`, program 13076, intentType=calibration) passes hygiene.

## Fix (human-approved plan)

In `autoreduce/acquire/mast.py`:
1. Query MAST with the radius padded by a fixed margin (~3 arcmin, larger than an HST detector).
2. Post-filter: keep a row if its `s_ra/s_dec` lies within `radius` of the target OR the target
   lies inside any polygon of its `s_region`.
3. Drop `intentType == "calibration"` rows.
4. Unit tests with a fake observation table (single-chip footprint kept, calibration dropped,
   far pointing dropped, HAP still dropped).

No workspace changes expected; re-run both UVIS scripts and report the noise-validation
numbers.
