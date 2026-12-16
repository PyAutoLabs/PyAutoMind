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
