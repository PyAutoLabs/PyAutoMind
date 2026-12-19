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
