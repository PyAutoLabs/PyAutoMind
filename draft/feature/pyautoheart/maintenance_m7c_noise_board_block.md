# Maintenance M7c: aggregate CLI noise and publish a board block

Type: feature
Target: pyautoheart
Repos:
- PyAutoHeart
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: two daily `heart-health.yml` ticks list the same noise keys (bar genuine changes) in the board's `noise` block; `monitoring.findings` gains no noise row; a warning seen only on a PR branch is absent; the new tests fail on base
Review-minutes: 15
Lane: local-dev
Unattended: ready
Blocked-by: draft/feature/pyautoheart/maintenance_m7a_unit_warnings_capture.md (M7a first; M7b rows join when it lands)

Build slice M7c of the CLI-noise plan, PyAutoHeart#380 (approved by the human 2026-11-29). Read "Slice M7c" there first.

## What

- `heart/checks/cli_noise.py` reads the `cli_noise.json` files from the zips `unit_timings.sh` / smoke timings already download (no second artifact listing). **`main` runs only** (reuse `select_artifacts`' main-only default from PyAutoHeart#382; record `complete/2026/11/heart-timing-rows-main-only.md`). It merges legs, writes `state/cli_noise.json` and appends `timings/noise/<repo>.jsonl`.
- `dashboard.py`: a `noise` block (`rows`, `observed_at`, `coverage: {repos_read, repos_missing}`), modelled on M3a's `_budget_block`. It is not a Section and `monitoring.walk` skips it, so it never becomes a monitoring finding. Plus an HTML panel. Rows carry `origin: first_party|third_party`.

## Not in this slice

- The Brain source (M7d). Any fix to a noisy module.
