# Maintenance M6: stale API docs as a finding

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a seeded broken `docs/api/*.rst` entry is found; laptop and cloud counts agree
Review-minutes: 15
Lane: local-dev
Unattended: ready
Blocked-by: draft/feature/pyautobrain/maintenance_m4_key_easy_hygiene_modes.md (M4 first)

Slice M6 of the maintenance scope review (phase 14). The plan is `Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md`, approved by the human 2026-11-29 and copied into PyAutoBrain#769. Read its sections 1 (row 7), 2, 3 and 7. Build after M4.

## What

An AST check that every entry in `docs/api/*.rst` resolves to a real module and name. Each broken entry becomes a keyed hygiene finding.

## Why

- The hygiene `docs` mode is a count with no key, so it is dropped (`_maintain.py:459`).
- The real audit is an LLM skill (`/audit_docs`), which a maintenance shift cannot use as a witness.
- Counts disagree: laptop 126, cloud 88.

## Build

- An AST check: no science-stack import.
- Key: `docs:<repo>:docs/api/<f>.rst:<module>.<Name>`.
- Fix the scan root so laptop and cloud count the same files (the 126 vs 88 mismatch).
- Tier floor: `glance` while the fix's diff is `docs/` only; `judge` otherwise.

## Witness

A seeded broken entry is found. Laptop and cloud counts agree.

## Not in this slice

- Rewriting docs prose.
- Other hygiene modes: M4, M5, M7.

## Human decisions that apply (all approved 2026-11-29)

5. Tier floors: stale API docs are `glance` while the diff is `docs/` only.
