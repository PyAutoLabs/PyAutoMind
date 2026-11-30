Merged PyAutoBrain#779 on 2026-11-30 (human `/prm`). This is the Brain half of slice M2 of the maintenance scope review (PyAutoBrain#769); issue PyAutoBrain#778. The Heart half is PyAutoHeart#384 (record `complete/2026/11/maintenance-remeasure-parked-scripts.md`).

A parked SLOW census row could not reach `glance`. `_census_tier` forced `judge` whenever the reason said "times out", and an older path glanced rows with no dated measurement.

Now `_census_tier` is **glance if and only if** the row is SLOW and `_fresh_pass(row, now)` holds:
- `passed`;
- `status` is `passed` when present;
- `seconds` or `measured_s` and `cap_s` are numeric;
- `seconds <= cap_s < 1800`;
- `measured_at` is timezone-aware, at most 14 days old, at most 1 day in the future, and on a later day than the marker date.

Anything else is `judge`, and NEEDS_FIX is never `glance`. `needs_ral_reason` still reads the reason, so a killed script is never one unattended run. The draft action removes the `no_run.yaml` line only, citing the row's `run_url`, and the PR's own smoke run must pass where it runs the script.

Evidence:
- **Tests:** suite 3126 passed. CI 2/2 GREEN at `a91b494`; merged as `dbbd0aa`.
- **Review:** an independent Opus review found FINDINGS. The should-fix: the old path glanced neutral-reason rows with stale or undated evidence. It was fixed; the re-review was CLEAN, and its nits were done.

Still open:
- **Witness, live half:** after a dispatch of PyAutoHeart `no-run-retime.yml` (or the first Sunday run) and the next daily census, a row that now passes comes out `glance` in `batch maintain --dry-run`.

## Original prompt

# Maintenance M2b: a fresh structured pass makes a parked SLOW row glance

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a census row with a fresh structured pass (`passed`, `seconds <= cap_s < 1800`, `measured_at` after its marker date and at most 14 days old) comes out `glance` in `batch maintain --dry-run` even when its reason says "times out"; stale, pre-marker or failed measurements stay `judge`; NEEDS_FIX never goes glance; the new tests fail on base
Review-minutes: 10
Lane: local-dev
Unattended: ready

The Brain half of M2 (PyAutoHeart#383; plan approved by the human 2026-11-29, including "do that fresh pass"). The Heart half publishes `cap_s`, `seconds`, `passed`, `measured_at` and `env_profile` on census rows from a weekly retime.

## What

In `agents/conductors/batch/_maintain.py` `_census_tier`, a fresh structured pass overrides the `KILLED_RX` reason-text check. Today every eligible SLOW row's reason says "times out at the 300s cap", so even perfect evidence stays `judge`.

- **Fresh** means `measured_at` is no older than 14 days and later than the row's marker `date`; `seconds` and `cap_s` are numeric and not bool; `seconds <= cap_s`; `cap_s < 1800`.
- **No fresh pass** → unchanged (`judge`). NEEDS_FIX → never `glance`.
- **Summary:** "passes in Ns under its Ms cap (measured <date>)".
- **Action text:** remove the `no_run.yaml` line; the PR's own smoke run must pass under the cap.
- **Tests** in `tests/test_maintain_findings.py`, failing on base.

## Not in this slice

The Heart retime workflow and census join (PyAutoHeart#383).
