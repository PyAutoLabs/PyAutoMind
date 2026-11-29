Merged PyAutoHeart#384 on 2026-11-29 (human `/prm`). This is the Heart half of slice M2 of the maintenance scope review (PyAutoBrain#769); issue PyAutoHeart#383. The Brain half is M2b (PyAutoBrain#778).

A parked SLOW no-run row could not reach `glance`. Heart published no structured proof that a script passes under its cap, and "unmeasured" was a regex guess. Now:

- **Weekly `no-run-retime.yml`** (Sundays 02:17 UTC, plus manual dispatch; one leg; read-only):
  - It re-runs each eligible SLOW row once under the 300 s cap with the smoke profile (PyAutoHands `run_python.py --list`).
  - An import check fails the job on a broken environment.
  - The artifact uploads only when a dataset exists.
  - Committed result files are discarded first.
- **Census join** (main-only artifacts, at most 14 days old): adds `cap_s`, `seconds`, `passed`, `measured_at`, `status` (passed/timeout/failed), `exit_code`, `env_profile` and `run_url`; `measured` comes from data.
- **Skips:** `retime: "skipped (<why>)"` marks:
  - release-cap, kill (OOM/SIGKILL/exit 137/143) and hours-long rows;
  - an entry matching more than one script;
  - a script not on disk.
- **Errors:** a fetch error is recorded and surfaces as a grey monitoring finding.

Evidence:
- **Tests:** 64 new or changed, failing on base `6f82c0b` or on the commit before their fix. Suite: 1663 passed. CI 2/2 GREEN at `a53de87`; merged as `432d8e0`.
- **Eligibility on today's live rows:** 6 of 13 SLOW rows are re-timed, all autolens_workspace_test at the 300 s cap. The other 7 are skipped with reasons. The estimated cost is about 35–40 CI minutes a week.
- **Review:** an independent Opus review found FINDINGS (an environment failure looked like "still slow", plus four nits). They were fixed; the re-review was CLEAN, and its optional nits were folded in.

Still open:
- **Witness, live half:** a manual dispatch of `no-run-retime.yml` (or the first Sunday run), then the next daily census, shows the four fields on the 6 rows. The workflow has not run yet.
- **Brain half:** M2b (PyAutoBrain#778) lets a fresh pass make the row `glance`.

## Original prompt

# Maintenance M2: parked scripts are re-measured

Type: feature
Target: pyautoheart
Repos:
- PyAutoHeart
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a census row carries `cap_s`, `seconds`, `passed` and `measured_at`; a row that now passes comes out `glance` in `batch maintain --dry-run`
Review-minutes: 15
Lane: local-dev
Unattended: ready

Slice M2 of the maintenance scope review (phase 14). The plan is `Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md`, approved by the human 2026-11-29 and copied into PyAutoBrain#769. Read its "short answer" (reason 2), sections 1 (row 4), 2 and 7. Build it after M3 (M3a and M3b): an ordering choice, not a hard dependency.

## What

A weekly Heart cloud leg runs each parked SLOW census row under its cap and publishes the result. That makes the census `glance` branch reachable, so un-parking a script that now passes can merge unattended.

## Why

- A census row is `glance` only with structured proof that it passes under its cap (`_maintain.py:219-232,702`). Heart publishes no such fields.
- A correctly parked SLOW row is over its cap by definition, so that branch is dead code today. All 20 census rows came out `judge` on 2026-11-29.
- The 11-27 decision "glance for census marker removals" cannot be reached without fresh measurements.

## Build

- A weekly cloud workflow leg in Heart. Never the laptop.
- It runs each SLOW row under its cap.
- The census publishes, per row: `cap_s`, `seconds`, `passed`, `measured_at`.
- Keep the cost to a few CI hours a week at most. Skip rows that are RAL-sized or hours-long.
- Brain's census `glance` branch reads these fields; adjust it if the field names need it.

## Witness

A census row carries the four fields. A row that now passes comes out `glance` in the dry run.

## Not in this slice

- Fixing or speeding up a parked script: that is `judge` work a shift does from the finding.
- NEEDS_FIX rows: they stay `judge`.

## Human decisions that apply (all approved 2026-11-29)

5. Tier floors: un-parking a SLOW row that now passes is `glance` (diff is `no_run.yaml` only, and the PR's own smoke run passes under the cap).
8. A weekly Heart cloud leg re-measures parked scripts, up to a few CI hours a week, after M3.
