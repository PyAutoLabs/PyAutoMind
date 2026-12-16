# frame-registration-residuals

- shipped: 2026-12-16
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/136
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/140
- epic: data-reduction phase 6

Frame registration residuals now come from the compact sources two exposures share (new `autoreduce.align.source_match`),
through the full distortion model. The old phase correlation returned the dither, up to 8 px, and called it reliable. On six
real HST visits the largest is now 0.29 px. With too few common sources, or agreement no better than chance, the residual is null.
Manifest version 4 adds `residual_error_px` and `n_registration_sources`.

Evidence: 691 tests; 96 image arrays identical to main on 24 exposures; 0 false matches in 5,880 null trials; known shifts
recovered to 0.001 px. The independent review found that chance cosmic-ray pairs passed as reliable; fixed before the PR.
Not run on real JWST data. Known limit: several unflagged bright columns on a star-poor field can still pass (simulated only).
Workspace text ships with data-reduction-p6d-centring.

## Original prompt

# Frame registration residuals are several pixels, and flagged reliable, on well-aligned exposures

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: on the three SLACS lenses in F160W and F814W, the manifest's per-frame residuals agree with star-position offsets measured on the same exposures to within the stated measurement floor, or are flagged unreliable; an injected shift is still recovered.
Review-minutes: 15
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Phase: 6c
Filed: 2026-12-16

Found during PyAutoReduce#134 (the Jacobian and roll in the frames manifest). `_relative_registration`
(`autoreduce/package/frames.py`) phase-correlates each frame cutout against the reference and records
`residual_dy_px` / `residual_dx_px` and the headline `max_registration_residual_px`. On cached data, at the
default 281 x 281 cutout, main gives these headline values with every frame flagged reliable:

| lens | F160W | F814W |
|---|---|---|
| slacs0946+1006 | 3.69 px | 5.30 px |
| slacs1430+4105 | 1.03 px | 8.02 px |
| slacs0252+0039 | 0.75 px | 0.26 px |

The reduce_hst_f160w project measured about 0.1 native px rms from star positions in F160W (up to about 0.25 px
between two 1430 exposures), so the F160W values are wrong. An 8 px (0.4") F814W error would be obvious in the
mosaics; nobody has measured F814W independently yet.

It matters because the manifest's `registration_note` tells users to use these residuals as the width of their
shift priors.

Not yet known: the cause. Candidates to test: the correlation locking onto noise or mask holes in a cutout that
is mostly blank sky; the reliability flag testing only the masked fraction, not whether the correlation peak is
significant. PyAutoReduce#19 and #27 set the current estimator and flag.

The 6c exposure product depends on this registration, so fix it with or before 6c.
