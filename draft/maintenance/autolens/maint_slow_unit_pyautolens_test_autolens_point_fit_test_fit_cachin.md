# Maintenance: [over budget] 1 unit test in `test_autolens/point/fit/test_fit_caching.py` (PyAutoLens; sl

Type: maintenance
Target: autolens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-10
Consequence: judge
Witness: the key is gone from a fresh Heart board read: post-merge CI runs have every row back under 0.8 × its budget (`performance.over_budget`) and Heart flags none slowed
Review-minutes: 9
Lane: local-dev
Unattended: ready
Verified: 2026-12-17 c37dfdf7 (PyAutoLens)
Source-key: slow:unit:PyAutoLens:test_autolens/point/fit/test_fit_caching.py

**Re-check first.** Filed from the `timing` source (published board, 0.6 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources timing`): if the key is gone (Heart has it back under 0.8 × its budget and no longer flags it slowed), close this draft as already fixed and stop. Then confirm where the time goes on CI runs (Heart's `run_url` rows), never on one laptop run, before changing anything.

Finding (`timing`, key `slow:unit:PyAutoLens:test_autolens/point/fit/test_fit_caching.py`):
> [over budget] 1 unit test in `test_autolens/point/fit/test_fit_caching.py` (PyAutoLens; slowest 66.1 s vs 5 s budget) on py 3.12, 3.13

**Action.** Speed up the target: it is over Heart's absolute budget, which may be slow-but-stable rather than a regression. Find where the time goes (CI's own durations first) and cut the cost without dropping coverage or changing results. Speed evidence is CI: the PR head's run time against Heart's baseline for the same row. Laptop wall-clock is advisory only (on 2026-11-28 laptop scripts hit 300 s timeouts at load 33–36, #707). Put one line in the PR body: `Before → after: <before> → <after> (<CI run URL>)`. Never raise a budget here; an exemption is a Heart change with a reason. A gate speed-up edits a workflow file and is always `judge`.

Evidence:
```json
{
 "action": "speed up the target: it is over Heart's absolute budget, which may be slow-but-stable rather than a regression. Find where the time goes (CI's own durations first) and cut the cost without dropping coverage or changing results. Speed evidence is CI: the PR head's run time against Heart's baseline for the same row. Laptop wall-clock is advisory only (on 2026-11-28 laptop scripts hit 300 s timeouts at load 33\u201336, #707). Put one line in the PR body: `Before \u2192 after: <before> \u2192 <after> (<CI run URL>)`. Never raise a budget here; an exemption is a Heart change with a reason. A gate speed-up edits a workflow file and is always `judge`",
 "budget_s": 5.0,
 "carried": false,
 "folded": [],
 "kind": "unit",
 "legs": [
  "3.12",
  "3.13"
 ],
 "measured_s": 66.147,
 "name": "test_autolens/point/fit/test_fit_caching.py",
 "regressed": [],
 "rows": [
  {
   "absent_reads": 0,
   "budget_s": 5.0,
   "carried": false,
   "id": "unit:PyAutoLens:test_autolens/point/fit/test_fit_caching.py::test__jax_batched_parity_and_no_memo_crosses_a_trace:3.12",
   "last_measured_at": "2026-12-08T16:24:39Z",
   "legs": [
    "3.12",
    "3.13"
   ],
   "measured_s": 66.147,
   "name": "test_autolens/point/fit/test_fit_caching.py::test__jax_batched_parity_and_no_memo_crosses_a_trace",
   "python": "3.12",
   "run_url": "https://github.com/PyAutoLabs/PyAutoLens/actions/runs/48103303532",
   "since": "2026-12-06"
  }
 ],
 "run_url": "https://github.com/PyAutoLabs/PyAutoLens/actions/runs/48103303532",
 "status": "yellow",
 "tests": 1,
 "why": [
  "over budget"
 ]
}
```

Paths: `test_autolens/point/fit/test_fit_caching.py`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: slow:unit:PyAutoLens:test_autolens/point/fit/test_fit_caching.py -->
<!-- filed 2026-12-10 by the maintenance writer (PyAutoBrain#733) -->
