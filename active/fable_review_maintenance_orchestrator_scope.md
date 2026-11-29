# Fable review: the maintenance orchestrator should pick up all the organism's upkeep, not just cosmetics

Type: research
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoHeart
- PyAutoMind
Difficulty: large
Autonomy: supervised
Priority: high
Status: draft
Filed: 2026-11-29
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a written review and plan, approved by the human, that names every reason a maintenance shift today passes over census, timing and hygiene work. It gives a sliced plan (each slice with a `Witness:` and a tier) after which a live maintenance shift names CI and test speed-ups, skipped-script fixes and the remaining hygiene modes as tasks alongside the cosmetic fixes it already does.
Review-minutes: 30
Lane: any
Unattended: never

**Run this in a Fable session.** Fable is the architect: it does the review and the plan, and it delegates any reading-heavy survey and all edits to Opus, as `skills/MODEL_DELEGATION.md` says. Planning only: no build. The plan goes in `Science/scratch/maintenance_scope_review_<date>/`, and the build slices are filed as Mind drafts only after the human approves the plan.

## The human's goal

The maintenance orchestrator (phase 14) works, but it only does cosmetic work: LaTeX escapes and docstrings. **From now on it should pick up every kind of upkeep the boards report:**
- speeding up CI gates and slow unit tests;
- fixing or speeding up the skipped scripts in the no-run census (SLOW and NEEDS_FIX);
- CLI noise;
- dependency-cap drift;
- stale API docs;
- and the cosmetic fixes it already does.

This review works out what stops that today and plans the change. It also reviews the orchestrator's work and design so far, as built in phases 14.0–14.5.

## Evidence so far

- **Shift 2026-11-29-pm** (`batches/2026-11-29-pm.md`, PyAutoMind#614; the first live maintenance shift under the M3 stage-2 `glance` grant, #755):
  - 5 tasks: 4 LaTeX-escape docstring fixes and 1 CI-red diagnosis.
  - It closed early, after 31 min. 3 PRs merged unattended (autolens_workspace#723–#725); #726 was held by merge-cap 3.
  - The proof packets were good: detector before and after, identical AST, an independent review CLEAN, Heart GREEN.
  - The escape tasks were sized "large" for 1–18 line diffs.
- **The two trial shifts of 2026-11-28** (`batches/2026-11-28-pm.md`, `-pm2.md`) look similar: docstring and escape work only.
- **What a live read of 2026-11-29 found:**

  | Source | Tier floor | Count |
  |---|---|---|
  | census | judge | 20 |
  | timing | judge | 5 (of 21 timing rows; only Heart-flagged rows count, decision 4 of 11-27) |
  | hygiene:escapes | glance | 2 |
  | monitoring | glance | 2 |

  With `--maintenance-tiers glance`, the default, every census and timing finding is excluded. The brief used to drop them without a line saying so. That is fixed (PyAutoBrain#768, record `complete/2026/11/maintenance-out-of-tier-findings.md`): they are now listed under `### Out of tier (N)`. A live preview on 2026-11-29 showed 25 of them (20 census, 5 timing).
- **The hygiene ledger keys only 5 modes:** docstrings, escapes, extras, optdeps and refs. Slow tests and imports, CLI noise, dependency caps and stale API docs are unkeyed (the ledger counts 5 unkeyed modes), so they never become findings.

## What the review must settle

1. **Why the work is passed over.** List every filter between "a board reports it" and "a shift names it", with code references:
   - source reads;
   - Heart-flag-only timing;
   - unkeyed hygiene modes;
   - tier floors;
   - the brief's tiers;
   - the cap;
   - repo claims, which cost 64 drafts on 11-29;
   - the dedupe.

   For each, say whether it stays, changes or goes.
2. **Tiers and merge authority for speed work.**
   - Should `judge`-floor maintenance tasks run in every maintenance shift by default, landing as PRs for `/prm`?
   - Which speed-ups could earn `glance` through a mechanical witness? Examples: a measured test or gate speed-up with outputs unchanged; a census script that runs under its cap and passes. Phase 7a's golden-number gate (`complete/2026/11/phase-7a-parity-gates-plan.md`, slices `golden_parity_s*`) is one such witness for refactors.
   - Revisit the 11-27 tier floors (human decision 2) now that stage-2 `glance` is granted.
3. **Making every hygiene mode a finding:** which unkeyed modes can be keyed, how, and in which repo (Brain's hygiene ledger, Heart's timings).
4. **Shift shape once the work is real:**
   - maintenance cap, merge-cap and review-minute budget;
   - mixing `glance` and `judge` work;
   - laptop limits: no multi-hour laptop runs, so heavy speed-up verification goes to RAL;
   - sizing calibration: 1-line fixes are sized "large".
5. **Design review of 14.0–14.5:** what works and what to keep; what is fragile or over-built; and how it reuses the dev orchestrator (watcher, briefs, digest, gates). Include the 14.4 board deltas: their witness is pending a `--refresh` after the 2026-11-30 ledger and timings lines, and Heart's latest timings line is 2026-11-26.
6. **Out of scope stays out:** experiments and new capability (phase 15), phase 7b, and releases.
7. **The sliced build plan:** each slice with a `Witness:`, a tier, Review-minutes and its dependencies, in the order that gets a shift doing real speed work soonest. The silent-drop bug is already fixed (PyAutoBrain#768).

## Read first

- `draft/feature/pyautobrain/maintenance_orchestrator.md` (the epic) and its records `complete/2026/11/{hygiene-ledger,maintenance-finding-adapters,maintenance-prompt-writer,maintenance-brief,maintenance-hygiene-timing-sources,maintenance-board-delta-digest}.md`
- `Science/scratch/phase14_maintenance_plan_2026-11-27/PLAN.md` (the original plan and survey)
- PyAutoBrain `agents/conductors/batch/AGENTS.md`, "The maintenance brief" and "Maintenance findings"; `AUTONOMY.md` maintenance paragraphs and "Merge authority follows Consequence"
- The shift records `batches/2026-11-28-pm.md`, `batches/2026-11-28-pm2.md`, `batches/2026-11-29-pm.md`
