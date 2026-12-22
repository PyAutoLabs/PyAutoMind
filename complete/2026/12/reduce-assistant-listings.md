# Data reduction phase 9b, slice 3: list the public autoreduce_assistant

Merged 2026-12-22 on the human's command: PyAutoMind#655, PyAutoScientist#98, PyAutoBroca#21, PyAutoHeart#414, autolens_assistant#215, autoreduce_assistant#4. Issue: PyAutoScientist#97.

## What shipped
- autoreduce_assistant is in the AI options table, the project catalogue, Broca's registry and Heart's resource list.
- autolens_assistant sends users whose data still has to be reduced to it.
- The assistant tells chats never to report published residuals as the user's own run.

## Evidence
- Chat test on the public URL, by an agent with web access only: right answers on F160W and F814W, and it declined to run a reduction.
- Broca holds a file inventory only. The assistant has no benchmarks, and no real reduction has been run through it.

## Traps
- Broca's `check` compared every old receipt with today's assistant list, so adding an assistant invalidated the append-only history. Only the latest receipt has to match now.
- Right after a PR opens, `ci-verdict` can say "blocked" with every check passed. Read it again before looking for a rule.

## Original prompt

# Data reduction phase 9b, slice 3: list the public autoreduce_assistant

Type: docs
Target: PyAutoScientist
Repos:
- PyAutoScientist
- PyAutoBroca
- PyAutoHeart
- autolens_assistant
- autoreduce_assistant
- PyAutoMind
Themes:
- reduce
- docs
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Epic: data-reduction
Phase: 9b
Issue: https://github.com/PyAutoLabs/PyAutoScientist/issues/97

Slice 3 of `draft/release/pyautoreduce/data_reduction_p9b_ecosystem_induction.md`. The assistant went public on 2026-12-22 on the human's command. List it with the other assistants, register it with Broca, point autolens_assistant at it, and close the wording gaps the chat test found.
