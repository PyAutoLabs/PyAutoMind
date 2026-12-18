Hygiene `artifacts` detector skips files a repo declares as package data; the PyAutoLens certified
point-solver tables are no longer flagged.

The detector flagged every tracked `.npz`/`.npy`/... outside fixture folders, including
`autolens/point/solver/certified/data/*.npz`. Those tables are runtime package data (`tables.py` loads
them; `pyproject.toml` `[tool.setuptools.package-data]` ships them). The filed action
(`git rm --cached` + `.gitignore`) would have broken `CertifiedPointSolver` (102 passed → 27 failed / 25
errors without the file). The human answered Q61 with A: fix the detector in PyAutoBrain; PyAutoLens is
untouched. Decision taken: `pyproject` package-data is the declaration; MANIFEST.in / setup.cfg are not read.

CI green. Merged by the human's /prm, 2026-12-18; PyAutoLens#939 closed by hand at close-out (the PR is
in PyAutoBrain). A fresh hygiene day should show the key absent.

- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/939
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/862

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
Filed: 2026-12-17
Consequence: judge
Witness: the key is absent from a fresh hygiene ledger day whose mode is complete
Review-minutes: 9
Lane: local-dev
Unattended: ready
Verified: 2026-12-18 d393d93e (PyAutoLens)
Source-key: artifacts:PyAutoLens:autolens/point/solver/certified/data/certified_jax_tables.npz

**Re-check first.** Filed from the `hygiene:artifacts` source (published hygiene ledger, day 2026-12-17, 20.5 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:artifacts`, key `artifacts:PyAutoLens:autolens/point/solver/certified/data/certified_jax_tables.npz`):
> tracked file PyAutoLens/autolens/point/solver/certified/data/certified_jax_tables.npz looks like a leaked output or data file

**Action.** Remove the tracked artifact from git (`git rm --cached`) and add a `.gitignore` rule so the output is not committed again.

Evidence:
```json
{
 "action": "remove the tracked artifact from git (`git rm --cached`) and add a `.gitignore` rule so the output is not committed again",
 "date": "2026-12-17",
 "mode": "artifacts",
 "mode_count": 4,
 "mode_status": "debris",
 "reference": "",
 "sha": "6555b8b11276d3548b1810faf59e8e84bab73c64"
}
```

Paths: `autolens/point/solver/certified/data/certified_jax_tables.npz`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: artifacts:PyAutoLens:autolens/point/solver/certified/data/certified_jax_tables.npz -->
<!-- filed 2026-12-17 by the maintenance writer (PyAutoBrain#733) -->

## Answers from the human
- Q61 (2026-12-18, shift 2026-12-17-pm question on PyAutoLens#939): A: teach the hygiene artifacts detector to skip files a repo declares as package data, with a test (one small PyAutoBrain PR); PyAutoLens is untouched. https://github.com/PyAutoLabs/PyAutoLens/issues/939#issuecomment-7834770912
