# Maintenance: SLOW since 2026-07-30: re-measured: times out at the real 300s cap (full search, no test m

Type: maintenance
Target: autolens_workspace_test
Repos:
- autolens_workspace_test
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-03
Consequence: judge
Witness: the entry is gone from the repo's no_run.yaml and the script passes under the smoke cap
Review-minutes: 9
Lane: local-dev
Unattended: ready
Issued: 2026-12-03
Verified: 2026-12-03 3dcc9c3e (autolens_workspace_test)
Source-key: no_run:autolens_workspace_test/misc/database/scrape/multi_analysis_jax

**Re-check first.** Filed from the `census` source (board census rows, 2.1 h old). Before any work, re-read the no-run census (`batch maintain --dry-run --sources census`) and the repo's `no_run.yaml`: if the entry is gone, close this draft as already fixed and stop.

Finding (`census`, key `no_run:autolens_workspace_test/misc/database/scrape/multi_analysis_jax`):
> SLOW since 2026-07-30: re-measured: times out at the real 300s cap (full search, no test mode)

**Action.** Retime the script against the real cap, then fix its cost or remove the `no_run.yaml` entry. Speed evidence is CI: the PR head's run time against Heart's baseline for the same row. Laptop wall-clock is advisory only (on 2026-11-28 laptop scripts hit 300 s timeouts at load 33–36, #707). Put one line in the PR body: `Before → after: <before> → <after> (<CI run URL>)`.

Evidence:
```json
{
 "date": "2026-07-30",
 "entry": "misc/database/scrape/multi_analysis_jax",
 "marker": "SLOW",
 "measured": false,
 "prompt": "Use the bug skill. no_run: autolens_workspace_test misc/database/scrape/multi_analysis_jax SLOW since 2026-07-30 with no measurement \u2014 retime against the real cap, then fix it or delete the marker",
 "reason": "re-measured: times out at the real 300s cap (full search, no test mode)",
 "repo": "autolens_workspace_test"
}
```

Paths: `misc/database/scrape/multi_analysis_jax`, `no_run.yaml`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: no_run:autolens_workspace_test/misc/database/scrape/multi_analysis_jax -->
<!-- filed 2026-12-03 by the maintenance writer (PyAutoBrain#733) -->
