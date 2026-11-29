Merged PyAutoBrain#766 on 2026-11-29, on the human's command once the review was CLEAN. This is the code for Phase 14.4 of the maintenance orchestrator.

- **Snapshot:** a maintenance `brief --new` saves `board_before.<slot>.json` in its maintain home. It records the Heart monitoring keys, census rows, hygiene counts per mode, and the gate p50s from Heart's `timings/gates.jsonl`.
- **After-read:** `batch deltas <record>` writes `## Board deltas` outside the tick. It covers findings cleared and new, census entries removed, the change in hygiene counts, and CI minutes. `--refresh` re-reads every source.
- **Backstop:** each maintenance brief fills in earlier records that have no section yet or whose CI minutes are still pending, at most 5, newest first. When only the CI minutes are pending, it replaces just `### CI minutes`. A failed timings read leaves "pending" in place.
- **CI minutes** = the change in each gate's p50, summed over gates present in both lines, which is minutes for one pass. They show pending until a line is dated after the snapshot's day.
- **The tick never reads Heart:** a textual guard covers `_digest.py`, and a subprocess guard checks that `_board_delta` and `_maintain` are never loaded by the tick.

Full suite 2958 passed. The independent Opus review took 3 rounds:
- round 1, a major finding: a shared `--home` overwrote snapshots, so a pending record could never be completed. Fixed by per-slot snapshots.
- round 2, minor findings: pending CI minutes were demoted on a failed read, and two asserts never ran.
- round 3: CLEAN.

Heart dev-ship GREEN.

Still open:
- **The witness:** the next live maintenance shift, bigger than the last. The human sets its merge-cap and review-at. Its brief names `draft/research/pyautobrain/first_shift_checks_attach_desktop_projects.md` for the human's attach, desktop-list and Projects checks. Its `## Board deltas` must agree with the Heart and Brain boards read after it.

## Original prompt

# Phase 14.4 Board-delta digest for maintenance shifts

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-27
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a live maintenance shift whose digest `## Board deltas` section (findings cleared or new, census entries removed, hygiene count change; CI minutes the next day from Heart `timings/gates.jsonl`) agrees with the Heart and Brain boards read after it
Review-minutes: 10
Lane: local-dev
Unattended: never
Issued: 2026-11-29
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/764

Slice 14.4 of `draft/feature/pyautobrain/maintenance_orchestrator.md`. Depends on 14.3. The witness needs a live maintenance shift. The M3 gate it waited on (PyAutoBrain#574) closed 2026-11-29 with the stage-2 unattended `glance` grant (#755).

## What

- **Before:** at `brief --new`, a snapshot of the monitoring keys, census rows, hygiene counts and gate p50s goes into the slot.
- **After:** at `batch collect` and the late window, an after-read builds the deltas.
- **Constraint:** the tick never reads Heart.
- **CI minutes:** lag, because gates need runs. They are reported from the committed daily timings.
