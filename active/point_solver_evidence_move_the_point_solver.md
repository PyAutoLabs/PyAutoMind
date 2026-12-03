# Point solver evidence: move the point_solver_robust harness and results into autolens_profiling

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- cluster
- point-source
- profiling
Difficulty: large
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: from a clean autolens_profiling checkout, the moved harness loads all 18 test sets with source positions frozen to the committed truth files (it raises on any mismatch), and the committed certified configuration reproduces 0 images lost inside the field and 0 silent losses on the five tuning sets.
Review-minutes: 20
Unattended: never
Epic: cluster-pointsolver-speed
Related: `draft/research/autolens_profiling/cluster_point_solver_optimal_setup.md` (the research this evidence answers), autolens_workspace#704, PyAutoPulse `tasks/cluster_pointsolver_speed.md` (the entry that will cite this evidence)
Filed: 2026-11-30
Issued: 2026-12-03
Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/542
Lane: local-dev

## Why

The research project `Science/development/point_solver_robust` (2026-11-28 to 2026-11-30) found why the triangle `PointSolver` loses images on cluster lenses and prototyped a certified solver that does not. Its evidence sits in a folder on the maintainer's workstation that is not a git repository, so nothing can cite it at a commit. On 2026-11-30 the human decided that the evidence belongs in autolens_profiling, with the PyAutoPulse entry linking to it. This is on the path to the first milestone: robust cluster point-solver defaults for the PyAutoLens II paper. Multi-plane work comes after that milestone and is out of scope here.

## What to move

Source: `~/Science/Science/development/point_solver_robust/` (read its `AGENTS.md` and `wiki/project/state.md` first; state.md is the checked record).

1. The harness: the test-set builders (`scripts/cases.py`, `cases_targeted.py`, `cases_wild.py`), truth and loaders (`truth.py`, `truth_targeted.py`, with `freeze_sources`), scoring (`score_generic.py`), the runners and the three property tests (`test_bounds_jax.py`, `test_cut_jax.py`, `test_faint_jax.py`), and the timing script that times the library solver in the same block (`time_phase4.py`).
2. The truth: the oracle truth files for the 18 sets and the frozen source files for the wild sets.
3. The prototypes the harness scores: the NumPy certified solver (the uncapped reference), the JAX static-shape solver and the bounds module. They are research prototypes, not library code, and must be labelled so.
4. The record: the result summaries and tables (baseline, seed heuristics and their failed validation, certified NumPy, certified JAX phases 1 to 4), the two adversarial reviews plus the phase-4 review, and a campaign ledger note in `results/notes/` in the house format.

## Decide in the plan

- Where it lives in autolens_profiling. `scripts/cluster/image_plane/` already holds `_oracle.py`, which the harness imports; the harness should use that copy and not a duplicate.
- What is too large to commit. The per-problem JSON output is tens of megabytes; commit truth, sources, summaries and tables, and regenerate the rest.
- How the pinned library revisions are recorded (results before 2026-11-29 10:19 used PyAutoGalaxy 5a2968f7; phases 3 and 4 used bf4d9552).
- Whether the elliptical-profile bounds and the independent review, both in progress on 2026-11-30, land in the same PR or a follow-up. Move once: wait for both to report before starting.

## Then

Open the PyAutoPulse PR from the project's `wiki/project/pulse_writeup_draft.md` (Knowledge block, acceptance criteria for a point-solver speed-up, Measurement contract additions), with its Sources and script paths rewritten to the committed autolens_profiling paths at a pinned commit.

## Rules

No library, workspace or default is changed by this task. Do not run multi-hour jobs on the laptop; the Witness run is minutes. The port of the certified solver into PyAutoLens is a separate task, filed after this one.

<!-- formalised by the Intake (Conception) Agent on 2026-11-30 from file:/tmp/claude-1000/-home-jammy-Science/92737f1c-41b6-49d7-a10d-19a764e6c977/scratchpad/intake/evidence.md -->
