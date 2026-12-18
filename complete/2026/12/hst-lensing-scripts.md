## Summary
HST lensing scripts for SDSS J1430+4105, fully merged 2026-12-18 (F814W on 2026-12-17, F160W today). The F814W script fits the PyAutoReduce mosaic; the new F160W script fits four exposures together with one lens model, a free offset per exposure after the first, and each exposure's own pixel scales.

## Changed
- F814W: autolens_workspace#755, autoreduce_workspace#36, PyAutoReduce#154 (maturity text), all merged 2026-12-17.
- F160W: autolens_workspace#756 (`scripts/imaging/data_preparation/hst_wfc3_ir_f160w.py`, four exposure cutouts 0.34 MB, smoke entry, links) and autoreduce_workspace#37 (F160W pages: text and links), merged 2026-12-18.

## Verification
- F814W mosaic: Einstein radius 1.464" (1.460-1.470), RAL A100 16 min. F160W 4 exposures: 1.453" (1.449-1.456); core residuals 0.4-0.7% of peak vs 1.4% on the mosaic; offsets moved at most 5 mas; RAL A100 48 min. Runs in /mnt/ral/jnightin/scratch/hst_lensing_scripts_2026-12-17.
- CI green on both F160W PRs (8/8 and 2/2). Merged by the human's /prm, 2026-12-18, in the recorded order.

## Follow-up
- Not done here: the reduce_hst_f160w science project's exposure fits (1.54") used lensed-image positions mirrored north-south (`core_fits.py` passes north-up-frame positions to exposure frames). Its notes and `core_fits.py` still need correcting, in the project, not in these repos.

## Original prompt

# Data reduction phase 7, slice 4: lensing scripts for HST F814W and F160W

Type: docs
Target: autolens_workspace
Repos:
- autolens_workspace
- autogalaxy_workspace
- autoreduce_workspace
- PyAutoReduce
Themes:
- reduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: both scripts run end to end on committed J1430 cutouts made with PyAutoReduce main; the F814W Einstein radius agrees with the science project's 1.465"; the F160W four-exposure fit leaves no checkerboard in the lens core; each links to autoreduce_workspace.
Review-minutes: 20
Lane: wsl-data
Epic: data-reduction
Phase: 7

Issue: https://github.com/PyAutoLabs/autolens_workspace/issues/753

Slice 4 of `draft/docs/autoreduce_workspace/data_reduction_p7_research_writeups.md`. The approved plan is in the issue. F814W and the
correction ship first, then F160W.
