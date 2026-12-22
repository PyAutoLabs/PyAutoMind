# Data reduction phase 9b, slices 1-2: PyPI install docs and health checks

Merged 2026-12-22 on the human's command: PyAutoHeart#413, PyAutoReduce#160, autoreduce_workspace#39, autoreduce_assistant#3. Issue: PyAutoReduce#159.

## What shipped
- The three reduction repos install with `pip install pyautoreduce`; the library has a `CITATION.cff`.
- Heart polls autoreduce_workspace in `workspaces_standalone` (observed, never a release gate) and defers to PR checks for autoreduce_assistant.
- `verify_install` check G: the base install gates a release; an extra that stops resolving warns.
- `smoke_tests.txt` now matches the five scripts CI runs.

## Evidence
- Check G passed on the live 2026.12.22.1 on Python 3.13 with all five extras, in 70 s, and failed on 3.10 as it should.
- The assistant was then made public on the human's command, after the three publish legs and a privacy scan of files, history and PR text. The chat test on the public URL passed.

## Traps
- `psf` and `frames` ship as source only: `--only-binary=:all:` reports them as missing.
- A repo Heart does not poll reads STALE. Merging the Heart change first avoided asking for an exception.
- A polled advisory repo needs a `dev_ship.ci_workflows` entry, or it still reads STALE.

## Original prompt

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
