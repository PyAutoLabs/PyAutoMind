# Phase 15d: Adaptation drafts verdicts, and runs its first live campaign

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoPulse
- PyAutoInsight
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-20
Epic: autonomous-orchestrators
Phase: 15
Consequence: judge
Witness: replaying one past ruled campaign (e.g. likelihood-lifecycle phase 6, Delaunay vs Hilbert) gives a proposed verdict that matches the human's actual ruling, and one local-only campaign (no RAL) runs in a shift to `awaiting-ruling`.
Review-minutes: 30
Unattended: never
Lane: any
Blocked-by: draft/feature/pyautobrain/ral_packets_shared_gateway.md

## Why

A campaign ends in a verdict, not a merged PR. The plan
(`draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`, questions 2 and 4) has the
proposer named in the card draft it and the human rule in their own words. This closes the loop
and needs phases 15a, 15b, 15c and 5.

## What to build

- A campaign step that has results drafts `decisions/<date>-<campaign>.md` in Pulse or Insight
  with `kind: verdict`, `status: proposed`, the evidence and the reasoning of the proposer named in
  the card (profiling conductor, samplers faculty criteria, or the frozen protocol). The campaign
  moves to `awaiting-ruling`.
- The human's ruling is recorded in their own words with its source (chat, issue comment URL);
  only then `status: ruled`. Cross-link from the other board when both apply.
- A Cortex `result` line in the human's words only when the science changed and the project has a
  live Cortex row.
- A Mind completion record per step, with the verdict link.
- Run one local-only campaign in a real shift through to `awaiting-ruling`.

## Out of scope

- Cortex verdict records (frozen) and reviving Cortex rows for the lifecycle repos.
- Treating Insight's 3σ / ≥ 50 % display rule as a verdict.
- An unattended submit grant.

<!-- filed from the phase 15 plan (PyAutoBrain#866) -->
