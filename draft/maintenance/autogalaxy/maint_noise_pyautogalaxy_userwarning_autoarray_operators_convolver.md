# Maintenance: [noise] UserWarning from autoarray.operators.convolver (PyAutoGalaxy, first-party, 50 reco

Type: maintenance
Target: autogalaxy
Repos:
- PyAutoGalaxy
- PyAutoArray
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-30
Consequence: judge
Witness: the key is absent from the next `main` run's `cli_noise.json` (Heart's `performance.noise` block, with the repo read and not over the published cut); the PR's own CI leg's `cli_noise.json` is the proof
Review-minutes: 9
Lane: local-dev
Unattended: ready
Source-key: noise:PyAutoGalaxy:UserWarning:autoarray.operators.convolver:No blurring_image provided. Only the direct image will be convolved. This may change the correctness of the PSF

**Re-check first.** Filed from the `noise` source (published board, 0.8 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources noise`). Close this draft as already fixed only when the key is gone AND its repo is fully covered: in `repos_read`, not named on the read line's "not covered" (missing, a leg missing, a plugin error) or "over the top-N cut" lists. If the repo is named there, the key's state is unknown: never close it by hand; check the repo's newest main `cli_noise.json` artifact before any edit. Then reproduce: run the named test (`first_nodeid`) with `-W default` and find the call site.

Finding (`noise`, key `noise:PyAutoGalaxy:UserWarning:autoarray.operators.convolver:No blurring_image provided. Only the direct image will be convolved. This may change the correctness of the PSF`):
> [noise] UserWarning from autoarray.operators.convolver (PyAutoGalaxy, first-party, 50 records): No blurring_image provided. Only the direct image will be convolved. This may change the correctness of the PSF

**Action.** Fix the call site that emits it (or the deprecated call it warns about), so the warning or log line no longer fires; where it cannot be fixed here (a third-party library's own warning), add one narrow `filterwarnings` entry matching this message and module, with a written reason beside it. Never silence a whole category or module, and never drop a test to quiet it.

**Owning library.** The call site is in `PyAutoArray` (`autoarray.operators.convolver`), not in `PyAutoGalaxy`, whose tests only observe it: the fix lands in `PyAutoArray`. `PyAutoGalaxy`'s next `main` run is still the witness.

Evidence:
```json
{
 "action": "fix the call site that emits it (or the deprecated call it warns about), so the warning or log line no longer fires; where it cannot be fixed here (a third-party library's own warning), add one narrow `filterwarnings` entry matching this message and module, with a written reason beside it. Never silence a whole category or module, and never drop a test to quiet it",
 "count": 50,
 "first_nodeid": "test_autogalaxy/aggregator/test_dataset_setup.py::test__imaging_from__setup_json__reapplied",
 "kind": "warning",
 "legs": {
  "unit/3.12": 25,
  "unit/3.13": 25
 },
 "module": "autoarray.operators.convolver",
 "msg": "No blurring_image provided. Only the direct image will be convolved. This may change the correctness of the PSF",
 "observed_at": "2026-11-30T16:53:48+00:00",
 "origin": "first_party",
 "path_repo": "PyAutoArray",
 "run_urls": [
  "https://github.com/PyAutoLabs/PyAutoGalaxy/actions/runs/46466144217"
 ],
 "warncls": "UserWarning"
}
```

Paths: `PyAutoArray/autoarray/operators/convolver.py`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: noise:PyAutoGalaxy:UserWarning:autoarray.operators.convolver:No blurring_image provided. Only the direct image will be convolved. This may change the correctness of the PSF -->
<!-- filed 2026-11-30 by the maintenance writer (PyAutoBrain#733) -->
