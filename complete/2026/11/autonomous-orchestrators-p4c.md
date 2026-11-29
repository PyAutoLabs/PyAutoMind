## Outcome (2026-11-29, close-out of PyAutoBrain#574)

The pilot ran from 2026-11-05 to 2026-11-28. Every number below comes from
`PyAutoMind/batches/pilot/pilot.md`, with its `?` cells filled at this
close-out (the sentence under its table says from where).

**Shifts run.** 22 rows: 4 shadow (2026-11-05-am, 2026-11-05-pm,
2026-11-13-am, 2026-11-27-pm) and 18 live. The witness asks for at least 6
rows with 2 shadow baseline rows, each with `review-minutes-actual` filled.
All 22 are filled. One live row, 2026-11-06-am, did no work: systemd killed
all 3 workers at spawn (PyAutoBrain#592), and 2026-11-06-pm re-ran it.

**Planned vs actual review minutes.** The target was within 25 % by the
sixth shift. It was not met, on any shift. Every row came in under plan:

- all 22 rows: 835 planned, 168 actual; median actual/planned 0.17;
- the 17 live rows with work: median 0.22 (range 0.11 to 0.44);
- the sixth row, 2026-11-14-pm: 15 planned, 5 actual (0.33);
- the last five rows: 45/30/45/45/45 planned, 5 each (0.11 to 0.17).

So the plan over-estimates review by about 4 to 5 times. The largest real
review was 20 minutes (2026-11-16-pm). The miss is in the estimate: no
shift ran over its plan.

**Revert and corrective rate.** 0 reverts in 22 shifts. The stage-2 table
has 12 unattended `glance` rows: 11 `merged-unchanged` and 1 amended to
`merged-after-substantive-change` (autolens_workspace#714, a doubled
backslash that shows as `\\chi` in the generated notebook). It led to one
follow-up draft (`maint_raw_docstring_imaging_mge_likelihood_function.md`)
and a close-out checklist fix (PyAutoBrain#753). For comparison, the stage-1
`glance` window in `autonomy_log.md` has 164 `merged-unchanged` and 2
amended rows, and the calibration runs table has 578 rows with one revert
(2026-07-14). One amended row in 12 (8 %) is a higher amend rate than
stage 1 (about 1 %), on a small sample, with no revert. It is no worse on
reverts.

**Verified work per review-minute.** Live: 21 merges over 147 minutes, 0.14
per minute. Shadow baseline: 24 merges over 21 minutes, 1.14 per minute. On
these numbers live is about 8 times lower. The two are not like-for-like.
Shadow minutes counted only the human's review of their own merges, not the
development time behind them. Live minutes cover reading the digest, the
workers' PRs and `/prm` for the rest; the workers did the development. A
fair comparison would count the human's development time in the shadow
windows, and that was never logged. So this measure is not met as
written, and the data cannot say whether it would be met on a fair count.

**Unattended `glance` merges and the M3 gate.** 11 `glance` auto-merges in
pilot shifts. The stage-2 table holds 12; the twelfth, PyAutoGalaxy#728,
came from shift 2026-11-19-am, which has no pilot row. The first 10 stage-2
rows were all `merged-unchanged`. The human ruled "Grant" on 2026-11-29:
`PyAutoBrain/AUTONOMY.md` "Stage-2 unattended `glance` granted —
2026-11-29".

**Tokens and crashes.** 15,519,085 tokens over the 16 live rows that
measured them (2026-11-24-am is `unmeasured`; shadow rows run no workers).
2 workers crashed (2026-11-14-pm2 and 2026-11-14-pm3), none after that.
Pushes: 4, all in those two shifts. Drafts filed: 0.

**Overrule rate.** 6 overrules were recorded, all in the first shadow shift
(2026-11-05-am). No batch record records any other. The 18 cells left as
`?` were filled as 0 by the human's ruling "0 unless recorded". So 6
overrules in 22 shifts, none in a live shift.

**First-shift checks.** Not checked (the human's ruling, "Not checked"):
whether `claude attach` works on a live worker, whether `--bg` workers
show in the desktop app's session list, and whether Claude Code Projects is
in the UI. The watcher saw workers' liveness through `claude agents --json
--all` (`AgentsView`, `agents/conductors/batch/_orchestrator.py`).

**"Goal decomposition files drafts only".** Keep it. The human ruled "Keep
drafts-only". The pilot ran only named or backlog tasks and never broke a
goal into tasks, so there is no evidence to loosen it. A dated note in
AUTONOMY.md records this.

**Follow-ups worth filing (not filed here).**

1. Retire or rename `gate-open: PyAutoBrain#574` in live maintenance briefs
   (`_brief.py`, `MAINTENANCE_GATE`), now the gate is granted.
2. The planned review minutes are 4 to 5 times too high. Re-base
   `review-minutes-planned` (and the sizing faculty's review cost) on the 22
   actual rows.
3. Log the human's development time in any future shadow baseline, so
   "work per review-minute" compares like with like.
4. The `claude attach`, desktop-app list and Projects checks are still
   open; check them at the next live shift.
5. Token measurement failed on 2026-11-24-am (`unmeasured`); find why.

**Shipped.** Doctrine PR https://github.com/PyAutoLabs/PyAutoBrain/pull/755 (merge 34254ccf40e9006533136e8e7436d6636b5d4f23), merged by human /prm 2026-11-29. Pilot ledger `?` cells filled in Mind 3d50b986a. The five follow-ups above were filed 2026-11-29 (Mind b4ae06630): `draft/refactor/pyautobrain/retire_gate_open_574_in_maintenance_briefs.md`, `draft/feature/pyautobrain/rebase_planned_review_minutes_on_actuals.md`, `draft/feature/pyautobrain/shadow_baseline_logs_human_dev_time.md`, `draft/research/pyautobrain/first_shift_checks_attach_desktop_projects.md`, `draft/bug/pyautobrain/shift_tokens_unmeasured_2026_11_24_am.md`.

## Original prompt

# Autonomous orchestrators phase 4c: run the Dev orchestrator pilot (2 shadow + ≥4 live shifts)

Type: research
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
Difficulty: medium
Autonomy: human-required
Priority: high
Status: formalised
Filed: 2026-11-04
Issued: 2026-11-04
Epic: autonomous-orchestrators
Phase: 4
Consequence: judge
Witness: `PyAutoMind/batches/pilot.md` holds ≥ 6 shift rows, the 2 shadow baseline rows included, each with `review-minutes-actual` filled; a write-up evaluates the epic's "Success measures (pilot)" against them (planned vs actual minutes within 25 % by the sixth shift, revert/corrective-PR rate vs the calibration log, verified work per review-minute vs the shadow baseline); it records whether `claude --bg` workers are attachable and whether they appear in the desktop app's session list, and whether Claude Code Projects is available in the UI
Review-minutes: 60
Unattended: never
Lane: local-dev

Parent: draft/feature/pyautobrain/autonomous_orchestrators_epic.md, phase 4; slice 4c of 4a–4c. Mostly the human's time: this slice is the pilot itself, not code. Any fix it uncovers is filed as its own prompt.

1. **The human installs the watcher timer.** The steps are in `PyAutoBrain/agents/conductors/batch/AGENTS.md` "Installing the timer is the human's act"; no session installs it.
2. **Two shadow shifts** (`shadow: yes`, from 4a) set the baseline: the orchestrator proposes and digests, and the human works as today and logs minutes.
3. **At least four live shifts:** 2–3 workers, 2 h each, only `notify` / `glance` work plus invariance or refactor tasks, `glance` merges under the 4b guards with `merge-cap:` set in each brief.
4. **First-shift checks:** `claude attach <id>` on a live worker, and whether `--bg` sessions show in the desktop app, recorded either way. Check Claude Code Projects in the UI; if it is there, trial it for the cloud lane only, with Mind and auto-memory kept as the sources of truth.
5. **Write-up** at `complete/` close-out: the success measures, the overrule rate, and a recommendation on loosening "Goal decomposition files drafts only" (AUTONOMY.md, which says it is never loosened before this evidence exists).

Tier: judge — merge mode: human `/prm`.

<!-- filed by hand 2026-11-04 when phase 4 was sliced 4a–4c (agent proposal, human approved filing); headers mirror intake's -->
