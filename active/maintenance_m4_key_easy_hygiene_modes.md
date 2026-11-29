# Maintenance M4: key the config, crlf, artifacts and tokens hygiene modes

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: the hygiene ledger's `unkeyed` list no longer names config, crlf, artifacts or tokens; two days give the same keys; laptop and cloud agree
Review-minutes: 15
Lane: local-dev
Unattended: ready

Slice M4 of the maintenance scope review (phase 14). The plan is `Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md`, approved by the human 2026-11-29 and copied into PyAutoBrain#769. Read its "short answer" (reason 3), sections 1 (row 7), 3 and 7. It can be built in parallel with M1; M5 and M6 wait on it.

## What

Give four count-only hygiene modes a per-finding key so the maintenance orchestrator can file them. List the modes that are still unkeyed, with counts, in the brief instead of dropping them.

## Why

- The hygiene adapter keeps the five keyed modes and drops the rest without a line (`_maintain.py:459`; `_hygiene_ledger.py:71`).
- `config`: detail records exist, but there is no `--json-row`.
- `crlf` and `artifacts`: the file list is computed, then only counted.
- `tokens`: violations are free strings, and the laptop (1) and cloud (0) disagree.

## Build

- Findings lists with keys:
  - `config:<ws>:config/<file>:<keypath>`;
  - `crlf:<repo>:<path>`;
  - `artifacts:<repo>:<path>`;
  - `tokens:<repo>:<file>:<budget>`.
- Tier floors: `crlf` is `glance` (the diff changes line endings only); `config`, `artifacts` and `tokens` are `judge`.
- Make laptop and cloud agree on `tokens` (find why they differ).
- In the maintenance brief, list each still-unkeyed mode with its count instead of dropping it.

## Witness

The ledger's `unkeyed` list no longer names these four modes. Two runs a day apart give the same keys. Laptop and cloud agree.

## Not in this slice

- `deps`: M5. `docs`: M6. `noise`: M7. `perf` (imports): M3b.
- `tidy` and `packaging` stay out: local checkout state, owned by Gut and `/repo_cleanup` (decision 6).

## Human decisions that apply (all approved 2026-11-29)

5. Tier floors as in plan section 2: `crlf` `glance`; `config`, `artifacts`, `tokens` `judge`.
6. `tidy` and `packaging` stay out.
