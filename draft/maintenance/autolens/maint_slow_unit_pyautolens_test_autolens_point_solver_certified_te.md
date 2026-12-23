# Maintenance: [over budget] 2 unit tests in `test_autolens/point/solver/certified/test_refusal.py` (PyAu

Type: maintenance
Target: autolens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-23
Consequence: judge
Witness: the key is gone from a fresh Heart board read: post-merge CI runs have every row back under 0.8 × its budget (`performance.over_budget`) and Heart flags none slowed
Review-minutes: 9
Lane: local-dev
Unattended: ready
Source-key: slow:unit:PyAutoLens:test_autolens/point/solver/certified/test_refusal.py

**Re-check first.** Filed from the `timing` source (published board, 0.4 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources timing`): if the key is gone (Heart has it back under 0.8 × its budget and no longer flags it slowed), close this draft as already fixed and stop. Then confirm where the time goes on CI runs (Heart's `run_url` rows), never on one laptop run, before changing anything.

Finding (`timing`, key `slow:unit:PyAutoLens:test_autolens/point/solver/certified/test_refusal.py`):
> [over budget] 2 unit tests in `test_autolens/point/solver/certified/test_refusal.py` (PyAutoLens; slowest 20.5 s vs 5 s budget) on py 3.12, 3.13

**Action.** Speed up the target: it is over Heart's absolute budget, which may be slow-but-stable rather than a regression. Find where the time goes (CI's own durations first) and cut the cost without dropping coverage or changing results. Speed evidence is CI: the PR head's run time against Heart's baseline for the same row. Laptop wall-clock is advisory only (on 2026-11-28 laptop scripts hit 300 s timeouts at load 33–36, #707). Put one line in the PR body: `Before → after: <before> → <after> (<CI run URL>)`. Never raise a budget here; an exemption is a Heart change with a reason. A gate speed-up edits a workflow file and is always `judge`.

Evidence:
```json
{
 "action": "speed up the target: it is over Heart's absolute budget, which may be slow-but-stable rather than a regression. Find where the time goes (CI's own durations first) and cut the cost without dropping coverage or changing results. Speed evidence is CI: the PR head's run time against Heart's baseline for the same row. Laptop wall-clock is advisory only (on 2026-11-28 laptop scripts hit 300 s timeouts at load 33\u201336, #707). Put one line in the PR body: `Before \u2192 after: <before> \u2192 <after> (<CI run URL>)`. Never raise a budget here; an exemption is a Heart change with a reason. A gate speed-up edits a workflow file and is always `judge`",
 "budget_s": 5.0,
 "carried": false,
 "folded": [
  "timing:unit:PyAutoLens:test_autolens/point/solver/certified/test_refusal.py::test__traced_domain_rule_under_jit[valid]"
 ],
 "kind": "unit",
 "legs": [
  "3.12",
  "3.13"
 ],
 "measured_s": 20.51,
 "name": "test_autolens/point/solver/certified/test_refusal.py",
 "regressed": [
  {
   "at": "2026-12-23T10:04:00Z",
   "budget": {
    "budget_s": 5.0,
    "last_measured_at": "2026-12-23T10:04:00Z",
    "leave_s": 4.0,
    "measured_s": 10.325,
    "since": "2026-12-04",
    "state": "over_budget"
   },
   "delta_s": 18.1,
   "from": "performance",
   "id": "unit:PyAutoLens:test_autolens/point/solver/certified/test_refusal.py::test__traced_domain_rule_under_jit[valid]:3.13",
   "key": "timing:unit:PyAutoLens:test_autolens/point/solver/certified/test_refusal.py::test__traced_domain_rule_under_jit[valid]",
   "nodeid": "test_autolens/point/solver/certified/test_refusal.py::test__traced_domain_rule_under_jit[valid]",
   "normalized_seconds": 23.87869509202454,
   "prev_run_id": 51179918129,
   "prev_s": 5.773,
   "prompt": "/hygiene perf: PyAutoLens test_autolens/point/solver/certified/test_refusal.py::test__traced_domain_rule_under_jit[valid]: 25.27s raw, 23.88s normalized vs 5.77s median (7 samples; runner factor 1.058); https://github.com/PyAutoLabs/PyAutoLens/actions/runs/51301852073",
   "python": "3.13",
   "ratio": 4.14,
   "repo": "PyAutoLens",
   "run_id": 51301852073,
   "run_speed_factor": 1.0580980201233365,
   "run_url": "https://github.com/PyAutoLabs/PyAutoLens/actions/runs/51301852073",
   "samples": 7,
   "seconds": 25.266,
   "state": "warn"
  },
  {
   "at": "2026-12-23T10:04:00Z",
   "budget": {
    "budget_s": 5.0,
    "last_measured_at": "2026-12-23T10:04:00Z",
    "leave_s": 4.0,
    "measured_s": 10.325,
    "since": "2026-12-04",
    "state": "over_budget"
   },
   "delta_s": 18.1,
   "from": "performance",
   "id": "unit:PyAutoLens:test_autolens/point/solver/certified/test_refusal.py::test__traced_domain_rule_under_jit[valid]:3.13",
   "key": "timing:unit:PyAutoLens:test_autolens/point/solver/certified/test_refusal.py::test__traced_domain_rule_under_jit[valid]",
   "nodeid": "test_autolens/point/solver/certified/test_refusal.py::test__traced_domain_rule_under_jit[valid]",
   "normalized_seconds": 23.87869509202454,
   "pr
```

Paths: `test_autolens/point/solver/certified/test_refusal.py`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: slow:unit:PyAutoLens:test_autolens/point/solver/certified/test_refusal.py -->
<!-- filed 2026-12-23 by the maintenance writer (PyAutoBrain#733) -->
