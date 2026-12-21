## hpc-keep-temp-off-home-phase-b
- issue: https://github.com/PyAutoLabs/autofit_profiling/issues/44
- completed: 2026-12-21
- workspace-pr: https://github.com/PyAutoLabs/autofit_profiling/pull/45 (merged a6b2159925)
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/563 (merged 6bbdc68, shift close-out)
- workspace-pr: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/pull/156 (merged b4109fdc2e)
- approved: shift brief 2026-12-21-pm; merged by human /prm ("Merge all green", "Fix and merge #45": PR #45 body fixed to close #44 before merge) 2026-12-21
- heart: Heart RED (release validation FAILED, stage integrate) acknowledged at launch
- summary: Phase B of hpc-keep-off-home: the fill-if-unset TMPDIR line (same text as phase A, complete/2026/11/hpc-keep-off-home.md) beside the PYAUTO_HPC_CACHE block in activate.sh of autofit_profiling, autolens_profiling and euclid_strong_lens_modeling_pipeline. Tests 33 passed; targeted smoke PASS; review CLEAN; witness pass 3 repos x 4 TMPDIR cases; CI GREEN. The fourth repo, autolens_assistant, already carried the block on main (fd2c177), so the full phase-B scope is covered.

## Original prompt

# Phase B: send HPC temp files to the shared disk (TMPDIR) in the four remaining activate.sh

Type: maintenance
Target: workspaces
Repos:
- autofit_profiling
- autolens_assistant
- autolens_profiling
- euclid_strong_lens_modeling_pipeline
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: glance
Witness: each repo's activate.sh HPC branch replaces an unset OR Slurm-default (`/tmp`) TMPDIR with `$(dirname "$PYAUTO_HPC_CACHE")/tmp` (mkdir'd), with text identical to phase A; a preset TMPDIR wins (checked by sourcing under env -i with a fake PYAUTO_HPC_BASE).
Review-minutes: 3
Lane: ral
Filed: 2026-11-12

Phase A shipped 2026-11-12 (record `complete/2026/11/hpc-keep-off-home.md`, PyAutoFit#1767):
PyAutoFit campaign `cache_root:` plus TMPDIR in five workspace activate.sh files. These four repos
were claimed by other tasks at the time (nautilus-spawn-training-pool,
results-library-p5a-assistant, gradient-correctness-sweep, sky-orientation-p2).

Update 2026-11-12: the assistant claim is released by
`complete/2026/11/results-library-p5a-assistant.md` (autolens_assistant#177 merged).
The other claims must still be checked before implementation.

Copy the five-line TMPDIR block from autofit_assistant/activate.sh (directly after the
`ASTROPY_CACHE_DIR` export) into each repo's PYAUTO_HPC_CACHE block. Why: on RAL compute
nodes `/tmp` sits on a tiny local OS disk that tools filled, crashing nodes (RAL admin,
2026-11-12).

## Added 2026-11-12: Slurm's own TMPDIR=/tmp defeats fill-if-unset (found by a live probe)

Probe jobs 415133/415134 on euclid-ral-compute-1: with the default `--export=ALL` every
variable is right (the RAL login drop-in propagates). With `--export=NONE,...` plus
`source activate.sh`, caches were right but **TMPDIR=/tmp**: Slurm sets `TMPDIR` to its
`TmpFS` (`/tmp`) when the submit environment has none, so phase A's
`${TMPDIR:-...}` never fires. Fix everywhere phase A put TMPDIR (the five phase-A
activate.sh files plus PyAutoFit `autofit/campaign/scheduler/slurm.py` `_cache_exports`)
and in the four phase-B repos: treat `TMPDIR` that is unset, empty or exactly `/tmp` as
unset, e.g.
`if [ -z "${TMPDIR:-}" ] || [ "$TMPDIR" = /tmp ]; then export TMPDIR=".../tmp"; fi`.
Add a PyAutoFit test for the `/tmp` case. Note: `/tmp` on compute-1 is a 5.3 TB disk
(5.0 TB free), so this is lower urgency than the `$HOME` caches, which are fixed.

## Update 2026-11-12: phase-A repos and PyAutoFit DONE

`complete/2026/11/hpc-tmpdir-slurm-default.md` (PyAutoFit#1769) shipped the `/tmp`-as-unset
rule to PyAutoFit and the five phase-A activate.sh files. What remains here is only the four
claimed repos: copy the `if [ -z "${TMPDIR:-}" ] || [ "$TMPDIR" = /tmp ]` block from
autofit_assistant/activate.sh. Drop PyAutoFit and the five phase-A repos from `Repos:`.
