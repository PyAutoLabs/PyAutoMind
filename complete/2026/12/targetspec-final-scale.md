Merged 2026-12-08 as PyAutoReduce#101 (dbc6a7a2b) via human /prm; issue PyAutoReduce#100 closed.

What shipped: `TargetSpec.final_scale` is `Optional[float] = None`, meaning "use the instrument's recommended scale"; `reduce_target` resolves it once after the adapter lookup, and `reduction.json` records the resolved value and its origin (`final_scale_source`). A WFC3/IR reduction left at defaults now drizzles at 0.065" instead of 0.05". An explicit value stays the user dial and must be positive.

Gates at PR-open: PyAutoReduce 340 passed, 3 skipped; witness TestFinalScaleResolution 12 passed; targeted smoke none selected; review FINDINGS → CLEAN; Heart YELLOW under heart-ack. No change made to the PR before merge.

## Original prompt

# TargetSpec.final_scale ignores the instrument's recommended output scale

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
Witness: TargetSpec(name=..., ra=..., dec=..., instrument="wfc3_ir") drizzles at 0.065"/px and reduction.json records where the scale came from
Review-minutes: 2
Unattended: ready
Verified: 2026-12-08 2e0cdfb3 (PyAutoReduce)
Lane: wsl-data

# TargetSpec.final_scale ignores the instrument's recommended output scale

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
Witness: TargetSpec(name=..., ra=..., dec=..., instrument="wfc3_ir") drizzles at 0.065"/px and reduction.json records where the scale came from

## Defect (read from the code, PyAutoReduce main 368712d)

`autoreduce/target.py:41`: `final_scale: float = 0.05` for every instrument.
`InstrumentAdapter.recommended_final_scale` (`adapter.py:32`; 0.065 for `wfc3_ir`, 0.0396 for
`wfc3_uvis`, 0.03 / 0.06 for NIRCam, 0.040 for NIRC2) is never read by the pipeline (grep:
only the adapter definitions mention it). A WFC3/IR reduction left at "defaults" drizzles to
0.05" (0.39 native pixel), finer than any published IR practice and than the adapter's own
documented recommendation. `scripts/reduce_j0252_wfc3.py` sets the scale by hand, so the
package's own IR example hides this.

Related, lower stakes: `cutout_shape` (281, 281) and the empirical-noise block sizes
(`block_size_pix=20`, `sum_size_pix=5`) are in pixels, so their angular size changes with the
scale (281 px is 14.05" at 0.05", 18.3" at 0.065"). Worth recording, not necessarily changing.

## Evidence

`Science/development/reduce_hst_f160w/scripts/reduce_lens.py` sets `final_scale=0.065`
explicitly for this reason (comment in the argparse block).

## Fix (to be planned in /start_dev)

`final_scale: Optional[float] = None`, resolved to `adapter.recommended_final_scale` at the
start of the pipeline, with the source ("adapter" or "user") written to `reduction.json`.

## Witness

`TargetSpec(name=..., ra=..., dec=..., instrument="wfc3_ir")` drizzles at 0.065"/px and
`reduction.json` records where the scale came from.

<!-- formalised by the Intake (Conception) Agent on 2026-12-08 from file:/home/jammy/Science/Science/development/reduce_hst_f160w/wiki/project/drafts/bug_final_scale_ignores_adapter.md -->
