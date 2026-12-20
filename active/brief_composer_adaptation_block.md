# Brief composer writes an Adaptation block

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: high
Status: active
Filed: 2026-12-20
Issued: 2026-12-20
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/877
Epic: autonomous-orchestrators
Phase: 15
Consequence: judge
Witness: `batch brief --new <slot> --processes growth=60,homeostasis=20,adaptation=20 --campaigns <eligible id>` writes a brief with an `adaptation:` block (share and `campaigns:`) that passes `batch brief --check`, shows Adaptation merging nothing in the split lines, and refuses `--campaigns` naming an ineligible or unknown campaign or `adaptation=` without `--campaigns`; the existing `growth=N,homeostasis=M` output is byte-identical before and after.
Review-minutes: 15
Unattended: never
Lane: any

## Why

Requested by the human 2026-12-20 ("file it and do it"), after phase 15e. A live Adaptation (experiment orchestrator) campaign needs a shift brief with an `adaptation:` block naming its campaign. Today `batch brief --new --processes` (`agents/conductors/batch/_batch.py`, `PROCESS_BRIEF_ORDER`, `parse_process_shares`) accepts only `growth` and `homeostasis`, and `/shift` forbids hand-editing process blocks, so the first live campaign (`Science/scratch/adaptation_first_campaign/FIRST_CAMPAIGN_PROMPT.md`) cannot be composed.

## What to build

- `--processes` accepts an optional `adaptation=K` beside `growth=N` (and optionally `homeostasis=M`), shares still whole percents summing to at most 100.
- A new `--campaigns <id>[,<id>]` flag, required with `adaptation=` and refused without it. Each id must be an eligible campaign on the Pulse or Insight board (the 15c eligibility in `process_adaptation.py`, organ-qualified ids accepted); an ineligible id is refused with its reason.
- The composed brief carries `- adaptation:` under `processes:` with `share:` and `campaigns:`, never `tasks`/`backlog`/`scoped`/`maintenance`.
- The merge split shows Adaptation merging nothing (`_allocate.ceilings` already gives it 0).
- `/shift` (`skills/shift/shift.md`) gains the Adaptation share and campaign question, within the skill line budget.

## Out of scope

- Running a shift or any live campaign; registering the shift-worker guard.
