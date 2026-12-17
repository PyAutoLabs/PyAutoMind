# f160w-write-up

- shipped: 2026-12-17
- completed: 2026-12-17
- issue: https://github.com/PyAutoLabs/autoreduce_workspace/issues/27
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/28
- epic: data-reduction phase 7, slice 1 of 4

`scripts/hst_wfc3_ir/start_here.py` now says which F160W product to model: the individual exposures, not the mosaic. On 18 stars in
three SLACS fields the median core residual is 0.73% of peak on the exposures and 3.69% on the mosaic. Other settings, on the stars
shared with the default: pixfrac 1.0 gives 3.37%, 0.10" 3.20%, 0.13" 2.46%, a field-star mosaic PSF 3.13%. The evidence (0.3 MB, built by
`tools/build_f160w_star_evidence.py`) is committed, runs offline and runs in CI. `individual.py` is new; `step_by_step.py` took over
the detector physics.

Found on the way:
- F160W exposure pixels are 0.1214" (y) by 0.1357" (x). Loading with the manifest's single `native_scale` (0.128") puts positions 2.5"
  from the lens wrong by up to 0.141"; one scale per axis gives 0.007". The scripts compute both scales from the manifest's Jacobian. The library
  side (manifest fields, an ACS/JWST check, `docs/design/wfc3.md`) is a separate task, started 2026-12-17.
- The claim of 230 zero-weight pixels at pixfrac 0.8 does not reproduce on PyAutoReduce main 3494ade. Cause of the July result not found.

Still open: no lens model has been run with the per-axis loading; the lensing bar stays in research. No independent review. Heart was
STALE at ship (repo not polled).

## Original prompt

# Data reduction phase 7, slice 1: the WFC3/IR F160W research write-up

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
Witness: a reader of `scripts/hst_wfc3_ir/start_here.py` alone can say why F160W needs the exposures; the script runs end to end on PyAutoReduce main; its evidence section runs offline in CI.
Review-minutes: 20
Unattended: needs-slicing
Lane: wsl-data
Epic: data-reduction
Phase: 7

Issue: https://github.com/PyAutoLabs/autoreduce_workspace/issues/27

Slice 1 of `draft/docs/autoreduce_workspace/data_reduction_p7_research_writeups.md`, approved by the human on 2026-12-16
("Approve slice 1"). Slices: 1 F160W, 2 F814W, 3 the top-level map, 4 the downstream lensing scripts (own plan).
Choices in the approved plan: slacs0252+0039 in slices 1 and 2; no lensing claims in slice 1; no WFC3/IR `psf.py`.
