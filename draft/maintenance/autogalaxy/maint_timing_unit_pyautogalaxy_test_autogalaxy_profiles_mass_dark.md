# Maintenance: [warn] slowed unit test PyAutoGalaxy: test_autogalaxy/profiles/mass/dark/test_m200.py::tes

Type: maintenance
Target: autogalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-21
Consequence: judge
Witness: post-merge runs on main are below Heart's flagged threshold: the row is no longer warn/slowed/red on a fresh Heart board read
Review-minutes: 9
Lane: local-dev
Unattended: ready
Verified: 2026-12-21 d8ec5306 (PyAutoGalaxy)
Source-key: timing:unit:PyAutoGalaxy:test_autogalaxy/profiles/mass/dark/test_m200.py::test__gradients_match_finite_differences

**Re-check first.** Filed from the `timing` source (published board, 3.0 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources timing`): if the key is no longer flagged (warn, slowed or red), close this draft as already back under its threshold and stop. Then confirm the slowdown is real (compare several post-merge runs, not one) before changing anything.

Finding (`timing`, key `timing:unit:PyAutoGalaxy:test_autogalaxy/profiles/mass/dark/test_m200.py::test__gradients_match_finite_differences`):
> [warn] slowed unit test PyAutoGalaxy: test_autogalaxy/profiles/mass/dark/test_m200.py::test__gradients_match_finite_differences: 10.477s vs 2.324s baseline (x2.19)

**Action.** Investigate whether the slowdown is real (runner noise, a cache miss, a new or larger input) before changing anything; then speed it up, or re-baseline it when the new time is the right one. Nothing is failing: this is never "fix the failing test". Speed evidence is CI: the PR head's run time against Heart's baseline for the same row. Laptop wall-clock is advisory only (on 2026-11-28 laptop scripts hit 300 s timeouts at load 33–36, #707). Put one line in the PR body: `Before → after: <before> → <after> (<CI run URL>)`.

Evidence:
```json
{
 "action": "investigate whether the slowdown is real (runner noise, a cache miss, a new or larger input) before changing anything; then speed it up, or re-baseline it when the new time is the right one. Nothing is failing: this is never \"fix the failing test\". Speed evidence is CI: the PR head's run time against Heart's baseline for the same row. Laptop wall-clock is advisory only (on 2026-11-28 laptop scripts hit 300 s timeouts at load 33\u201336, #707). Put one line in the PR body: `Before \u2192 after: <before> \u2192 <after> (<CI run URL>)`",
 "kind": "unit",
 "name": "test_autogalaxy/profiles/mass/dark/test_m200.py::test__gradients_match_finite_differences",
 "rows": [
  {
   "at": "2026-12-19T10:20:43Z",
   "budget": {
    "budget_s": 5.0,
    "last_measured_at": "2026-12-19T10:20:43Z",
    "leave_s": 4.0,
    "measured_s": 2.587,
    "since": "2026-12-18",
    "state": "within"
   },
   "delta_s": 2.8,
   "from": "performance",
   "id": "unit:PyAutoGalaxy:test_autogalaxy/profiles/mass/dark/test_m200.py::test__gradients_match_finite_differences:3.12",
   "nodeid": "test_autogalaxy/profiles/mass/dark/test_m200.py::test__gradients_match_finite_differences",
   "normalized_seconds": 5.096050500920057,
   "prev_run_id": 50473670120,
   "prev_s": 2.324,
   "prompt": "/hygiene perf: PyAutoGalaxy test_autogalaxy/profiles/mass/dark/test_m200.py::test__gradients_match_finite_differences: 10.48s raw, 5.10s normalized vs 2.32s median (7 samples; runner factor 2.056); https://github.com/PyAutoLabs/PyAutoGalaxy/actions/runs/50473795278",
   "python": "3.12",
   "ratio": 2.19,
   "repo": "PyAutoGalaxy",
   "run_id": 50473795278,
   "run_speed_factor": 2.0559058427910886,
   "run_url": "https://github.com/PyAutoLabs/PyAutoGalaxy/actions/runs/50473795278",
   "samples": 7,
   "seconds": 10.477,
   "state": "warn"
  },
  {
   "at": "2026-12-19T10:20:41Z",
   "budget": {
    "budget_s": 5.0,
    "last_measured_at": "2026-12-19T10:20:41Z",
    "leave_s": 4.0,
    "measured_s": 2.258,
    "since": "2026-12-19",
    "state": "within"
   },
   "delta_s": 5.1,
   "from": "performance",
   "id": "unit:PyAutoGalaxy:test_autogalaxy/profiles/mass/dark/test_m200.py::test__gradients_match_finite_differences:3.13",
   "nodeid": "test_autogalaxy/profiles/mass/dark/test_m200.py::test__gradients_match_finite_differences",
   "normalized_seconds": 7.296050309443002,
   "prev_run_id": 50473670120,
   "prev_s": 2.217,
   "prompt": "/hygiene perf: PyAutoGalaxy test_autogalaxy/profiles/mass/dark/test_m200.py::test__gradients_match_finite_differences: 9.55s raw, 7.30s normalized vs 2.22s median (6 samples; runner factor 1.309); https://github.com/PyAutoLabs/PyAutoGalaxy/actions/runs/50473795278",
   "python": "3.13",
   "ratio": 3.29,
   "repo": "PyAutoGalaxy",
   "run_id": 50473795278,
   "run_speed_factor": 1.3085161964472312,
   "run_url": "https://github.com/PyAutoLabs/PyAutoGalaxy/actions/runs/50473795278",
   "samples": 6,
   "seconds": 9.547,
   "state": "warn"
  },
 
```

Paths: `test_autogalaxy/profiles/mass/dark/test_m200.py`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: timing:unit:PyAutoGalaxy:test_autogalaxy/profiles/mass/dark/test_m200.py::test__gradients_match_finite_differences -->
<!-- filed 2026-12-21 by the maintenance writer (PyAutoBrain#733) -->
