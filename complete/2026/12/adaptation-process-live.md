Phase 15c of the autonomous-orchestrators epic shipped 2026-12-20: PyAutoLabs/PyAutoInsight#51 and PyAutoLabs/PyAutoBrain#870 (issue PyAutoLabs/PyAutoBrain#869).

- **Adaptation (experiment orchestrator) is live.** `config/physiology.yaml` lists it with sources `[pulse, insight]`, `merge-tiers: []` and `board: ""`. Its campaigns show on the Pulse and Insight boards.
- **`agents/physiology/process_adaptation.py`.** `candidates()` returns only the eligible campaigns the brief's `adaptation:` block names: campaign `active`, task `ready`, card complete. `report()` lists the rest with a reason.
  - `digest_line()` names who resumes: the human's `/go <packet>`, the human's ruling, or the human's `/prm` of the results PR.
  - It is not yet called by the tick or digest; 15d wires it.
- **`_brief.py`.**
  - `campaigns` is in both `BLOCK_KEYS` and `_BLOCK_VIEW_KEYS`.
  - Routing is campaign-aware: a campaign goes to Adaptation only when its block names it, and a Mind task never does.
  - `brief --check` refuses:
    - Mind-task keys in an Adaptation block;
    - `campaigns:` outside it;
    - a bare `process: adaptation`;
    - an unknown or ineligible campaign.
  - `/add <task> adaptation` is refused.
- **`_allocate.ceilings`.** A process with no merge tier gets a merge ceiling of 0.
- **Insight's first real card.** It is on the new ready task `multi_galaxy_hard_nss_phase1` under `multi-galaxy-hard-samplers`, chosen by the human on 2026-12-20. Its compute estimate (1 gpu packet, 8 gpu-hours) is the agent's guess and is still to be confirmed at the campaign's first step.
- **Witness.**
  - A mixed Growth 70 / Adaptation 30 brief passes `brief --check`; naming the superseded `slam-hst-base` is refused.
  - The candidates are exactly `measurement-tools` (Pulse) and `multi-galaxy-hard-samplers` (Insight).
  - An unrelated Mind task goes to Growth, and an unnamed campaign is rejected.
  - Plan replays of 2026-12-12-pm (Growth only), 2026-12-03-pm (Homeostasis only) and 2026-12-18-pm (mixed) are zero-diff.
- **Next in the epic:** 15d (campaign step executor), then phase 5 (RAL packets), then 15e (verdict proposal).

## Original prompt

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
Issued: 2026-12-20
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/869
Epic: autonomous-orchestrators
Phase: 15
Consequence: judge
Witness: a mixed brief with `growth:` and `adaptation:` blocks passes `brief --check`; its Adaptation candidates are exactly the eligible campaigns the block names (an unnamed campaign, a parked or superseded campaign and every Mind task are excluded); unrelated Mind tasks stay in the Growth block; Growth and Homeostasis single-process replays show zero diff.
Review-minutes: 20
Unattended: never
Lane: any

## Why

Adaptation (experiment orchestrator) is registered as `planned` in
`agents/physiology/_physiology.py`, so `brief --check` refuses an `adaptation` block. The plan
(`draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`, question 1) makes it pick
eligible campaigns only. This needs the card from phase 15a.

## Depends on

Phase 15a shipped 2026-12-20 (`complete/2026/12/adaptation-campaign-card.md`;
PyAutoLabs/PyAutoPulse#108, PyAutoLabs/PyAutoInsight#50): cards, the parked statuses and
`kind: verdict` are live. Pulse has one real card (`measurement-tools` /
`numba_num_threads_pin_and_delaunay_nn_remeasure`). Insight has none: no Insight campaign is
eligible yet, so this phase must first get the human to name an `active` Insight campaign with a
`ready` task to card.

## What to build

- `config/physiology.yaml`: `adaptation` → `status: live`, with sources `pulse` and `insight` and
  its board. Regenerate with `bin/physiology_sync.py --write`.
- `agents/physiology/process_adaptation.py` implementing the `_contract.py` interface.
  `candidates()` returns only **eligible** campaigns from the Pulse and Insight boards, as the
  plan defines them: `campaigns.yaml` status `active` (not `parked`, `blocked`, `complete`,
  `superseded` or `needs-decision`), task status `ready`, card complete, and not parked at
  `awaiting-compute-go` or `awaiting-ruling`. A campaign without a card is reported, never picked.
  `digest_line()` gives one line per campaign step, and names who resumes a parked campaign: the
  human's `/go` for `awaiting-compute-go`, the human's ruling for `awaiting-ruling`, the human's
  `/prm` merge of the results PR for the next step.
- `agents/conductors/batch/_brief.py`, so a brief can carry
  `processes: adaptation: {share: N, campaigns: [<id>, …]}`:
  - add `campaigns` to **both** `BLOCK_KEYS` and `_BLOCK_VIEW_KEYS` (adding it to the first only
    drops it from `block_view`);
  - make block views and routing campaign-aware. Today `record_block` sends an unnamed record to
    Growth, or to the first block. A campaign record belongs to the Adaptation block only when
    that block names it; an unnamed campaign is never routed to Adaptation, and a Mind task never
    is.
- The planner picks Adaptation work only from the campaigns the block names, and never picks a
  Mind task for Adaptation.
- Insight has no eligible campaign today (its only `ready` task sits under the `superseded`
  campaign `slam-hst-base`). Use the eligible Insight campaign 15a sets up, or a test fixture,
  and say which in the PR.
- Keep the process modules in `SELF_PATHS`.
- Tests for candidates (eligible; card missing; task not ready; each excluded campaign status;
  each parked status), for the brief block in both key lists, and for routing in a mixed
  Growth plus Adaptation brief.

## Out of scope

- Running a campaign step (phase 15d), RAL packets (phase 5) and verdicts (phase 15e).
- Any change to Growth or Homeostasis behaviour.

<!-- filed from the phase 15 plan (PyAutoBrain#866) -->
