Folded into data-reduction phase 4 (PyAutoReduce#108) on the human's ruling (2026-12-13), and
fixed by wave 4a, PyAutoReduce#109 (merged 2026-12-13). Gaia DR3 star-identity prior on every
adapter, anchored locus fallback with a guard, up-the-ramp saturation from DQ. See
`complete/2026/12/data-reduction-p4-star-tests.md` for the witness numbers. The separate
`psf_star_pass="no_cr"` follow-up stays open.

- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/97
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/109

## Original prompt

# Route A star selection on WFC3/IR rejects the real stars and keeps…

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
Witness: on the three SLACS F160W fields (program 11202) the route A star list contains the Gaia stars with G 17 to 20 and its median candidate concentration is within 10% of a point source
Review-minutes: 2
Unattended: ready
Verified: 2026-12-08 2e0cdfb3 (PyAutoReduce)
Lane: wsl-data

# Route A star selection on WFC3/IR rejects the real stars and keeps galaxies

Drafted by the F160W Session 1 agent (Opus 5.5, reduce_hst_f160w, 2026-12-07) for James.
Not filed; file through `/intake` if approved.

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
Witness: on the three SLACS F160W fields (program 11202) the route A star list contains the Gaia stars with G 17 to 20 and its median candidate concentration is within 10% of a point source

## Defect (measured on real output, PyAutoReduce main 368712d)

`autoreduce/pipeline.py` `_psf` computes the star selection's saturation cut as
`peak_max = saturation_fraction * adapter.saturation_dn / max_single_exposure_seconds`
= 0.7 x 78,000 / 599 s = 91 e-/s on the 0.065" mosaic (`wfc3_ir.py`: `saturation_dn=78_000.0`).

- WFC3/IR FLTs are up-the-ramp rate fits: a pixel that fills the well late in the ramp keeps a
  valid rate from its early reads. FLT DQ shows no saturation flag (256) at any Gaia star in
  these fields, G = 14.3 included (9.4 million e- over the exposure in its peak native pixel).
- Every Gaia star with G < 19.5 has a mosaic peak of 108 to 1,620 e-/s and is rejected.
- The cut also mixes a DN full well with an e-/s mosaic, and a native-pixel full well with a
  drizzled 0.065" pixel (about 1/4 of the native pixel's flux).
- `stars.find_stars` (`StarSelection`: `fwhm_pix=2.0`, `sharp_range=(0.4, 1.0)`,
  `round_limit=0.3`) has no point-source test that survives IR undersampling: 58 to 74
  candidates pass per field, their median F(r<2 px)/F(r<6 px) is 0.59 to 0.71 of the library
  PSF's, and only 6 to 9 are within 10% of a point source. 0 to 1 per field match Gaia.

Consequence: route A's F160W PSF is built mostly from compact galaxies: FWHM 0.25 to 0.31"
against 0.175 to 0.184" for the STScI library drizzled at the lens, and 4 to 7 x worse reduced
chi^2 on stars. (Separately, its 31 to 44% flat pedestal is the already-filed star-stamp
background bug, fixed by PyAutoReduce#99 (merged 2026-12-08;
`complete/2026/12/epsf-local-background.md`).)

## Evidence

`Science/development/reduce_hst_f160w/`: `results/tables/s1_stars.json` (candidates,
concentration, Gaia cross-match), `results/tables/s1_psf.json`, `results/session1.html`,
journal `wiki/project/2026-12-07-session1-f160w.md`.

## Fix (to be planned in /start_dev)

- For up-the-ramp IR (adapter flag), drop the full-well `peak_max`, or base it on the FLT DQ
  saturation / zero-read flags at the star (2048 signal-in-zero-read, 256) rather than a rate.
- Add a point-source test that works at any sampling (concentration against a model PSF, or a
  size cut in arcsec rather than pixels), and record how many candidates it removed.
- Consider Gaia as a prior for star identity where available.

## Witness

On the three SLACS F160W fields the route A star list contains the Gaia stars with G 17 to 20,
and the median candidate concentration is within 10% of the library PSF's.

<!-- formalised by the Intake (Conception) Agent on 2026-12-08 from file:/home/jammy/Science/Science/development/reduce_hst_f160w/wiki/project/drafts/bug_wfc3ir_star_selection.md -->

## Answers from the human
- Q53 (2026-12-10, shift 2026-12-08-pm question on PyAutoReduce#97): Gaia DR3 by default for every waveband whenever reachable, falling back to the field's own stellar locus when Gaia is unreachable or has too few stars (option 1 widened from IR-only to every adapter). Caveat: the 2026-12-08 18:47 evidence shows the locus fallback inherits the WFC3/IR size-cut problem. https://github.com/PyAutoLabs/PyAutoReduce/issues/97#issuecomment-7526138336
