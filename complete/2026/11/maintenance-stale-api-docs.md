Merged PyAutoBrain#781 on 2026-11-30 (human `/prm`). Slice M6 of the maintenance scope review (PyAutoBrain#769); issue PyAutoBrain#780.

The hygiene `docs` mode was an unkeyed count, and laptop and cloud disagreed (126 vs 88, because the laptop read gitignored Sphinx output). Now:

- **`_hygiene_docs.py`** (stdlib `ast` plus `git`) resolves every entry in tracked, top-level `docs/api/*.rst` files across library and organ repos.
  - **Unresolvable is unknown, never broken:**
    - dynamic namespaces (a non-def `__getattr__`, setattr / vars / globals writes, `sys.modules` stores, a lazy dict grown elsewhere);
    - class members of classes with bases or patched at module level;
    - external bare names under `currentmodule`;
    - packages from absent repos or shipped by two repos.
  - Missing or never-checked-out repos make the row partial.
- **Findings:** `docs:<repo>:docs/api/<f>.rst:<module>.<Name>`; `glance` while the diff is `docs/` only.
- **`pyauto-brain docs-scope`** (exit 0 pass, 1 outside `docs/`, 2 can't tell) is the one docs-only check. The shift watcher (glance and notify) and `/prm`'s tiered merge both refuse on any non-zero exit.

Evidence:
- **Tests:** suite 3186 passed. CI 2/2 GREEN at `f0d7ddf`; merged as `aaba2be`.
- **Live:** 577 entries, 571 resolved, 0 broken, 6 unknown (the autocti arcticpy re-exports). A seeded broken entry is found.
- **Old snapshots:** 90 / 83 / 60 / 55 broken, each later fixed by a real commit.
- **Review:** an independent Opus review found FINDINGS (16 adversarial false-broken cases, and the `/prm` path unguarded). They were fixed: 16 → 1, which is genuinely undefined. Only 1 of 1100 library modules reads open. The re-review was CLEAN.

Still open:
- **Witness, live half:** the next Brain Board ledger line lists `docs` as keyed, and laptop and cloud counts agree.
- **Residual exotic false-broken shapes:** an aliased `globals()`; `this = sys.modules[__name__]; this.X =`.

## Original prompt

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
Issued: 2026-11-30
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a seeded broken `docs/api/*.rst` entry is found; laptop and cloud counts agree
Review-minutes: 15
Lane: local-dev
Unattended: ready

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
