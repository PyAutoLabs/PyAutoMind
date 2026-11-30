Slice M5 of the maintenance scope review (PyAutoBrain#769), in two halves, both merged on 2026-11-30 (human `/prm`):

- **M5a:** PyAutoDNA#10 (issue PyAutoDNA#9), merged as `7432d73`.
- **M5b:** PyAutoBrain#783 (issue PyAutoBrain#782), merged as `82d2559`.

The hygiene `deps` mode only counted capped specifiers (unkeyed, dropped), and staleness needed PyPI. Now:

- **DNA, `python -m dna caps`:**
  - It evaluates every upper-bounded or pinned specifier in the PyAuto library and organ pyprojects (from PyAutoMind's `repos.yaml`, filtered to DNA's public allowlist with owner PyAutoLabs) against PyPI at the shared Python floor (3.12). Python markers are judged at the floor.
  - It publishes `caps.json` (`dna_caps/1`) on Pages daily at 03:41 UTC.
  - **Exemptions** in `exemptions.yaml` carry a reason and review date: the sampler doctrine (dynesty, nautilus-sampler, zeus-mcmc, ultranest, emcee), getdist, and the exact nufftax and Intel-macOS finufft lines. The jax decision page counts only for its exact `recommended` range.
  - **Partial runs refuse:** exit 2 and no file. A PyPI failure is an error row, never "not stale". Nothing is upgraded.
- **Brain, `_hygiene_deps.py`:**
  - It reads `caps.json?ts=` from DNA's Pages and files one `judge` finding per stale, non-exempt cap: `deps:<repo>:pyproject.toml:<pkg>`, with no versions in the key.
  - A missing, stale (>36 h), future-dated, errored, unkeyable or partially scanned record reads partial, never clean, so M8 never closes drafts on it.

Evidence:
- **Tests:** DNA suite 47 passed (CI 4/4 GREEN at `1f86ec0`). Brain suite 3213 passed (CI 2/2 GREEN at `f7847ed`).
- **Live:** `caps.json` was first published 2026-11-30T08:44Z, which satisfies M5a's witness. Brain reads 10 keys from it:
  - PyAutoFit: corner, gprof2dot, networkx, psutil, scipy, sqlalchemy, xxhash;
  - PyAutoArray: scikit-learn, scipy;
  - PyAutoGalaxy: colossus.
  - 9 exempt, 8 withheld.
- **Review:** an independent Opus review of M5a found FINDINGS (an all-clones-failed run looked like "no stale caps"; exemptions over-covered). They were fixed, and the re-review was CLEAN. M5b's review was CLEAN, and its nits were done.

Still open:
- **Witness, live half:** the Brain Board ledger lists the stale caps with keys, the same on laptop and cloud the same day.

## Original prompt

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
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: the hygiene ledger lists stale caps with keys; the same day gives the same keys on laptop and cloud
Review-minutes: 15
Lane: local-dev
Unattended: ready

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
