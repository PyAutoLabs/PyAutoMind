# Maintenance M1: judge maintenance tasks may start

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a live maintenance shift starts at least 2 `judge` census or timing tasks; each ends as an open PR listed for `/prm` in the digest; none merges unattended; the new tests fail on base
Review-minutes: 20
Lane: local-dev
Unattended: never

Slice M1 of the maintenance scope review (phase 14). The plan is `Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md`, approved by the human 2026-11-29 and copied into PyAutoBrain#769. Read its "short answer", sections 1, 2, 4 and 7 before starting. This is the first build slice and unblocks M8 and M3b.

`Unattended: never` because this slice changes what runs unattended and edits AUTONOMY.md. A human leads it.

## What

Let `judge` maintenance tasks start in a maintenance shift. They stop at an open PR for `/prm`, as a `judge` task in a dev shift already does. `Unattended:` goes back to meaning "the work fits one run". `Consequence:` alone decides who merges. The merge gates are untouched: `judge` never merges unattended.

## Why

- The writer stamps every `judge` finding `Unattended: never` (`_maintain_write.py:383`).
- The planner's pool gate rejects anything that is not `ready`, named tasks included (`_batch.py:402`, called at `:615`).
- So a `judge` task can be named but never starts. On 2026-11-29, 25 of 29 findings were `judge` (20 census, 4 timing, 1 monitoring). Passing `--maintenance-tiers glance,judge` would not have helped.
- One cap ranks `glance` first (`_maintain_write.py:481`; `_batch.py:2592`), so every `judge` finding sits behind a pile of `glance`.
- The comment at `_brief.py:46` says `judge` only "never merges unattended". In fact it never starts.
- The writer sizes its own 600-word boilerplate. A one-character fix reads "large" (score 7: boilerplate 4, plus 3 from the path `likelihood_function.py`). For `judge` that adds 5 review minutes.
- The shifts have room: all three closed early (62, 17 and 31 minutes of two-hour windows) and used under 1M of a 5M token budget.

## Build

- The writer stops forcing `Unattended: never` on `judge`. It keeps `never` only for:
  - RAL-sized rows: a release cap (1800 s) or an hours-long run (for example `subhalo_recovery_evidence`);
  - rows whose reason names OOM, SIGKILL or killed.
  These are listed in the brief as "needs RAL or a human", not run.
- One cap per tier: `glance 5`, `judge 3`. Round-robin by source inside a tier, so 20 census rows cannot starve timing.
- One shift runs both tiers: `glance` first, then `judge`. The review budget stays 45 minutes and trims the `judge` count.
- The digest gains a "For /prm" block: each `judge` PR with its before and after numbers.
- Size generated prompts from the finding, not the writer's boilerplate.
- Live maintenance shifts stop passing `--maintenance-tiers glance` (the brief default is already `glance, judge`, `_brief.py:48`).
- Fix the comment at `_brief.py:46`.
- Record the ruling in AUTONOMY.md's maintenance paragraphs.
- Recommend `merge-cap: 5` for a live maintenance brief, matching the `glance` cap. The human still sets it at launch.
- Existing generated `judge` drafts stamped `never` need re-grading. The writer never edits an existing prompt, so either add a one-off regrade that rewrites only the `Unattended:` line of generated (`Source-key:`) drafts, or delete and refile them. Say which in the PR.
- Timing evidence for a speed PR comes from CI on the PR head against Heart's baseline, never laptop wall-clock. On 2026-11-28 scripts hit 300 s timeouts at load 33–36 on 12 cores (#707). Put this rule in the generated prompt's action text.

## Witness

A live maintenance shift starts at least 2 `judge` census or timing tasks. Each ends as an open PR listed under "For /prm" in the digest. None merges unattended. Tests for the gate, caps and round-robin fail on base and pass on the head.

## Not in this slice

- New sources (slow tests, imports, unkeyed hygiene modes): M3b, M4–M7.
- Filing housekeeping (stale `filed` rows, stale generated drafts): M8.
- Making census `glance` reachable: M2.
- Changing the review budget or any merge gate.

## Human decisions that apply (all approved 2026-11-29)

1. `judge` maintenance runs in every maintenance shift and stops at a PR for `/prm`.
2. Caps `glance 5`, `judge 3`; review budget stays 45.
3. merge-cap for maintenance shifts 3 → 5 (set by the human at launch).
