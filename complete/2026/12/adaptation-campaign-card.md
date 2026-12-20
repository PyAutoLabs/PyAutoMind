Phase 15a of the autonomous-orchestrators epic shipped 2026-12-20: PyAutoLabs/PyAutoPulse#108 and PyAutoLabs/PyAutoInsight#50 (issue PyAutoLabs/PyAutoPulse#107).

- Campaign task files in Pulse and Insight may open with a fenced `card:` block (hypothesis, protocol, stop, compute {packets, partition ral|gpu, cpu-hours, gpu-hours}, proposer, routes); `pulse check` / `insight check` validate its shape only (`pulse/card.py`, `insight/card.py`, `campaigns.cards()`). A task without a card is listed, not refused.
- Campaign statuses `awaiting-compute-go` and `awaiting-ruling` are accepted in both ledgers and shown on both boards with a legend (`campaigns.PARKED`).
- Verdict proposals live unindexed under `proposals/` (shape-checked by `decisions.proposals()`); a ruled verdict is `decisions/<id>.md` with `kind: verdict` + `campaign`, indexed with the ruling date, and its record must carry `Kind: verdict`, `Decision source:` and a non-empty `## Ruling`. Pulse added `verdict` beside `designation`; Insight gained an optional `kind` admitting only `verdict`.
- Real card: Pulse `measurement-tools` / `numba_num_threads_pin_and_delaunay_nn_remeasure`. Insight witness used a fixture card (human, 2026-12-20): no Insight campaign is eligible today, so phase 15c needs one.
- Witness: both `check --offline` OK; card missing protocol and verdict without ruling rejected; both statuses, an unindexed proposal and a ruled verdict accepted (end-to-end CLI run, in each PR body).

## Original prompt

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
Issued: 2026-12-20
Issue: https://github.com/PyAutoLabs/PyAutoPulse/issues/107
Epic: autonomous-orchestrators
Phase: 15
Consequence: judge
Witness: `pulse check` and `insight check` pass with one real campaign card each, reject a card missing `protocol`, accept the statuses `awaiting-compute-go` and `awaiting-ruling`, accept an unindexed proposal under `proposals/`, accept a ruled `kind: verdict` index entry, and and reject a `kind: verdict` index entry whose decision page records no ruling.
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
- Proposals and verdicts are separate. Both `decisions/README.md` files forbid indexing an
  undecided draft, so a proposed verdict lives outside the decisions index and the Decision
  History: one file per proposal under a new `proposals/` folder, with the proposer, the evidence
  links and the reasoning. It is never added to `decisions.yaml`.
- Once the human rules, the record becomes `decisions/<id>.md` with `kind: verdict`, the human's
  own words and the decision source (chat, issue comment URL). Only then is it indexed, with the
  date the human ruled. The proposal file is kept and links to it.
- The two validators differ, so change each separately:
  - Pulse `pulse/decisions.py` already takes an optional `kind` (today only `designation`, with
    `DESIGNATION_FIELDS`). Add `verdict` and its fields beside it.
  - Insight `insight/decisions.py` accepts exactly `id`, `title`, `date` and `url` and has no
    `kind`. Add an optional `kind` with `verdict` (Insight has no `designation`), and keep the four
    base fields required.
  - Update each repo's `decisions/README.md` to describe `kind: verdict` and `proposals/`.
- One real campaign card in each repo, on a campaign the plan calls eligible (status `active`, a
  `ready` task). Pulse has one: `measurement-tools`. Insight has none today: its only `ready`
  task sits under the `superseded` campaign `slam-hst-base`. Ask the human which `active` Insight
  campaign (for example `multi-galaxy-hard-samplers`) should get a `ready` task, or use a test
  fixture for Insight and say so in the PR.

## Out of scope

- Adaptation's process module and the brief block (phase 15c).
- Drafting verdicts (phase 15e). Insight's 3σ / ≥ 50 % display rule stays a display rule.
- Any change to Cortex; its rulings stay frozen.

<!-- filed from the phase 15 plan (PyAutoBrain#866) -->
