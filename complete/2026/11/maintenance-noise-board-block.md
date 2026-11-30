Merged PyAutoHeart#388 on 2026-11-30 (human `/prm`). Build slice M7c of the CLI-noise plan (PyAutoHeart#380); issue PyAutoHeart#387.

Heart aggregates the `cli_noise.json` legs that M7a's plugin writes into each library's `unit-timings-<py>` artifact: main-only, forks excluded, from the zips `unit_timings.sh` already downloads.
- Every record is re-keyed with Heart's normaliser. Legs merge, and the result goes to `state/cli_noise.json` (`cli_noise_rollup/1`).
- **Coverage:** `repos_read`, plus `repos_missing` with reasons and plugin `errors`. Missing coverage never reads as "no noise".
- **History:** the committed `timings/noise/<repo>.jsonl` keeps the top 50 keys plus totals and `omitted` (about 8.5 KB per line). It skips unchanged runs, and a full read supersedes a partial one.
- **Board:** an advisory `performance.noise` block (top 10 per repo, no raw examples, escaped HTML panel). It is not a Section and is skipped by `monitoring.walk`, so it is never a monitoring finding.
- **Normaliser:** development and local versions become `<v>` and exponents `<n>`; `inf`, `nan` and complex values stay distinct.

Evidence:
- **Tests:** suite 1757 passed. CI 2/2 GREEN at `89b3a5a`; merged as `4018327`.
- **Live proof** on the M7a PyAutoFit sample: 208 keys, a 6.5 KB board block, an 8.5 KB history line.
- **Review:** an independent Opus review was CLEAN (the daily run can't break, no XSS, re-keying is idempotent). Its nits were done.

Still open:
- **Witness, live half:** after a library CI run uploads `cli_noise.json`, two daily heart-health ticks list the same noise keys, and `monitoring.findings` gains no noise row.

Unblocks M7d (the Brain `noise` source).

## Original prompt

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
Issued: 2026-11-30
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: two daily `heart-health.yml` ticks list the same noise keys (bar genuine changes) in the board's `noise` block; `monitoring.findings` gains no noise row; a warning seen only on a PR branch is absent; the new tests fail on base
Review-minutes: 15
Lane: local-dev
Unattended: ready

Build slice M7c of the CLI-noise plan, PyAutoHeart#380 (approved by the human 2026-11-29). Read "Slice M7c" there first.

## What

- `heart/checks/cli_noise.py` reads the `cli_noise.json` files from the zips `unit_timings.sh` / smoke timings already download (no second artifact listing). **`main` runs only** (reuse `select_artifacts`' main-only default from PyAutoHeart#382; record `complete/2026/11/heart-timing-rows-main-only.md`). It merges legs, writes `state/cli_noise.json` and appends `timings/noise/<repo>.jsonl`.
- `dashboard.py`: a `noise` block (`rows`, `observed_at`, `coverage: {repos_read, repos_missing}`), modelled on M3a's `_budget_block`. It is not a Section and `monitoring.walk` skips it, so it never becomes a monitoring finding. Plus an HTML panel. Rows carry `origin: first_party|third_party`.

## Not in this slice

- The Brain source (M7d). Any fix to a noisy module.
