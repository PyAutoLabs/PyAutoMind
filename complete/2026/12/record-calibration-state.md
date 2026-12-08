Merged 2026-12-08 as PyAutoReduce#94 (e46fe5481) via human /prm; issue PyAutoReduce#93 closed.

What shipped: `reduction.json` records the calibration state and per-exposure facts — `acquire.exposure_facts`, one entry per combined exposure (file, rootname, asn_id, exptime, date/time, postargs, pattern, orientat, wcsname, per-chip mdrizsky/photflam), plus the CRDS context — and ACS `data.fits` now carries its filter (`FILTER1`/`FILTER2`). Finding C12 of `reduce_hst_f814w`.

Gates at PR-open: witness PASS on head 6308ecc (fresh slacs0946+1006 reduction); tests 335 passed, 3 skipped; review FINDINGS → fixed → CLEAN; Heart scoped STALE + heart-ack RED.

Human decision at /prm (2026-12-08): key name `acquire.exposure_facts` accepted (vs `acquire.exposures` as dicts). No change made to the PR before merge.

## Original prompt

# Record the calibration state and exposure facts a dataset depends on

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
Witness: a fresh reduction's reduction.json alone gives exposure times, dither offsets, CRDS context and PHOTFLAM, and data.fits carries FILTER2 = 'F814W'
Review-minutes: 2
Unattended: ready
Verified: 2026-12-08 2e0cdfb3 (PyAutoReduce)
Lane: wsl-data

# Record the calibration state and exposure facts a dataset depends on

Drafted by a Session 1 agent (reduce_hst_f814w, 2026-12-03); filed through `/intake` by the
Session 2 agent (Opus 5.5) on James's instruction, 2026-12-03.

Type: bug
Target: pyautoreduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: small
Priority: normal
Autonomy: supervised
Lane: wsl-data
Witness: a fresh reduction's reduction.json alone gives exposure times, dither offsets, CRDS context and PHOTFLAM, and data.fits carries FILTER2 = 'F814W'

## Defect (RESUME.md finding C12, confirmed on real output)

`reduction.json` written for slacs0946+1006 / slacs1430+4105 / slacs0252+0039 (main 442813e)
has top-level keys `written_at, software, target, instrument, acquire, align, drizzle, noise,
psf, bad_pixel_policy, package` and records none of:

- the CRDS context and the reference files bestrefs assigned (the sync runs on every reduction,
  `autoreduce/acquire/crds.py`, so a rerun can silently change them);
- PHOTFLAM / PHOTPLAM / zero point;
- per-exposure EXPTIME, visit / ASN id, POSTARG dither offsets, ORIENTAT, WCSNAME;
- the MDRIZSKY value subtracted per chip;
- the crds package version (`software` lists python, autoreduce, astropy, numpy, photutils,
  drizzlepac, astroquery) or the PyAutoReduce git commit (`autoreduce: 9999.0.0.dev0`).

Cutout headers: `autoreduce/package/cutout.py:30` copies `FILTER`, which the ACS drizzle
header does not carry (ACS uses `FILTER1` / `FILTER2`), so `data.fits` has no filter at all
(checked: header keys after the WCS are only `BUNIT, EXPTIME, TEXPTIME, INSTRUME, TELESCOP`).
`psf.fits` and `psf_full.fits` have no header beyond the FITS minimum.

## Evidence

`dataset/reduced/default/<lens>/reduction.json` and `data.fits` headers in this project.
The per-exposure facts the pipeline should record are in the project's own
`dataset/reduced/default/<lens>/exposures.json` (written by `scripts/reduce_lens.py`).

## Fix (to be planned in /start_dev)

Add an `acquire.exposures` list (rootname, asn_id, exptime, postarg1/2, orientat, wcsname,
mdrizsky per chip), a `calibration` block (crds context, bestrefs per exposure, photflam,
photplam), crds version and git commit in `software`; copy `FILTER1`/`FILTER2` into cutout
headers; write PSF headers.

## Witness

A fresh reduction's `reduction.json` alone lets a reader recover exposure times, dither
offsets, CRDS context and PHOTFLAM; `data.fits` carries `FILTER2 = 'F814W'`.

<!-- formalised by the Intake (Conception) Agent on 2026-12-03 from file:/home/jammy/Science/Science/development/reduce_hst_f814w/wiki/project/drafts/bug_provenance_gaps.md -->
