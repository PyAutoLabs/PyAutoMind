# Time Jacobi against raw PDIP on own-noise Mapper batches (A100)

Type: research
Target: autolens_profiling
Repos:
- autolens_profiling
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a batch of the four own-noise systems is timed for pdip_raw and pdip_jacobi on all three Mapper groups on an A100, with the lanes, iterations and spread of each recorded, and no existing timing file changed.
Review-minutes: 10
Unattended: never
Lane: gpu
Gate: a human go for the A100 job
Filed: 2026-12-24

## Why

An independent review of the 2026-10-08 decision to keep `pdip_jacobi` for Mapper inversions found that its cost reason may not hold for a real search (PyAutoBrain#956, `docs/research/metacognition_jacobi_2026_12_24/README.md`). The timed batch of 8 mixes the dataset's own noise with noise scaled by 0.3 and 3. A batch takes as long as its slowest system, and the 0.3 systems slow `pdip_raw`. A search uses one noise map.

Solved alone at the dataset's noise on the A100, the medians for raw and Jacobi are 23.6 and 29.8 ms (Delaunay), 31.1 and 33.3 ms (mixed) and 32.5 and 23.5 ms (rectangular). The batch a search would run has not been timed.

**No solver, default, pin or tolerance changes in this task.** The human reserved that on 2026-12-24: "dont change the actual solver without my consent". The `linear-solver` campaign was closed on 2026-12-09 with the decision standing. This task does not reopen it.

## Steps

1. Copy `hpc/batch_gpu/submit_lens_solver_mapper_corpus_a100_fp64` and keep its environment: libraries at tag 2026.10.7.1 and jax 0.10.2, so the new numbers compare with job 399225. The corpus files are on RAL and are checked by hash.
2. For each of `delaunay_hst`, `rectangular_hst` and `slam_mixed_hst`, run only `python scripts/lens/solver/timing.py --groups <group> --device gpu --batch-sizes 4 8 --rounds 7`. Batch 4 takes the first four systems, which are the own-noise ones (`v00`, `v08`, `v16`, `v24`). Confirm this from `lanes` in each row. Batch 8 repeats the recorded result as a control.
3. Leave `certified` out. Its batched cost on real search batches is already measured (`wiki/campaigns/imaging/certified_solver_phase_c1_lane_rate_2026_09.md`): slower with its fallback, and wrong on some lanes without it.
4. Write to a new directory and save under new names. The default names would overwrite the recorded `timing_summary_<group>_gpu` files.
5. Ask for the human's go before submitting. The original job ran nine heavier cells in 6 minutes 20 seconds.

## Reading the result

Fixed before the run. Compare the two arms at batch 4 in each group, on the range of the 7 rounds.

- Raw faster with separate ranges on Delaunay and mixed: the cost reason holds only for rectangular meshes. Stability is untouched.
- Jacobi faster with separate ranges on both: the cost reason stands.
- Anything else: report it as unresolved.
- Batch 8 does not reproduce the recorded order: stop and explain that first.

All four systems are near the truth. Real Nautilus batches are harder, so this result does not settle the cost of a whole search. If raw wins, the next test is to replay the captured search batches that study left on RAL, which cover Mapper-only systems.

Report to the human, who decides whether the Pulse decision needs a note. Whether Jacobi stays stable far from the truth is a separate, larger test in the review's draft card. It is not filed.

<!-- formalised by the Intake (Conception) Agent on 2026-12-24 from file:/tmp/claude-0/s/235898726145/scratchpad/draft.md -->
