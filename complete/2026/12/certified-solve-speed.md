## certified-solve-speed
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/969
- completed: 2026-12-23
- summary: Timing study, no library change and no PR. With `refine_levels=16` the certified image-plane cluster likelihood is fast enough to fit with on an A100. The human ruled 2026-12-23 to skip step 3 (fewer levels or slots while sampling).
- timings: RAL jobs 425138, 425139, 425143, fp64. Per model on an A100: Pandora 2.6 ms (batch 64), MACS 8 families 12.6 ms (batch 16), MACS 88 families 0.12 s. On 12 CPUs: 0.25 s, 1.05 s, 7.6 s.
- refinement cost: 17-23 % per single-model call on the A100, 6-16 % on 12 CPUs; it clears every flag at the published models. No unflagged family changed or became flagged.
- finding: compile time (MACS 88: 281 s A100, 152 s CPU) is not in the solver, which compiles in 3 s. It is the per-galaxy deflection and Hessian trace in `PointFamilySharedState`. Fix filed: `draft/feature/autolens/cluster_likelihood_compile_time_stack_profiles.md`.
- not covered: a real fit (calls needed, sampler overhead), models far from the published one, fewer slots, one-core MACS 88 calls. The RAL CPU node was shared.
- evidence: `Science/development/cluster_solver_flags/results/SUMMARY.md` (last section), `results/ral/speed/`, `scripts/speed/`.
- next: image-plane inference, `draft/feature/autolens/cluster_usability_p5b_macs_and_pandora_inference.md` (the Pandora model decision comes first).

## Original prompt

---
type: feature
target: autolens
epic: cluster-usability
---

Issued: 2026-12-22

# Cluster usability: a cheaper certified solve during fits

3.8 removed the compile and memory blow-up but not the certified solver's time per likelihood call (Pandora about 0.3–0.4 s; MACS about 0.7 s per family, 58.8 s per call at 88 families). That sets image-plane inference time.

The human's choice (2026-12-12): keep development simple. Only pursue fewer refinement levels or slots while sampling, with the full settings for the final model. Not now: warm starts from the previous model's images, or a hybrid local search with a coarse image count. A Lenstool-style local search is not adopted: it misses the unobserved images, which carry about 75% of the χ² away from a good model (scratch `cluster_usability_timing/p38/lenstool/RESULTS.md`).

- Measure time per call and agreement with the full certified χ² on Pandora and a MACS subset, at a few cheaper settings.
- Time the certified solver on GPU first (RAL A100 or the laptop GPU): it may already be fast enough that the CPU settings need little cutting.
