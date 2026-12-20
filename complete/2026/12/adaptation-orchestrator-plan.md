Phase 15 of the autonomous-orchestrators epic: the plan for Adaptation (experiment orchestrator). Merged in PyAutoLabs/PyAutoMind#645 (c8d11698e) on the human's /prm, 2026-12-20. Planning only: no code changed and no compute was submitted.

## What shipped
- `draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`. It answers the four questions, each with a mechanism and an owner. Adaptation advances a campaign one step per shift. Every step parks as one of:
  - a results PR the human merges;
  - a RAL packet `awaiting-compute-go`;
  - a proposed verdict `awaiting-ruling`.
- Human rulings, 2026-12-20, in chat:
  1. Per-packet `/go` (open decision 4: no for now).
  2. Verdicts as `kind: verdict` in Pulse/Insight decisions, with proposals unindexed until ruled. Cortex rulings stay frozen.
  3. A results-PR merge counts as the human reading the results.
  4. One shared RAL packet module, used by Adaptation and Metabolism.
- Build prompts, in order. Dependencies are written as prose "Depends on" sections.
  - 15a `draft/feature/pyautopulse/adaptation_campaign_card_and_statuses.md`
  - 15b `draft/maintenance/autolens_inference/results_pr_merge_counts_as_human_read.md`
  - 15c `draft/feature/pyautobrain/adaptation_process_module_live.md`
  - 15d `draft/feature/pyautobrain/adaptation_campaign_step_executor.md`
  - phase 5 `draft/feature/pyautobrain/ral_packets_shared_gateway.md`
  - 15e `draft/feature/pyautobrain/adaptation_verdict_proposal_first_campaign.md`
- Ledgers:
  - autonomous-orchestrators epic: ph 15 and ph 5 rows, open decision 4, progress entry;
  - physiology-life Status line.

## Witness
- The plan answers all four questions, each with a named mechanism and owner.
- Every build prompt has a `Witness:` line.
- No code changed.

## Review
- An independent Astra review (gpt-6.3-astra, medium) returned FINDINGS: 5 high, 4 medium, 1 low. All were fixed before merge (0424dd164). The main ones:
  - The producer repos lack `hpc/sync act submit`, so phase 5 now starts by adding it.
  - Phase 5's epic criteria were restored.
  - `_brief.py` has two key lists, so 15c changes both.
  - Eligible campaign states are now defined.
  - The new 15d owns running a step end to end.
- Mind suite: 1090 passed, 1 skipped. CI green.

## Side fix
Two stray blank lines in `active.md` on main (4172389ba, eeb266c8a) had turned Spawn Drift red on every open Mind PR.

## Next
- 15a and 15b can start independently, through /start_dev.

## Original prompt

# Phase 15 Plan the experiment and capability-speedup orchestrator (planning only)

Type: research
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoPulse
- PyAutoInsight
- PyAutoCortex
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-17
Issued: 2026-12-20
Epic: autonomous-orchestrators
Phase: 15
Consequence: judge
Witness: a plan document, linked from this epic's Progress, that answers each of the four questions under "What to settle" with a named mechanism and the file or organ that owns it, and lists the prompts for any later build, each with a `Witness:` line; no code changes
Lane: any
Unattended: never

## Why

Blocked by the M3 gate: PyAutoBrain#574 (phase 4c) closes there, with the unattended `glance` grant.

Some of the organism's work runs experiments with verdicts or builds new capability whose
purpose is speed. That is not maintenance (phase 14), and the Dev orchestrator's
merge-a-witnessed-PR shape does not fit it: a profiling campaign or a sampler trial ends in a
verdict, often after RAL or GPU runs, not in a PR. The likelihood-lifecycle epic's later
phases already run this way by hand. This phase plans how they should run; it builds nothing.

## What it covers

PyAutoPulse and PyAutoInsight work, and anything shaped like it:

- profiling campaigns;
- sampler trials (`/sampler_pipeline`);
- "make this likelihood faster" experiments;
- new functionality whose purpose is speed (a new operator, route or search).

These will likely need their own orchestrator or way of running.

## What to settle

1. How a campaign is briefed.
2. Who judges a verdict.
3. How RAL and GPU compute is allowed for.
4. How results reach Pulse, Insight and the Cortex.

## What it relates to

- Phase 5 (RAL hand-off packets) follows this phase, because this phase settles how compute
  is allowed for.
- Phase 6 (Science orchestrator over Cortex and Insight).
- Phase 7b (gradient checks, simulate-fit-recover, metamorphic tests), which runs with this
  phase and phase 6.
- The likelihood-lifecycle epic's later phases.

## Out of scope

- Any build, including a watcher change.
- Maintenance work (phase 14).
- Submitting any RAL or GPU job.
