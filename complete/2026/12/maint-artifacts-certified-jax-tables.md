Already fixed: a false positive. The `.npz` tables are runtime package data, and the hygiene `artifacts` detector now skips files declared as package data (PyAutoBrain#862, merged 2026-12-18; record `complete/2026/12/certified-tables-artifact-false-positive.md`). This draft was re-filed from a ledger day built before that fix. The 2026-12-21 hygiene ledger no longer lists the key. The filed action (`git rm --cached`) would break `CertifiedPointSolver` and must not be done. Closed 2026-12-21 from the dashboard "Looks shipped — confirm" review.

## Original prompt

# Maintenance: tracked file PyAutoLens/autolens/point/solver/certified/data/certified_jax_tables.npz look

Type: maintenance
Target: autolens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-18
Consequence: judge
Witness: the key is absent from a fresh hygiene ledger day whose mode is complete
Review-minutes: 9
Lane: local-dev
Unattended: ready
Source-key: artifacts:PyAutoLens:autolens/point/solver/certified/data/certified_jax_tables.npz

**Re-check first.** Filed from the `hygiene:artifacts` source (published hygiene ledger, day 2026-12-18, 14.3 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:artifacts`, key `artifacts:PyAutoLens:autolens/point/solver/certified/data/certified_jax_tables.npz`):
> tracked file PyAutoLens/autolens/point/solver/certified/data/certified_jax_tables.npz looks like a leaked output or data file

Previously filed and closed as `complete/2026/12/certified-tables-artifact-false-positive.md`; the key is listed again — read that record before starting.

**Action.** Remove the tracked artifact from git (`git rm --cached`) and add a `.gitignore` rule so the output is not committed again.

Evidence:
```json
{
 "action": "remove the tracked artifact from git (`git rm --cached`) and add a `.gitignore` rule so the output is not committed again",
 "date": "2026-12-18",
 "mode": "artifacts",
 "mode_count": 4,
 "mode_status": "debris",
 "reference": "",
 "sha": "bd07411e50624fdad88c5c5a2d62321a6505195d"
}
```

Paths: `autolens/point/solver/certified/data/certified_jax_tables.npz`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: artifacts:PyAutoLens:autolens/point/solver/certified/data/certified_jax_tables.npz -->
<!-- filed 2026-12-18 by the maintenance writer (PyAutoBrain#733) -->
