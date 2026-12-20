# Phase 15a: campaign card, campaign statuses and `kind: verdict` in Pulse and Insight

Type: feature
Target: PyAutoPulse
Repos:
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
Witness: `pulse check` and `insight check` pass with one real campaign card each, reject a card missing `protocol`, and accept the statuses `awaiting-compute-go` and `awaiting-ruling` and a `kind: verdict` decision record.
Review-minutes: 20
Unattended: never
Lane: any

## Why

Adaptation (experiment orchestrator) needs a campaign brief it can read and a place to park its
steps. The plan (`draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`, questions 1
and 2) puts both in the stores people already use: a card in the campaign's task file, two new
campaign statuses and one new decision kind. The human ruled on 2026-12-20 that verdicts live in
Pulse and Insight `decisions/` (ruling 2).

## What to build

- A fenced `card:` block at the top of a campaign task file (`tasks/*.md` in PyAutoPulse and
  PyAutoInsight) with the fields `hypothesis`, `protocol`, `stop`, `compute` (`packets`,
  `partition`, `cpu-hours`, `gpu-hours`), `proposer` and `routes`, as the plan's question 1 shows.
- `pulse check` and `insight check` validate the card's shape only: required fields present,
  `partition` one of `ral` or `gpu`, `proposer` one of `profiling-conductor`, `samplers-faculty`
  or `protocol`. They never judge its content.
- Campaign statuses `awaiting-compute-go` and `awaiting-ruling` accepted in `campaigns.yaml` (both
  repos) and shown on each board.
- A `kind: verdict` decision record in `decisions/` beside `designation`, with `status: proposed`
  or `status: ruled`, the proposer, the evidence links and, once ruled, the human's words and the
  decision source. Update each repo's `decisions/README.md` to describe it.
- One real campaign card in each repo (pick a current campaign) so the witness runs on real data.

## Out of scope

- Adaptation's process module and the brief block (phase 15c).
- Drafting verdicts (phase 15d). Insight's 3σ / ≥ 50 % display rule stays a display rule.
- Any change to Cortex; its rulings stay frozen.

<!-- filed from the phase 15 plan (PyAutoBrain#866) -->
