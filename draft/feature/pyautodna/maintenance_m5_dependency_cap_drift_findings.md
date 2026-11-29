# Maintenance M5: dependency-cap drift as a finding

Type: feature
Target: pyautodna
Repos:
- PyAutoDNA
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: the hygiene ledger lists stale caps with keys; the same day gives the same keys on laptop and cloud
Review-minutes: 15
Lane: local-dev
Unattended: ready
Blocked-by: draft/feature/pyautobrain/maintenance_m4_key_easy_hygiene_modes.md (M4 first)

Slice M5 of the maintenance scope review (phase 14). The plan is `Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md`, approved by the human 2026-11-29 and copied into PyAutoBrain#769. Read its sections 1 (row 7), 2, 3 and 7. Build after M4.

## What

DNA publishes which dependency caps are stale. Brain's hygiene `deps` mode reads that and files a keyed finding per stale cap.

## Why

- The hygiene `deps` mode counts specifiers (38 on 2026-11-29), not stale caps. It has no per-finding key, so it is dropped (`_maintain.py:459`).
- Staleness needs PyPI. DNA already has it: `dna/upstream.py:available()`.

## Build

- DNA: publish stale caps from `upstream.available()`, one record per package per pyproject.
- Samplers and other deliberate pins are exempt by a recorded reason.
- Collection never upgrades anything.
- Brain: hygiene `deps` reads DNA's record. Key: `deps:<owner>:pyproject.toml:<pkg>`.
- Tier floor `judge` (dependency caps).

## Witness

The ledger lists stale caps with keys. The same day gives the same keys on laptop and cloud.

## Not in this slice

- Bumping any cap. A shift does that from the finding, as a `judge` PR.
- The existing draft `draft/maintenance/libraries/dep_cap_refresh_2026_08.md` (re-tiered to `judge` on 2026-11-29).

## Human decisions that apply (all approved 2026-11-29)

5. Tier floors: dependency caps are `judge`.
