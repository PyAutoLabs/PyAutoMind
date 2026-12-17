# Data reduction phase 7, slice 3: the top-level start_here.py becomes the map

Type: docs
Target: autoreduce_workspace
Repos:
- autoreduce_workspace
- PyAutoReduce
Themes:
- reduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a reader of the top-level script alone can say which instrument script to open, how far it is proven, and which product to model for F814W and F160W; it runs offline in CI; the guides run on the output of the HST ACS script.
Review-minutes: 10
Lane: wsl-data
Epic: data-reduction
Phase: 7

Issue: https://github.com/PyAutoLabs/autoreduce_workspace/issues/34

Slice 3 of `draft/docs/autoreduce_workspace/data_reduction_p7_research_writeups.md`: "Top-level `scripts/start_here.py` becomes the map:
status table first (generated from the phase-2 maturity record)." The human approved the plan on 2026-12-17; it is in the issue.
