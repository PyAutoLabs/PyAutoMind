# Phase 15c: Adaptation's process module goes live in shift briefs

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-20
Epic: autonomous-orchestrators
Phase: 15
Consequence: judge
Witness: a brief with an `adaptation:` block passes `brief --check` and lists candidates from the real Pulse and Insight boards; Growth and Homeostasis single-process replays show zero diff.
Review-minutes: 20
Unattended: never
Lane: any
Blocked-by: draft/feature/pyautopulse/adaptation_campaign_card_and_statuses.md

## Why

Adaptation (experiment orchestrator) is registered as `planned` in
`agents/physiology/_physiology.py`, so `brief --check` refuses an `adaptation` block. The plan
(`draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`, question 1) makes it pick
campaigns whose task is `ready` and whose card is complete. This needs the card from phase 15a.

## What to build

- `config/physiology.yaml`: `adaptation` → `status: live`, with sources `pulse` and `insight` and
  its board. Regenerate with `bin/physiology_sync.py --write`.
- `agents/physiology/process_adaptation.py` implementing the `_contract.py` interface:
  `candidates()` returns ready campaigns with a complete card from the Pulse and Insight boards;
  a campaign without a card is reported, never picked. `digest_line()` gives one line per campaign
  step.
- `agents/physiology/_brief.py`: add `campaigns` to `BLOCK_KEYS`, so a brief can carry
  `processes: adaptation: {share: N, campaigns: [<id>, …]}`.
- Keep the process modules in `SELF_PATHS`.
- Tests for candidates (card complete, card missing, not ready) and for the brief block.

## Out of scope

- Running a campaign step, RAL packets (phase 5) and verdicts (phase 15d).
- Any change to Growth or Homeostasis behaviour.

<!-- filed from the phase 15 plan (PyAutoBrain#866) -->
