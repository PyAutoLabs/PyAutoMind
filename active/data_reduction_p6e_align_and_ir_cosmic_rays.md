# alignment refinement trigger and IR cosmic-ray handling (data-reduction 6e)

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
Consequence: judge
Witness: an F160W reduction of slacs1430+4105 records the measured exposure-to-exposure scatter in reduction.json["align"] and refines the WCS when it exceeds alignment_tolerance_pix; with stack rejection off, bright point-source cores carry no DQ 4096 and the drizzled-star core residual falls to 2% of peak or below
Review-minutes: 20
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Phase: 6e
Filed: 2026-12-16

> do everything left in phase 6 autonomously

(The human, 2026-12-16, Claude Code desktop; slices of `data_reduction_p6_promote_routes.md`.)

**Plan** (stacked on the registration fix, whose measurement it uses)
1. `_align` measures each HST exposure's offset from the exposures' consensus and records it. Above `alignment_tolerance_pix` (0.1, the documented trigger) and above the measurement error, it applies a shift-only WCS correction to working copies of the exposures. The cache is not changed. The mean position, so the absolute frame, is kept.
2. A shift-only fit is used rather than TweakReg: these IR fields have 13-30 matched sources, too few for a general fit, and the draft allows "an equivalent relative fit".
3. `cr_method="none"`: no stack rejection, for detectors whose calibration already rejects cosmic rays up the ramp (WFC3/IR). The default does not change here; the evidence goes to the human, because B4 is marked "James to decide".
4. Check: star tests on the three F160W lenses for each combination, and F814W unchanged where the trigger does not fire.
