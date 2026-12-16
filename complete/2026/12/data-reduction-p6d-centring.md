# data-reduction-p6d-centring

- shipped: 2026-12-16
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/139
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/143
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/25
- epic: data-reduction phase 6d

The lens-light centre is measured after the combine and its offset recorded (`reduction.json["centring"]`), with a warning above
0.1" or one output pixel. `TargetSpec(recentre="light")` makes the cutouts, PSF and frames at the measured centre, and refuses
when the measurement cannot be trusted. slacs1430 is 0.20" off and warns; slacs0252 (0.07") and slacs0946 (0.04") do not. 714 tests.

**The 0.02" recentring target was missed:** slacs1430 ends 0.034" off, because the mosaic is cut on whole pixels. Known limit: an
arc brighter than the lens, within 0.5", gives a steady centre on the arc.

PR 25 also carries the workspace text for 6c, 6e, the registration residuals and the WFC3/IR `driz_cr` default. Its smoke
scripts pass against main; the walkthroughs that need archive downloads were only compiled.

## Original prompt

# PyAutoReduce should check that the packaged cutout is centred on the lens

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: reducing slacs1430+4105 (WFC3/IR F160W, program 11202) from its catalogue RA/Dec writes a centring offset of about 0.22" to reduction.json and warns; with recentring on, the packaged lens light is within 0.02" of the cutout centre
Review-minutes: 2
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Phase: 6d

# PyAutoReduce should check that the packaged cutout is centred on the lens

Drafted by the F160W Session 2 agent (Opus 5.5, reduce_hst_f160w, 2026-12-08) on James's request:
"PyAutoReduce should have checks to ensure the output is centred on the lens".

Type: feature
Target: pyautoreduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: medium
Priority: normal
Autonomy: supervised
Lane: wsl-data
Witness: reducing slacs1430+4105 (WFC3/IR F160W, program 11202) from its catalogue RA/Dec writes a centring offset of about 0.22" to reduction.json and warns; with recentring on, the packaged lens light is within 0.02" of the cutout centre

## Why

The cutout is centred on the `TargetSpec` RA/Dec as given. A catalogue position can sit a few
tenths of an arcsec off the lens light, and nothing in the pipeline notices. Downstream modelling
assumes the lens is at (0, 0): the SLaM pipeline centres its circular mask, its over-sampling
(16x within 0.1") and its priors there. Measured in `Science/development/reduce_hst_f160w`
(0.065"/px, catalogue RA/Dec from the SLACS table):

| lens | light centroid − cutout centre |
|---|---|
| slacs0946+1006 | 0.06" |
| slacs1430+4105 | **0.22"** (3.4 px), so the central peak only gets 8x over-sampling |
| slacs0252+0039 | 0.06" |

Re-cutting 1430 on its measured light (RA 217.517017, Dec 41.099223 vs catalogue 217.517083,
41.099194) brought it to 0.011", with the noise calibration unchanged (k = 0.9038 both). The
project did this by hand, with an `--ra/--dec` override in its driver (`scripts/reduce_lens.py`).

## What (to be planned in /start_dev)

- After combine, measure the lens-light centre near the target: the peak of a lightly smoothed
  image within a small search radius (default 0.5"), refined by a flux-weighted centroid. Record the
  measured RA/Dec, the offset in arcsec and pixels, and the method in `reduction.json`.
- Warn above a threshold (default 0.1", or 1 output pixel, whichever is larger).
- An opt-in dial (e.g. `TargetSpec(recentre="light")`) that cuts the packaged products (data, noise,
  any WHT / mask cutouts) on the measured centre instead. This is a cutout from the existing mosaic,
  with no re-drizzle. Keep the catalogue position in the record.
- Make the measurement safe to fail. A bright arc, a companion or a saturated core can win the
  peak, so the measurement must report rather than silently move the cutout: refuse to recentre if
  the peak sits at the search-radius edge or the centroid is unstable between two smoothing scales.
- Library PSF / PSF-at-lens products that depend on the position: say which position they used.

## Witness

Reducing slacs1430+4105 from its catalogue RA/Dec records an offset of about 0.22" and warns; with
recentring on, the packaged lens light is within 0.02" of the cutout centre, and 0946 / 0252 (0.06")
do not warn.

<!-- formalised by the Intake (Conception) Agent on 2026-12-08 from file:/home/jammy/Science/Science/development/reduce_hst_f160w/wiki/project/drafts/feature_lens_centring_check.md -->
