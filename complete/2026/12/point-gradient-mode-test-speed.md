- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/943
Cut the compile and fit-output cost of the point gradient-mode tests
(`test_autolens/point/model/test_analysis_point_gradient_mode.py`, over its 5 s unit budget).

Test-only: no library change, no budget change, fixture and tolerances unchanged.
- `Fitness.grad` is compiled and checked on the source-plane fit only (it is
  `grad_from(self.call, <declared mode>)`, independent of the fit class); the image-plane fits keep their
  forward-against-reverse check through `value_and_grad_from`.
- The multi_start subprocess runs with `PYAUTO_SKIP_VISUALIZATION`, `PYAUTO_SKIP_FIT_OUTPUT` and
  `PYAUTO_SKIP_LATENTS` (subprocess env only); same MODE / BEST / LOG_LIKELIHOOD lines, 20.2 s to 9.6 s on
  the laptop (advisory).

Independent review agreed no code path is removed. CI green. Merged by the human's /prm, 2026-12-18.

- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/942
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/943

## Original prompt

# Maintenance: [over budget] 4 unit tests in `test_autolens/point/model/test_analysis_point_gradient_mode

Type: maintenance
Target: autolens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-03
Consequence: judge
Witness: the key is gone from a fresh Heart board read: post-merge CI runs have every row back under 0.8 × its budget (`performance.over_budget`) and Heart flags none slowed
Review-minutes: 9
Lane: local-dev
Unattended: ready
Verified: 2026-12-18 d393d93e (PyAutoLens)
Source-key: slow:unit:PyAutoLens:test_autolens/point/model/test_analysis_point_gradient_mode.py

**Re-check first.** Filed from the `timing` source (published board, 2.1 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources timing`): if the key is gone (Heart has it back under 0.8 × its budget and no longer flags it slowed), close this draft as already fixed and stop. Then confirm where the time goes on CI runs (Heart's `run_url` rows), never on one laptop run, before changing anything.

Finding (`timing`, key `slow:unit:PyAutoLens:test_autolens/point/model/test_analysis_point_gradient_mode.py`):
> [over budget] 4 unit tests in `test_autolens/point/model/test_analysis_point_gradient_mode.py` (PyAutoLens; slowest 36.1 s vs 5 s budget) on py 3.12, 3.13

**Action.** Speed up the target: it is over Heart's absolute budget, which may be slow-but-stable rather than a regression. Find where the time goes (CI's own durations first) and cut the cost without dropping coverage or changing results. Speed evidence is CI: the PR head's run time against Heart's baseline for the same row. Laptop wall-clock is advisory only (on 2026-11-28 laptop scripts hit 300 s timeouts at load 33–36, #707). Put one line in the PR body: `Before → after: <before> → <after> (<CI run URL>)`. Never raise a budget here; an exemption is a Heart change with a reason. A gate speed-up edits a workflow file and is always `judge`.

Evidence:
```json
{
 "action": "speed up the target: it is over Heart's absolute budget, which may be slow-but-stable rather than a regression. Find where the time goes (CI's own durations first) and cut the cost without dropping coverage or changing results. Speed evidence is CI: the PR head's run time against Heart's baseline for the same row. Laptop wall-clock is advisory only (on 2026-11-28 laptop scripts hit 300 s timeouts at load 33\u201336, #707). Put one line in the PR body: `Before \u2192 after: <before> \u2192 <after> (<CI run URL>)`. Never raise a budget here; an exemption is a Heart change with a reason. A gate speed-up edits a workflow file and is always `judge`",
 "budget_s": 5.0,
 "carried": false,
 "folded": [
  "timing:unit:PyAutoLens:test_autolens/point/model/test_analysis_point_gradient_mode.py::test__forward_gradient_matches_reverse_through_fitness[FitPositionsImagePairAllSolved]",
  "timing:unit:PyAutoLens:test_autolens/point/model/test_analysis_point_gradient_mode.py::test__forward_gradient_matches_reverse_through_fitness[FitPositionsImagePairAll]"
 ],
 "kind": "unit",
 "legs": [
  "3.12",
  "3.13"
 ],
 "measured_s": 36.149,
 "name": "test_autolens/point/model/test_analysis_point_gradient_mode.py",
 "regressed": [
  {
   "at": "2026-11-29T11:25:12Z",
   "budget": {
    "budget_s": 5.0,
    "last_measured_at": "2026-11-29T11:25:12Z",
    "leave_s": 4.0,
    "measured_s": 19.284,
    "since": "2026-11-29",
    "state": "over_budget"
   },
   "delta_s": 20.1,
   "from": "performance",
   "id": "unit:PyAutoLens:test_autolens/point/model/test_analysis_point_gradient_mode.py::test__forward_gradient_matches_reverse_through_fitness[FitPositionsImagePairAllSolved]:3.13",
   "key": "timing:unit:PyAutoLens:test_autolens/point/model/test_analysis_point_gradient_mode.py::test__forward_gradient_matches_reverse_through_fitness[FitPositionsImagePairAllSolved]",
   "nodeid": "test_autolens/point/model/test_analysis_point_gradient_mode.py::test__forward_gradient_matches_reverse_through_fitness[FitPositionsImagePairAllSolved]",
   "normalized_seconds": 39.34539745835441,
   "prev_run_id": 46251146760,
   "prev_s": 19.238,
   "prompt": "/hygiene perf: PyAutoLens test_autolens/point/model/test_analysis_point_gradient_mode.py::test__forward_gradient_matches_reverse_through_fitness[FitPositionsImagePairAllSolved]: 30.98s raw, 39.35s normalized vs 19.24s median (7 samples; runner factor 0.787); https://github.com/PyAutoLabs/PyAutoLens/actions/runs/46256610941",
   "python": "3.13",
   "ratio": 2.05,
   "repo": "PyAutoLens",
   "run_id": 46256610941,
   "run_speed_factor": 0.7874872793646417,
   "run_url": "https://github.com/PyAutoLabs/PyAutoLens/actions/runs/46256610941",
   "samples": 7,
   "seconds": 30.984,
   "state": "warn"
  },
  {
   "at": "2026-11-29T11:25:12Z",
   "budget": {
    "budget_s": 5.0,
    "last_measured_at": "2026-11-29T11:25:12Z",
    "leave_s": 4.0,
    "measured_s": 15.424,
    "since": "2026-11-29",
    "state": "over_budget"
   },
   "delt
```

Paths: `test_autolens/point/model/test_analysis_point_gradient_mode.py`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: slow:unit:PyAutoLens:test_autolens/point/model/test_analysis_point_gradient_mode.py -->
<!-- filed 2026-12-03 by the maintenance writer (PyAutoBrain#733) -->
