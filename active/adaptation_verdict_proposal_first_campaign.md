# Phase 15e: Adaptation drafts verdicts, and runs its first live campaign

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoPulse
- PyAutoInsight
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: active
Filed: 2026-12-20
Issued: 2026-12-20
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/875
Epic: autonomous-orchestrators
Phase: 15
Consequence: judge
Blocked-by: PyAutoLabs/PyAutoBrain#871 (phase 15d, done 2026-12-20, `complete/2026/12/adaptation-step-executor.md`); PyAutoLabs/PyAutoBrain#873 (phase 5, done 2026-12-20, `complete/2026/12/ral-packets-shared-gateway.md`)
Witness: replaying one past ruled campaign (e.g. likelihood-lifecycle phase 6, Delaunay vs Hilbert) gives a proposal under `proposals/` that matches the human's actual ruling and is not in `decisions.yaml`; one local-only campaign (no RAL) runs in a shift to `awaiting-ruling`; recording a test ruling turns the proposal into an indexed `kind: verdict` decision dated the day of the ruling.
Review-minutes: 30
Unattended: never
Lane: any

## Why

A campaign ends in a verdict, not a merged PR. The plan
(`draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`, questions 2 and 4) has the
proposer named in the card draft it and the human rule in their own words. This closes the loop.

## Depends on

Start after all of these have shipped: phase 15a
(`complete/2026/12/adaptation-campaign-card.md`), phase 15b
(`complete/2026/12/results-pr-merge-human-read.md`), phase 15c
(`complete/2026/12/adaptation-process-live.md`, done 2026-12-20), phase 15d
(`complete/2026/12/adaptation-step-executor.md`, PyAutoLabs/PyAutoBrain#871) and phase 5
(`complete/2026/12/ral-packets-shared-gateway.md`, PyAutoLabs/PyAutoBrain#873, done 2026-12-20). Both are in the `Blocked-by:` header.

## What to build

- A campaign step that has results (after 15d's merge) drafts a proposal under `proposals/` in
  Pulse or Insight, with the evidence and the reasoning of the proposer named in the card
  (profiling conductor, samplers faculty criteria, or the frozen protocol). It is not indexed.
  The campaign moves to `awaiting-ruling`.
- The human's ruling is recorded in their own words with its source (chat, issue comment URL).
  Only then does it become `decisions/<id>.md` with `kind: verdict`, indexed in `decisions.yaml`
  with the date the human ruled. The ruling resumes the campaign. Cross-link from the other board
  when both apply.
- A Cortex `result` line in the human's words only when the science changed and the project has a
  live Cortex row.
- A Mind completion record per step, with the verdict link.
- Run one local-only campaign in a real shift through to `awaiting-ruling`.

## Out of scope

- Cortex verdict records (frozen) and reviving Cortex rows for the lifecycle repos.
- Treating Insight's 3σ / ≥ 50 % display rule as a verdict.
- An unattended submit grant.

<!-- filed from the phase 15 plan (PyAutoBrain#866) -->
