Merged 2026-12-08 as PyAutoReduce#92 (5bd6c9451) via human /prm; issue PyAutoReduce#91 closed.

What shipped: `local_weight_deficit(..., line_angles_deg=...)` also tests lines at each frame's detector-column angle on the north-up mosaic, at two band phases half a pixel apart and with no interpolation, so a weight stripe through the lens (slacs1430+4105) is no longer averaged away by row/column-only tests.

Gates at PR-open: PyAutoReduce 198 passed (5 modules); independent Opus review FINDINGS → fixed → CLEAN; smoke n/a; Heart scoped STALE, RED under brief heart-ack.

Human decisions at /prm (2026-12-08): (1) the witness slacs1430 min_line_ratio 0.786 (band 0.82±0.02, missed by 0.014) accepted as shipped; (2) the bits-336 change kept. No change made to the PR before merge.

## Original prompt

# `local_weight_deficit` cannot see detector-column stripes on a north-up mosaic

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
Witness: reduction.json local_weight_deficit.min_line_ratio for slacs1430+4105 reads 0.82 +/- 0.02 with acceptable: false
Review-minutes: 2
Unattended: ready
Verified: 2026-12-08 2e0cdfb3 (PyAutoReduce)
Lane: wsl-data

# `local_weight_deficit` cannot see detector-column stripes on a north-up mosaic

Drafted by a Session 1 agent (reduce_hst_f814w, 2026-12-03); filed through `/intake` by the
Session 2 agent (Opus 5.5) on James's instruction, 2026-12-03. Also answers the issue #65 control test.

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
Witness: reduction.json local_weight_deficit.min_line_ratio for slacs1430+4105 reads 0.82 +/- 0.02 with acceptable: false

## Defect

`local_weight_deficit` (`autoreduce/drizzle/diagnostics.py:51-125`, wrapped by
`check_local_weight_deficit` at `:128`) tests only image
rows and columns (`diagnostics.py:107`, `for axis, name in ((0, "column"), (1, "row"))`).
The docstring (`diagnostics.py:77`) assumes a detector column lands on an image row or column.
On the `final_rot=0` (north-up) grid it lands at the frame's ORIENTAT angle, so a stripe
through the lens is averaged away and the verdict reads "acceptable".

## Evidence (measured, default reductions, main 442813e)

Cutout weight / cutout median, rotated so detector columns are horizontal, line medians over
the central 160 px:

| lens | ORIENTAT | stripe angle on grid | worst line median | `min_line_ratio` recorded | stripe through lens? |
|---|---|---|---|---|---|
| slacs0946+1006 | -73.6 | 16.4 deg | 0.807 | 0.989 | edge of 1.5" region (lines 138 to 146; centre 140) |
| slacs1430+4105 | -49.4 | 40.6 deg | 0.815 | 0.990 | yes (lines 137 to 145) |
| slacs0252+0039 | -77.1 | 12.9 deg | 0.812 | 0.996 | no (lines 79 to 87) |

Issue #65 control test (slacs0946+1006): the worst line median is 0.807 at bits 336, 0.801 at
bits 0, 0.803 with `cr_method="deepcr"`, on the same lines. **The stripes do not move with
`final_bits`.** On the cached FLC j9op14ohq chip 2, DQ bit 128 flags 19 columns over more than
50 % of their length; bits 16, 64 and 256 (the 336 set) flag no full column. A depth of about
0.8 matches one of four exposures losing a column, smoothed by pixfrac 0.8. Per the design
doc's own rule (`docs/design/hst_acs_pipeline.md:154-159`), the stripe cause is elsewhere than
the bits default; 336 itself changed 4 % of pixels by > 10 % in weight, scattered, not
striped (`results/tables/t3_bits.json`).

Figure: `results/figures/t3_bits.png` (left panel shows the stripes in W(336)).

## Fix (to be planned in /start_dev)

Test lines at each input frame's detector-column angle (from ORIENTAT / the frame WCS),
or along both axes after rotating the weight cutout by that angle; record the angle with the
verdict. Then calibrate the 0.9 limit on these three lenses (0.80 to 0.82 is a real stripe).
Update the #65 paragraph of the design doc with the control-test result.

## Witness

`reduction.json` `local_weight_deficit.min_line_ratio` for slacs1430+4105 reads 0.82 +/- 0.02
and `acceptable: false`.

<!-- formalised by the Intake (Conception) Agent on 2026-12-03 from file:/home/jammy/Science/Science/development/reduce_hst_f814w/wiki/project/drafts/bug_local_weight_deficit_misses_rotated_stripes.md -->
