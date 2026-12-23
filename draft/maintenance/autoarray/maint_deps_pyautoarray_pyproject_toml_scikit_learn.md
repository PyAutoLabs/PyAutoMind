# Maintenance: dependency cap on `scikit-learn` `<=1.8.0` in PyAutoArray/pyproject.toml excludes the newe

Type: maintenance
Target: autoarray
Repos:
- PyAutoArray
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-23
Consequence: judge
Witness: the key is absent from a fresh hygiene ledger day whose mode is complete
Review-minutes: 9
Lane: local-dev
Unattended: ready
Source-key: deps:PyAutoArray:pyproject.toml:scikit-learn

**Re-check first.** Filed from the `hygiene:deps` source (published hygiene ledger, day 2026-12-23, 10.6 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:deps`, key `deps:PyAutoArray:pyproject.toml:scikit-learn`):
> dependency cap on `scikit-learn` `<=1.8.0` in PyAutoArray/pyproject.toml excludes the newest stable release 1.10.0

**Action.** Re-check DNA's `caps.json` first (the cap may already be bumped or exempt), then bump this one cap in one PR; the library's own CI on the PR head is the proof. Never touch an exempt pin or another package.

Evidence:
```json
{
 "action": "re-check DNA's `caps.json` first (the cap may already be bumped or exempt), then bump this one cap in one PR; the library's own CI on the PR head is the proof. Never touch an exempt pin or another package",
 "date": "2026-12-23",
 "ledger_evidence": {
  "compatible_stable": "1.10.0",
  "latest": "1.10.0",
  "specifier": "<=1.8.0"
 },
 "mode": "deps",
 "mode_count": 10,
 "mode_status": "finding",
 "reference": "scikit-learn",
 "sha": "266ec95337e33a4f69f2df8f3c6c3d156c631219"
}
```

Paths: `pyproject.toml`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: deps:PyAutoArray:pyproject.toml:scikit-learn -->
<!-- filed 2026-12-23 by the maintenance writer (PyAutoBrain#733) -->
