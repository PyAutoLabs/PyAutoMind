# Maintenance: [noise] SyntaxWarning from autogalaxy.operate.lens_calc (HowToGalaxy, first-party, 4 recor

Type: maintenance
Target: howtogalaxy
Repos:
- HowToGalaxy
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-18
Consequence: judge
Witness: the key is absent from the next `main` run's `cli_noise.json` (Heart's `performance.noise` block, with the repo read and not over the published cut); the PR's own CI leg's `cli_noise.json` is the proof
Review-minutes: 9
Lane: local-dev
Unattended: ready
Source-key: noise:HowToGalaxy:SyntaxWarning:autogalaxy.operate.lens_calc:invalid escape sequence '\s'

**Re-check first.** Filed from the `noise` source (published board, 0.1 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources noise`). Close this draft as already fixed only when the key is gone AND its repo is fully covered: in `repos_read`, not named on the read line's "not covered" (missing, a leg missing, a plugin error) or "over the top-N cut" lists. If the repo is named there, the key's state is unknown: never close it by hand; check the repo's newest main `cli_noise.json` artifact before any edit. Then reproduce: run the named test (`first_nodeid`) with `-W default` and find the call site.

Finding (`noise`, key `noise:HowToGalaxy:SyntaxWarning:autogalaxy.operate.lens_calc:invalid escape sequence '\s'`):
> [noise] SyntaxWarning from autogalaxy.operate.lens_calc (HowToGalaxy, first-party, 4 records): invalid escape sequence '\s'

**Action.** Fix the call site that emits it (or the deprecated call it warns about), so the warning or log line no longer fires; where it cannot be fixed here (a third-party library's own warning), add one narrow `filterwarnings` entry matching this message and module, with a written reason beside it. Never silence a whole category or module, and never drop a test to quiet it.

**Owning library.** The call site is in `PyAutoGalaxy` (`autogalaxy.operate.lens_calc`), not in `HowToGalaxy`, whose tests only observe it: the fix lands in `PyAutoGalaxy`. `HowToGalaxy`'s next `main` run is still the witness.

Evidence:
```json
{
 "action": "fix the call site that emits it (or the deprecated call it warns about), so the warning or log line no longer fires; where it cannot be fixed here (a third-party library's own warning), add one narrow `filterwarnings` entry matching this message and module, with a written reason beside it. Never silence a whole category or module, and never drop a test to quiet it",
 "count": 4,
 "first_nodeid": "scripts/simulators/cluster.py",
 "kind": "warning",
 "legs": {
  "smoke/3.12": 2,
  "smoke/3.13": 2
 },
 "module": "autogalaxy.operate.lens_calc",
 "msg": "invalid escape sequence '\\s'",
 "observed_at": "2026-12-18T09:13:25+00:00",
 "origin": "first_party",
 "path_repo": "PyAutoGalaxy",
 "run_urls": [
  "https://github.com/PyAutoLabs/HowToGalaxy/actions/runs/48112179216"
 ],
 "warncls": "SyntaxWarning"
}
```

Paths: `PyAutoGalaxy/autogalaxy/operate/lens_calc.py`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: noise:HowToGalaxy:SyntaxWarning:autogalaxy.operate.lens_calc:invalid escape sequence '\s' -->
<!-- filed 2026-12-18 by the maintenance writer (PyAutoBrain#733) -->
