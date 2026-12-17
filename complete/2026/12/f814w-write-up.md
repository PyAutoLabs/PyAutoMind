# f814w-write-up

- shipped: 2026-12-17
- completed: 2026-12-17
- issue: https://github.com/PyAutoLabs/autoreduce_workspace/issues/31
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/32
- epic: data-reduction phase 7, slice 2 of 4

`scripts/hst_acs/start_here.py` now says which F814W product to model: the mosaic for now, without trusting small residuals in
bright, compact light. On 18 stars (signal-to-noise above 100) in three SLACS fields the median core residual is 0.83% of peak on the
exposures and 2.68% on the mosaic. The evidence (0.2 MB, built by `tools/build_f814w_star_evidence.py`) is committed, runs offline
and runs in CI.

Found on the way:
- The drizzled data are sound. Refitting the same mosaic pixels with the library PSF drizzled at each star gives 0.96%, better for
  18 of 18. The shipped PSF is drizzled at the lens, and one PSF cannot follow how the drizzled PSF changes with position. This
  explains T7 (0.64-0.72 in favour of drizzling), which made the PSF at each star. On F160W a PSF at the star did not help.
- The mosaic residual does not grow with distance from the lens, and shows no link with a star's phase in its mosaic pixel. The
  mechanism given in the script (exposure pixels line up differently from place to place) is likely, not isolated.
- slacs0008-0004, not in the evidence, agrees: 0.66% and 2.73% on 8 stars.
- Ruling D3's "exposures untested" no longer holds for stars. The maturity row is unchanged: a human ruling.

Still open: no lens model on F814W exposures (needs the skewed-pixel map,
`draft/feature/autoarray/joint_inversion_p1b_dataset_model_linear_map.md`); lens modeling with the default PSF; the 1430 misfit and
the lens-core excess. `step_by_step.py`'s parity section looks for a reduction `dials.py` never writes, so it always skips. No
independent review. Heart was STALE at ship (repo not polled).

## Original prompt

# Data reduction phase 7, slice 2: the ACS F814W research write-up

Type: docs
Target: autoreduce_workspace
Repos:
- autoreduce_workspace
Themes:
- reduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a reader of `scripts/hst_acs/start_here.py` alone can say which F814W product to model and why; the script runs end to end on PyAutoReduce main; its evidence section runs offline in CI.
Review-minutes: 20
Unattended: needs-slicing
Lane: wsl-data
Epic: data-reduction
Phase: 7

Issue: https://github.com/PyAutoLabs/autoreduce_workspace/issues/31

Slice 2 of `draft/docs/autoreduce_workspace/data_reduction_p7_research_writeups.md`, approved by the human on 2026-12-17
("Approve plan"). Recommendation in the approved plan: model the mosaic for now, and report that bright stars fit about three
times better on the exposures (0.83% against 2.69% of peak, 18 of 18 stars). This replaces "exposures untested" from ruling D3
for stars. The reduction stays on slacs0008-0004. The maturity record row is left for the human.
