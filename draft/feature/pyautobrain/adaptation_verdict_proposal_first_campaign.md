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
Status: draft
Filed: 2026-12-20
Epic: autonomous-orchestrators
Phase: 15
Consequence: judge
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
(`draft/feature/pyautopulse/adaptation_campaign_card_and_statuses.md`), phase 15b
(`draft/maintenance/autolens_inference/results_pr_merge_counts_as_human_read.md`), phase 15c
(`draft/feature/pyautobrain/adaptation_process_module_live.md`), phase 15d
(`draft/feature/pyautobrain/adaptation_campaign_step_executor.md`) and phase 5
(`draft/feature/pyautobrain/ral_packets_shared_gateway.md`). Add `Blocked-by: <issue>` for each
when that prompt is issued.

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
