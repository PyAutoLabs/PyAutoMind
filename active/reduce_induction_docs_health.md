# Data reduction phase 9b, slices 1-2: PyPI install docs and health checks

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
- autoreduce_workspace
- autoreduce_assistant
- PyAutoHeart
Themes:
- release
- reduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Epic: data-reduction
Phase: 9b
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/159

Slices 1 and 2 of `draft/release/pyautoreduce/data_reduction_p9b_ecosystem_induction.md`. The human approved the six-slice plan in chat on 2026-12-22.

1. Install docs return to `pip install pyautoreduce`; citation file; the smoke list matches what CI runs.
2. Heart polls autoreduce_workspace (observed, not a release gate), classifies the assistant, and gains `verify_install` check G (base install gates, extras warn).
