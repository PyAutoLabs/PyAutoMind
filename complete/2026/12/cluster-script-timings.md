# Cluster script timings in autolens_profiling and Pulse (cluster usability 4c)

- Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/553
- PRs:
  - https://github.com/PyAutoLabs/PyAutoPulse/pull/106 (merged 2026-12-11, `dd01b80f7`): the `script_stages` reader and the board's Script timings section
  - https://github.com/PyAutoLabs/autolens_profiling/pull/554 (merged 2026-12-11, `5898b423f`): harness, catalogue records, ledger, laptop and RAL CPU rows
- Epic: cluster-usability, phase 4c

## What shipped

- Pulse `profiling-summary@3` has an additive `script_stages` measurement: one run of a workspace script, stage by stage, cold or cached. `run` joins the one-current key. The board shows these records in a separate Script timings section, never as likelihood cost.
- autolens_profiling `scripts/misc/cluster_scripts/time_cluster_scripts.py` times `scripts/cluster/simulator.py` (Simple) and `start_here.py` (Pandora) unmodified. Results are in `results/misc/cluster_scripts/<simple|pandora>/jax_cpu_na_fp64/<host_class>/script_stages.json`, and the ledger is `wiki/campaigns/cluster/scripts/cluster_scripts.md`.
- RAL submit: `hpc/batch_cpu/submit_cluster_scripts_ral_cpu_fp64` (`ral` partition). It defaults to the workspace clone beside the repo, so `hpc/sync submit` works.

## Results (current rows: RAL CPU, job 422050, 12 CPUs, AMD EPYC 7763)

- Simulator: 43.1 s cold, 38.4 s cached. Laptop: 55.1 and 52.9 s, now superseded.
- Pandora tutorial, cached: the fit takes 1004.9 s (sampling converged at 419 s), and the result figures are stopped at the 1800 s cap.
- `LensCalc.hessian_from` is called 75 times for 1191 s in that run, about 16 s a call. Visualization during and after the fit, not sampling, is the main remaining cost.

## Notes

- The shared RAL install was pulled to the library mains on 2026-12-11, with the human's OK, while other campaigns were running.
- The RAL p4c checkouts (`/mnt/ral/jnightin/profiling/autolens_profiling_p4c`, `autolens_workspace_cluster_scripts`) remain on RAL for reruns.
- Follow-ups, not yet filed:
  - the visualization-Hessian fix;
  - pointing the developer harness README (`autolens_workspace_developer/cluster_tutorial_timing/`) at the new home. That repo is claimed by pyautolens-ii-case-studies.

## Original prompt

# Track the cluster tutorial and simulator run times in autolens_profiling and Pulse

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
- PyAutoPulse
- autolens_workspace_developer
Themes:
- cluster
- profiling
Difficulty: medium
Autonomy: supervised
Priority: medium
Status: active
Consequence: judge
Witness: autolens_profiling has a cluster-scripts entry with per-stage seconds for `simulator.py` and `start_here.py`, published through the `profiling-summary` contract; Pulse ingests it and the board shows it; the developer harness README points at it
Review-minutes: 20
Unattended: no
Lane: local-dev
Epic: cluster-usability
Phase: 4c
Filed: 2026-12-11
Issued: 2026-12-11
Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/553

## Why

Ledger: `draft/feature/autolens/cluster_usability.md`, item 4. The author decided on 2026-11-26 that once the slow paths were fixed, the run times would move into autolens_profiling: "with fast run times once sorted then in autolens_profiling".

Phase 4a timed both scripts stage by stage (autolens_workspace_developer#149, harness `cluster_tutorial_timing/`). Phase 4b made critical-curve figures compute one Hessian instead of 11 (PyAutoGalaxy#843, PyAutoLens#917). One Pandora `subplot_tracer` went from 2183 s to 264 s, the simulator from 232 s to 71 s, and the cold tutorial fit now finishes in 1351 s. Phase 4b was split out of this step to keep it bounded.

## What to do

1. Plan first (start_dev). This phase starts after PyAutoGalaxy#843 and PyAutoLens#917 merge, so the entry times released code.
2. Add a cluster-scripts entry to autolens_profiling in its results format. Record the per-stage seconds for `simulator.py` (setup, first JAX compile, warm solve median, imaging, figures, file output) and `start_here.py` (download, load, first figure, ModelPlotter, fit split into compile, sampling and in-fit visualization, result figures). Also record the dataset, backend, FP precision, hardware and commits. Reuse or move the 4a harness rather than writing a second one.
3. Publish it through the versioned `profiling-summary` contract so PyAutoPulse ingests it, and check that it shows on the Pulse board.
4. Point the developer harness README at the tracked entry, or retire the harness.
5. Report the remaining large costs as candidates for later phases:
   - the tutorial's closing result figures, extrapolated at about 28 min for seven figures;
   - in-fit visualization of about 700 s;
   - the JAX compile of 160 to 320 s, which is Python-side tracing of many small per-profile jitted functions (4b draft fix 4);
   - `ModelPlotter` at about 40 s (4b draft fix 5).

## Rules

- Plan first. No workspace script or library edits in this phase.
- No multi-hour laptop runs. RAL only with the human's OK.
- Merge and close stay human.
