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
