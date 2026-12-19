- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/864 (merged 2026-12-19, 825a04b7f)
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/863

## What shipped

The `early-close-held` Autonomic reflex fired on every early shift close that left a task the human holds on
purpose (a park waiting on an open question, a shelved task, an answer deferred to its own shift), spending an
attention session for nothing; both 2026-12-18 shifts fired it on human-held tasks only.
`early_close_holds` (batch orchestrator) and `recorded_holds` (physiology replay) now count only holds that could
be stuck: a refusal on the closing tick, a park whose question never reached the inbox (a lease park with no
`counters["inbox"]` entry, or a finished task whose question is in `inbox_unfiled`), and an answered park whose
in-shift restart never happened (`inshift_pending`). The digest is unchanged.

## Gates

- tests: test_physiology_reflexes + test_physiology_attention_acts 96 passed; full Brain 3924 passed, 1 skipped (3.13, -n 4)
- control: the 8 new or changed early-close tests fail on reverted source
- replay: the real 2026-12-18 am/pm slot counters drop from 3 and 2 holds to none
- review: independent Opus FINDINGS (F1-F4) -> F2, F3 fixed, F1 documented, F4 accepted -> CLEAN
- CI: first run red on the tenant firewall (real repo names in fixtures), fixed in a8aa1de, then green
- heart: RED; shipped under the human's development override (2026-12-19, verbatim in the PR body and autonomy_log.md red-override row); merged on a separate human /prm with checks green

## Deliberate test changes

`test_early_close_holds_reads_parks_refusals_and_the_plans_gates` became
`test_early_close_holds_count_only_what_could_be_stuck`; three attention tests now drive a genuinely stuck park
(`_stuck_park`) instead of a question park.

## Original prompt

# Autonomic: early-close-held on shift

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: active
Filed: 2026-12-18
Issued: 2026-12-19
Consequence: judge
Unattended: never
Lane: local-dev
Source-key: attention:early-close-held:shift
Seen: 2

Filed by an attention session of Autonomic (master orchestrator). A repeat of the same fault bumps `Seen:` instead of filing a second draft.

## What fired

> Reflex early-close-held: the shift is closing early with 3 tasks still held (ep_moments_uniform_scale_outer_window, jax_enable_x64_env_ignored_and_fp32_leg_runs_fp64, markdown_regeneration_sigma_min). Report only.

## What Autonomic did

- `none`
- outcome: No action: report-only reflex; all 3 held tasks are waiting on the human (2 parked questions, 1 shelved by the human), so nothing in the slot is stuck.

## Diagnosis

> The shift is closing early because the remaining named work is held, not because of a fault. ep_moments_uniform_scale_outer_window parked a question on PyAutoFit#1878 (09:50Z) and jax_enable_x64_env_ignored_and_fp32_leg_runs_fp64 parked one on PyAutoFit#1879 (10:11Z). Both have .question.json lease…
