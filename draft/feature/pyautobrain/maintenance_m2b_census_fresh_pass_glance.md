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
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a census row with a fresh structured pass (`passed`, `seconds <= cap_s < 1800`, `measured_at` after its marker date and at most 14 days old) comes out `glance` in `batch maintain --dry-run` even when its reason says "times out"; stale, pre-marker or failed measurements stay `judge`; NEEDS_FIX never goes glance; the new tests fail on base
Review-minutes: 10
Lane: local-dev
Unattended: ready
Blocked-by: active/maintenance_m4_key_easy_hygiene_modes.md (one PyAutoBrain slice at a time; M4 first, PyAutoBrain#776)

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
