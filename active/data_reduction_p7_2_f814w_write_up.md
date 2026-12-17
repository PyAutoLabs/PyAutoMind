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
