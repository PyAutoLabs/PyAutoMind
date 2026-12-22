# Enforce limits and run on small machines

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: large
Epic: adaptation-pulse-insight
Phase: 11
Witness: a run over its limit is stopped and recorded; no RAL, SSH or GPU call is attempted where it is unavailable; an experiment that cannot run is kept with a reason and a resume link

Phase 11 of [Adaptation](adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

**Human decision first:** mobile work was paused on 2026-12-20. This phase reopens it.

- Detect what is available when selecting, starting and resuming: RAL, GPU, JAX, numba, memory, cores and datasets. Never infer it from the client's name.
- Enforce wall time, memory, threads and evaluations in code. Today the 30-minute limit is only written in the worker prompt.
- Default to one worker with limited threads.
- `propose`, `rule`, `resume` and `withdraw` use `gh pr`, which cloud sessions refused on 2026-12-20. They need the REST route.
- A cloud session cannot be started by the laptop's watcher; decide whether one session may act as both. See `cloud_worker_bundle_and_profile.md` and `shift_watcher_in_the_cloud.md`.
- Never use mobile timings as reference speeds.
- Test with missing JAX, missing datasets, an oversized task and a timeout. Trap any remote call.

**Order:** after phases 4 and 10.
