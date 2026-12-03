Shift 2026-12-03-pm maintenance task: `test_conformance_backend.py::test_backend_runs_in_reduced_test_mode[BlackJAXNUTS]` was over Heart's 5 s unit budget (7.89 s py3.13, 6.78 s py3.12). The time was eager post-fit BlackJAX diagnostics, not sampling.

## What shipped
- **PyAutoFit#1821** (merged 2026-12-03 by human /prm): the diagnostics (`effective_sample_size`, `ess_bulk`, `ess_tail`, `rhat`) run under `jax.jit`, cached per estimator set (`_jitted_estimators`), so each shape compiles once per process. Sampler, test and budget unchanged. Laptop 18.07 s → 7.45 s (advisory).

## Witness (pending)
Post-merge CI unit timings back under 0.8 × budget on Heart's board.

## Original prompt

# Maintenance: [over budget] 1 unit test in `test_autofit/non_linear/search/test_conformance_backend.py` 

Type: maintenance
Target: autofit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-30
Consequence: judge
Witness: the key is gone from a fresh Heart board read: post-merge CI runs have every row back under 0.8 × its budget (`performance.over_budget`) and Heart flags none slowed
Review-minutes: 9
Lane: local-dev
Unattended: ready
Verified: 2026-12-03 edc49e8c (PyAutoFit)
Source-key: slow:unit:PyAutoFit:test_autofit/non_linear/search/test_conformance_backend.py

**Re-check first.** Filed from the `timing` source (published board, 0.8 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources timing`): if the key is gone (Heart has it back under 0.8 × its budget and no longer flags it slowed), close this draft as already fixed and stop. Then confirm where the time goes on CI runs (Heart's `run_url` rows), never on one laptop run, before changing anything.

Finding (`timing`, key `slow:unit:PyAutoFit:test_autofit/non_linear/search/test_conformance_backend.py`):
> [over budget] 1 unit test in `test_autofit/non_linear/search/test_conformance_backend.py` (PyAutoFit; slowest 7.89 s vs 5 s budget) on py 3.12, 3.13

**Action.** Speed up the target: it is over Heart's absolute budget, which may be slow-but-stable rather than a regression. Find where the time goes (CI's own durations first) and cut the cost without dropping coverage or changing results. Speed evidence is CI: the PR head's run time against Heart's baseline for the same row. Laptop wall-clock is advisory only (on 2026-11-28 laptop scripts hit 300 s timeouts at load 33–36, #707). Put one line in the PR body: `Before → after: <before> → <after> (<CI run URL>)`. Never raise a budget here; an exemption is a Heart change with a reason. A gate speed-up edits a workflow file and is always `judge`.

Evidence:
```json
{
 "action": "speed up the target: it is over Heart's absolute budget, which may be slow-but-stable rather than a regression. Find where the time goes (CI's own durations first) and cut the cost without dropping coverage or changing results. Speed evidence is CI: the PR head's run time against Heart's baseline for the same row. Laptop wall-clock is advisory only (on 2026-11-28 laptop scripts hit 300 s timeouts at load 33\u201336, #707). Put one line in the PR body: `Before \u2192 after: <before> \u2192 <after> (<CI run URL>)`. Never raise a budget here; an exemption is a Heart change with a reason. A gate speed-up edits a workflow file and is always `judge`",
 "budget_s": 5.0,
 "carried": false,
 "folded": [
  "timing:unit:PyAutoFit:test_autofit/non_linear/search/test_conformance_backend.py::test_backend_runs_in_reduced_test_mode[NSS]"
 ],
 "kind": "unit",
 "legs": [
  "3.12",
  "3.13"
 ],
 "measured_s": 7.894,
 "name": "test_autofit/non_linear/search/test_conformance_backend.py",
 "regressed": [
  {
   "at": "2026-11-27T11:08:17Z",
   "budget": {
    "budget_s": 5.0,
    "last_measured_at": "2026-11-27T11:08:17Z",
    "leave_s": 4.0,
    "measured_s": 3.582,
    "since": "2026-11-29",
    "state": "within"
   },
   "delta_s": 7.1,
   "from": "performance",
   "id": "unit:PyAutoFit:test_autofit/non_linear/search/test_conformance_backend.py::test_backend_runs_in_reduced_test_mode[NSS]:3.13",
   "key": "timing:unit:PyAutoFit:test_autofit/non_linear/search/test_conformance_backend.py::test_backend_runs_in_reduced_test_mode[NSS]",
   "nodeid": "test_autofit/non_linear/search/test_conformance_backend.py::test_backend_runs_in_reduced_test_mode[NSS]",
   "normalized_seconds": 10.643973301318413,
   "prev_run_id": 45897366063,
   "prev_s": 3.542,
   "prompt": "/hygiene perf: PyAutoFit test_autofit/non_linear/search/test_conformance_backend.py::test_backend_runs_in_reduced_test_mode[NSS]: 7.55s raw, 10.64s normalized vs 3.54s median (7 samples; runner factor 0.709); https://github.com/PyAutoLabs/PyAutoFit/actions/runs/45986378559",
   "python": "3.13",
   "ratio": 3.01,
   "repo": "PyAutoFit",
   "run_id": 45986378559,
   "run_speed_factor": 0.7094155336771371,
   "run_url": "https://github.com/PyAutoLabs/PyAutoFit/actions/runs/45986378559",
   "samples": 7,
   "seconds": 7.551,
   "state": "warn"
  },
  {
   "at": "2026-11-27T11:08:17Z",
   "budget": {
    "budget_s": 5.0,
    "last_measured_at": "2026-11-27T11:08:17Z",
    "leave_s": 4.0,
    "measured_s": 3.582,
    "since": "2026-11-29",
    "state": "within"
   },
   "delta_s": 7.1,
   "from": "performance",
   "id": "unit:PyAutoFit:test_autofit/non_linear/search/test_conformance_backend.py::test_backend_runs_in_reduced_test_mode[NSS]:3.13",
   "key": "timing:unit:PyAutoFit:test_autofit/non_linear/search/test_conformance_backend.py::test_backend_runs_in_reduced_test_mode[NSS]",
   "nodeid": "test_autofit/non_linear/search/test_conformance_backend.py::test_backend_runs_in_reduced_test_mode[NSS]",
   "
```

Paths: `test_autofit/non_linear/search/test_conformance_backend.py`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: slow:unit:PyAutoFit:test_autofit/non_linear/search/test_conformance_backend.py -->
<!-- filed 2026-11-30 by the maintenance writer (PyAutoBrain#733) -->
