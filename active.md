
## joint-inversion-p4b
- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/568
- issued: 2026-12-22
- session: claude-code desktop (WSL), Opus 5.6, --auto; session ID unavailable
- status: workspace-shipped, awaiting-merge (human /prm); rows of record wait for a release with joint fits and the human's RAL go
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/569
- prompt: active/joint_inversion_p4b_profiling.md
- epic: joint-inversion (phase 4b)
- coordination: autolens_profiling is also claimed by positions-source-jacobian-default-rerun-note (autolens_profiling#567, PR open); file sets are disjoint (point_source_source docs). Started WITHOUT the human's conflict-override, which the serialise rule needs; reported to the human 2026-12-22
- worktree: ~/Code/PyAutoLabs-wt/joint-inversion-p4b
- repos:
  - autolens_profiling: feature/joint-inversion-p4b

## adapt-constant-mode
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/769
- issued: 2026-12-22
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.6)
- status: library-dev (--auto, human in chat 2026-12-22)
- prompt: active/exact_constant_mode_in_curvature_reg_matrix.md
- epic: regularization-evidence-precision (phase 1 of 3)
- worktree: ~/Code/PyAutoLabs-wt/adapt-constant-mode
- repos:
  - PyAutoArray: feature/adapt-constant-mode
- tier: judge — merge mode: human /prm

## joint-fit-combined
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/963
- issued: 2026-12-22
- session: claude-code desktop (WSL), Opus 5.6; session ID unavailable
- status: library-shipped, awaiting-merge (PyAutoGalaxy first)
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/902
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/964
- prompt: active/joint_fit_combined_figure.md
- epic: joint-inversion (from the 4a Eyes review)
- update: 2026-12-22, at the human's request, `fit_combined.png` ends with a row stacking every dataset in the reference frame
- worktree: ~/Code/PyAutoLabs-wt/joint-fit-combined
- repos:
  - PyAutoGalaxy: feature/joint-fit-combined
  - PyAutoLens: feature/joint-fit-combined

## certified-solver-local-refinement
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/961
- issued: 2026-12-22
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.6)
- status: library-dev
- worktree: ~/Code/PyAutoLabs-wt/certified-solver-local-refinement
- prompt: active/cluster_usability_certified_solve_flags.md
- repos:
  - PyAutoLens: feature/certified-solver-local-refinement
- tier: judge — merge mode: human /prm

## joint-model-check-fields
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/960
- issued: 2026-12-22
- session: claude-code desktop (WSL), Opus 5.6, --auto; session ID unavailable
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/962
- prompt: active/joint_model_check_fields_id.md
- epic: joint-inversion (blocks phase 3)
- worktree: ~/Code/PyAutoLabs-wt/joint-model-check-fields
- repos:
  - PyAutoLens: feature/joint-model-check-fields

## joint-inversion-p3
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/766
- issued: 2026-12-22
- session: claude-code desktop (WSL), Opus 5.6, --auto; session ID unavailable
- status: workspace-shipped, awaiting-merge (after PyAutoLens#962 and the next library release)
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/767
- prompt: active/joint_inversion_p3_same_wavelength.md
- epic: joint-inversion (phase 3)
- release-gate: PyAutoArray
- release-gate: PyAutoGalaxy
- release-gate: PyAutoLens
- worktree: ~/Code/PyAutoLabs-wt/joint-inversion-p3
- repos:
  - autolens_workspace: feature/joint-inversion-p3

## joint-inversion-p4a
- issue: https://github.com/PyAutoLabs/autolens_visualization/issues/25
- issued: 2026-12-22
- session: claude-code desktop (WSL), Opus 5.6, --auto; session ID unavailable
- status: workspace-shipped, awaiting-merge (Eyes review PASSED 2026-12-22, before the stacked row the human then asked for, which awaits their look; merge after PyAutoGalaxy#902 and PyAutoLens#964)
- workspace-pr: https://github.com/PyAutoLabs/autolens_visualization/pull/26
- prompt: active/joint_inversion_p4a_figures.md
- epic: joint-inversion (phase 4a)
- worktree: ~/Code/PyAutoLabs-wt/joint-inversion-p4a
- repos:
  - autolens_visualization: feature/joint-inversion-p4a

## adapt-evidence-failures
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/766
- issued: 2026-12-22
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.6)
- status: decided (human 2026-12-22, in chat: option b, then Matern, then ask about *Power defaults)
- prompt: active/investigate_why_adapt_and_adaptsplit_give_failed.md
- note: research done 2026-12-22, no claim/worktree, no library edits. Cause: float64 rounding in H (grows as c^4) swamps the data on the constant mode of F+H. Write-up: Science/scratch/adapt_evidence_failures/README.md
- next: work continues in epic regularization-evidence-precision, phase 1 first; close this once phase 1 is issued
- tier: supervised — merge mode: human /prm (no PR expected)

## numba-wtilde-validation-legs-stall
- issue: https://github.com/PyAutoLabs/autolens_inference/issues/73
- issued: 2026-11-20
- session: shift worker 2026-11-20-am (da579b3a-de74-4060-a9fc-d5b17ae8c5c4)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/autolens_inference/issues/73#issuecomment-7035552262
- verdict: https://github.com/PyAutoLabs/autolens_inference/issues/73#issuecomment-7035547161
- prompt: active/numba_wtilde_validation_legs_stall_nautilus.md
- note: research, no claim/worktree. Rectangular SMA: zero source after source_pix[1] makes mass_total[1] flat on BOTH routes (A100 + numba seed 0 "converged" rows invalid). Datacube: ~50% not-PD evaluations, in-run values don't reproduce serially (+106 nat outlier). Remedy pick parked
- tier: supervised — merge mode: human /prm

## adapt-mesh-weighting
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/714
- issued: 2026-11-25
- session: claude-code desktop (WSL), ~/Science session (Fable 5.2)
- status: research (phases 1-2 run in the science project Science/development/adapt_snr_cap; no claim/worktree until gate 2)
- prompt: active/make_the_source_adapt_image_hilbert_image.md
- note: research, no claim/worktree. Library phase (PyAutoArray, PyAutoGalaxy), workspace phase (autolens_workspace) and docs are filed as their own prompts after the human judges the fits; suggested branch feature/adapt-mesh-weighting. Human added 5 COWLS M25 lenses (F150W, F277W) on 2026-11-25.
- next: phases 1-3 shipped and released 2026-11-26 (records complete/2026/11/adapt-mesh-weighting-library.md, -galaxy.md, -workspaces.md; libraries 2026.11.26.1). Open follow-ups: draft/bug/autoarray/adaptive_mesh_degenerate_pixel_pair.md (re-scope), rectangular meshes (draft/research/autoarray/adaptive_rectangular_meshes_repeat_the_adapt_ima.md), interferometer (draft/research/autoarray/interferometer_adapt_image_get_the_imaging_mesh.md); human to judge whether this research task can close
- tier: judge — merge mode: human /prm

## intake-memory-workspace-root
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/723
- issued: 2026-11-25
- status: issued
- prompt: active/intake_apply_crashes_on_memory_citations_when.md
- summary: |
    Filed 2026-11-25 from a Science session; the filing session skipped create_issue step 4, so this row was backfilled during the repo cleanup. Not started: no worktree or branch yet.

## maintenance-scope-review
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/769
- issued: 2026-11-29
- session: claude-code local (desktop Code tab)
- status: research — plan approved by the human 2026-11-29; slices M1–M8 filed as drafts; awaiting human close
- prompt: active/fable_review_maintenance_orchestrator_scope.md
- summary: |
    Review and sliced plan in Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md (copied into the issue). No repo claims: the review edits no repository.
- tier: judge — merge mode: human /prm (effective level supervised)

## multi-galaxy-hard-pixelized
- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/544
- issued: 2026-12-04
- status: awaiting-merge
- workspace-pr: https://github.com/PyAutoLabs/autolens_inference/pull/90
- closing (2026-12-22, human in chat): campaign STOPS, no more GPU time. 8 sampler legs: Nautilus 150 delaunay complete in the wrong mode, the other 7 hit the 16 h limit. The resume jobs 421139/421140 were refused by the failed rows the killed segments wrote; fixed in the PR. Merge after https://github.com/PyAutoLabs/autolens_inference/pull/89: both regenerate dashboard/ and README.md, so merge main in and re-export first.
- prompt: active/multi_galaxy_hard_pixelized.md
- worktree: /home/jammy/Code/PyAutoLabs-wt/multi-galaxy-hard-pixelized
- coordination: autolens_inference claim released 2026-12-21 (human OK in chat, unblock review): the long RAL phase-2 campaign held 9 backlog drafts. The task stays active; branch feature/multi-galaxy-hard-pixelized (pushed, no PR) and the RAL worktree are untouched. Re-add `repos: - autolens_inference: feature/multi-galaxy-hard-pixelized` before /ship_workspace, and rebase on main first if other tasks have merged into autolens_inference.
- coordination: autolens_profiling claim released 2026-12-10 (human OK in chat, after the 2026-12-10-pm shift review): its phase-1 PR autolens_profiling#548 merged 2026-12-07, the branch is 0 commits ahead of main and the worktree copy is clean. It held 35 backlog drafts and likelihood-lifecycle phase 6. Re-add the repo line if this task returns to autolens_profiling.
- coordination: autolens_profiling shared with multi-galaxy-hard-n40 (its profiling PR #541 merged; human override 2026-12-04). autolens_inference is added at phase 2; UNBLOCKED 2026-12-07: multi-galaxy-hard-n40's inference PR autolens_inference#78 merged (854e6f28) and the task closed (complete/2026/12/multi-galaxy-hard-n40.md)
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/548 (MERGED 2026-12-07, 68e6546c)
- next: phase 1 MERGED 2026-12-07 (autolens_profiling#548, 68e6546c; Pulse ingested). PHASE 2 RUNNING 2026-12-07: autolens_inference feature/multi-galaxy-hard-pixelized @7b7b1a5 pushed (no PR); delaunay N=35, rectangular N=37; draw-0 parity exact (16117.674 / 12885.123); log L at truth 23996.50 / 19935.50; laptop rect Nautilus pilot complete. Deviations: Nautilus n_batch 20 (n_batch 100 asked for a 59 GB allocation), af.NSS chunk_size 20. RAL worktree /mnt/ral/jnightin/inference/autolens_inference_wt/multi-galaxy-hard-pixelized (SETUP_OK, pin 2026.12.1.1), campaign mghpix_phase2, A100 only, 64gb, 16h cap, at most 3 GPUs: probe 421072 COMPLETED; NSS 421073_0/_1 baseline 500/50/5 del/rect, _2/_3 reference 250/125/d (resume segments expected); Nautilus 421076_0..3 (150 del, 150 rect, 500 del, 500 rect; %1 after the probe). Probe result gates the pixelized hybrid-NS runs (replacing GalileanNS, human 2026-12-07): Delaunay gradient agrees with small-step FD (35/35 parameters, 12/12 directions, max error 6e-8); rectangular does NOT (no plateau, 0/12 directions). RTU VARIANT 2026-12-07 (human): rectangular_rtu (RectangularRTUAdaptImage 35x35, kernel defaults, N=37, probe-only, no sampler legs) @45c7870, RAL SETUP_OK 45c7870; laptop log L truth 19927.262 / rect draw-0 12723.988; A100 probe 421079: forward 75.7 ms, value_and_grad 287 ms; at step 1e-8 AD matches FD on 37/37 parameters and 12/12 directions (worst 1.4e-5), plateau rule 31/37 and 4/12 (drift ~1e-2 from 3e-8 on mass directions); comment https://github.com/PyAutoLabs/autolens_profiling/issues/544#issuecomment-7482530099. Hybrid-NS pixelized candidates: delaunay, rectangular_rtu (not bilinear rectangular). On completion: hpc/sync pull, judge on mode, probe → hybrid-NS decision, export + Insight validate, /ship_workspace. Comment: https://github.com/PyAutoLabs/autolens_profiling/issues/544#issuecomment-7481558161 HYBRID NS 2026-12-07 (Science/development/galilean_ns, uncommitted): 421078 N=40 MGE validation (30 h, at it70 controller at caps, ~26 h est), 421080 delaunay (48 h segments, est 230-290 h total, R2 NaN early), 421082 rectangular_rtu CANCELLED by human (est ~700 h); bilinear rectangular not submitted (probe failed). Decide pixelized hybrid continuation from 421078's controller behaviour. GalileanNS mgh40 summary restored on RAL from autolens_inference 2632b94. STATUS 2026-12-08 10:20Z: NSS baseline 421073_0/_1 TIMEOUT at 16 h (checkpoint flushed); resume segments 421139 (del, afterany:421073_2) and 421140 (rect, afterany:421073_3) submitted via hpc/sync --campaign mghpix_phase2 (EXTRA_ARGS=--resume; held so af.NSS stays at 2 A100s). Nautilus 150 del 421076_0 COMPLETED in wrong mode (max log L 22803.6 vs truth 23996.5); 150 rect 421076_1 near its 16 h limit. Hybrid 421078 N=40 MGE it1780, maxL 26306 (truth 26338), dlogZ ~18 halving per ~100 it (~35 s/it); 421080 delaunay it110, ~680 s/it, ell_acc 0, maxL -3924.
- conflict-override: fixed-stage-problems-2a (human 2026-12-09, autolens_inference#81): adds new fixed-problem files under scripts/misc/searches/ and a figures field in export_inference_summary.py on feature/fixed-stage-problems-2a; file sets are disjoint
- tier: judge — merge mode: human /prm
- coordination: certified-solver-profiling (autolens_profiling#545) also works in autolens_profiling from 2026-12-06 (its brief, approved by the human in chat 2026-12-06, anticipated the shared repo); file sets are disjoint (point_source_image / cluster image-plane cells, _profile_cli point-solver flag, migration-map token)
- conflict-override: source-label-switching (human 2026-12-09, autolens_inference#79): starts now on its own branch feature/source-label-switching from main; both branches rewrite build_model_realistic in _multi_galaxy_hard.py, so whichever merges second rebases by hand; never push it to the RAL pixelized worktree
- conflict-override: cluster-inference-tiers (human 2026-12-13): shares autolens_inference with cluster-inference-tiers (autolens_inference#84), which edits cluster files only (scripts/misc/slam/_cluster.py, scripts/misc/simulators/cluster.py, results/cluster); regenerated dashboard/catalogue files may need regenerating by whichever PR merges second
- repos:
  - autolens_inference: feature/multi-galaxy-hard-pixelized

## ep-scaling-community-48
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1823
- issued: 2026-12-03
- user-facing: true
- community: https://github.com/PyAutoLabs/.github/discussions/48
- status: filed (umbrella; each PR is its own /start_dev at pick-up)
- prompt: active/ep_scaling_community_48.md
- repos:
  - PyAutoFit (no branch — umbrella; each PR claims at its own /start_dev)
- split: @mwiet opens PR 1a (name dedupe, item 3); maintainers do PR 1b (matrixabs NotADirectoryError typo + factor_step catch) and PRs 2-7, crediting the reporter; tag @mwiet to test each at scale
- next: PR 1b + PR 2 are XS/S and ready; PR 7 (batched factor_step) needs a human decision on the 2026-09-09 no-pool ruling; reply to @mwiet posted in discussions/48 links #1823

## adopt-setup-flag-when-revived
- issue: https://github.com/PyAutoLabs/euclid_detailed/issues/1
- issued: 2026-12-06
- session: shift worker 2026-12-06-pm (5684fa6e-b9c2-476e-a41b-30f0eef212ec)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/euclid_detailed/issues/1#issuecomment-7457141223
- prompt: active/adopt_setup_flag_when_revived.md
- note: no repo claim, branch or worktree. Gate "project revived" is unclear: Cortex still says dormant, but the human committed on 2026-12-03 (IDR cutouts, residual census) and the checkout is dirty. 5H merged and released (autolens 2026.12.3.1), so revival is the only open gate. Premise check unknown (repo euclid_detailed not resolved).
- next: on "yes", branch feature/adopt-setup-flag from origin/main in a separate worktree (the human's checkout is dirty) and follow the issue plan; PR for /prm
- tier: judge — merge mode: human /prm

## rectangular-fit-arms
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/725
- issued: 2026-12-08
- session: shift worker 2026-12-17-pm (328f4c50-fcc0-4e6c-9d1c-463381943aff)
- status: workspace-dev (resumed after Q52: 6 arms; edits are local commits on main of Science/development/adapt_snr_cap, no remote)
- prompt: active/adaptive_rectangular_meshes_repeat_the_adapt_ima_s2_rectangular_fit_arms_prepared_not.md
- epic: adaptive-rectangular-meshes-repeat-the-adapt-ima (slice 2 of 3)
- tier: supervised — merge mode: none (local commits in Science/development/adapt_snr_cap, no remote; no PR)

## interferometer-adapt-candidates
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/731
- issued: 2026-12-11
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.5)
- status: research (phase 1 offline in Science/development/adapt_snr_cap; no claim/worktree)
- prompt: active/interferometer_adapt_image_get_the_imaging_mesh_s1_candidate_interferometer_s_n_adapt.md
- epic: interferometer-adapt-image-get-the-imaging-mesh (slice 1 of 2)
- 2026-12-11: phase 1b wider sample done (adapt_snr_cap interferometer_adapt_range.py; results/interferometer_range). RpeakPix arm added (per-pixel anchor); offline cannot pick the anchor (biased to per-beam) -> phase 2 fits on noisy SMA sims compare Rpeak vs RpeakPix vs clip. High-S/N HilbertSNR question filed: draft/research/autoarray/hilbert_snr_adaptivity_at_high_snr.md
- next: phase 1 done 2026-12-11 (adapt_snr_cap 21a4648; results/interferometer/index.html, witness met). Gate: human picks a candidate on PyAutoArray#731 (A/B not S/N units; Bdirty/Rpeak added; C/baseline near-uniform). Then slice 2 fit arms. (37x data/tracer mismatch was a local PYAUTO_SMALL_DATASETS copy, not a workspace bug; re-simulated, script fixed ec10cab)
- tier: supervised — merge mode: none (local commits in Science/development/adapt_snr_cap, no remote; no PR)

## interferometer-adapt-fit-arms
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/731
- issued: 2026-12-11
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.5)
- status: research (phase 2 in Science/development/adapt_snr_cap; no claim/worktree; offline grid done, awaiting human judgement)
- prompt: active/interferometer_adapt_image_get_the_imaging_mesh_s2_interferometer_fit_arms_prepared_not.md
- epic: interferometer-adapt-image-get-the-imaging-mesh (slice 2 of 2)
- next: prepared 2026-12-11 (adapt_snr_cap interferometer_{simulate,slam,compare}.py, hpc/batch_cpu/submit_interferometer; witness met). 421989 CANCELLED (Nautilus stall); shared fits rerun as 422053 (done); offline AdaptSplit grid done 2026-12-11 (interferometer_grid.py, results/interferometer_grid). Smoothed: rpeak/rpeakpix slightly better than clip. Human judges anchor. Evidence spikes at coeff>=1e5 in 84/90 -> nautilus_bound_rejection prompt
- tier: supervised — merge mode: none (local commits in Science/development/adapt_snr_cap, no remote; no PR)

## hilbert-snr-high-snr
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/732
- issued: 2026-12-11
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.5)
- status: research (offline in Science/development/adapt_snr_cap; no claim/worktree)
- prompt: active/hilbert_snr_adaptivity_at_high_snr.md
- next: offline study done 2026-12-11 (adapt_snr_cap hilbert_snr_high.py, results/hilbert_snr_high; witness met). scaled_soft (snr_soft=3*max(1,peak/50)) halves chi2-vs-truth at S/N>=250, identical below 50. Added scaled_both (snr_noise+snr_soft scale with peak): constant clustering, best uniform chi2 (51 vs 183 at 1000), mixed on compact clump. HUMAN CHOSE more_peak 2026-12-11 (replaces scaled_soft): HilbertSNR default peak=0.15, peak_power=4 for imaging+interferometer; redo SLACS/BELLS fits. Next: library change via start_dev. Human judges; library change via start_dev. Caveat: over-sampling 1 vs 4 floor
- tier: supervised — merge mode: none (local commits in Science/development/adapt_snr_cap, no remote; no PR)

## jax-enable-x64-fp32-leg
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1879
- issued: 2026-12-18
- session: shift worker 2026-12-18-am (7422be3f-b3af-4287-9f4f-95b07288e8a6)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/PyAutoFit/issues/1879#issuecomment-7837247345
- prompt: active/jax_enable_x64_env_ignored_and_fp32_leg_runs_fp64.md
- note: no repo claim, branch or worktree. Does not reproduce: a local_jax_cpu_fp32 bfgs row records device.x64 False (Nerves#223 fixed the override, and its tests pin it), and X64_WARNING's "JAX_ENABLE_X64=0 leaves it off" is now true. There are no fp32 rows to invalidate. The only open part is the witness clause "checked by a test".
- next: (a) retire the draft; (b, recommended) one PyAutoFit PR adding a subprocess test pinning the env behaviour X64_WARNING describes; (c) b plus an autofit_inference README note
- tier: supervised — merge mode: human /prm

## adaptive-mesh-degenerate-pixel-pair
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/759
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (7969a873-99d4-478b-93b5-605e7bb197a5)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/PyAutoArray/issues/759#issuecomment-7917830499
- prompt: active/adaptive_mesh_degenerate_pixel_pair.md
- note: no repo claim, branch or worktree. Does not reproduce: the current RAL fit of Tile102008532RA0683486015030DECNEG0642073552911 vis_pix (55ab89a6…zip, 2026-09-27) has 0 mesh pairs under 5% of local spacing. Its spike (16.9 = 133x p99) is an isolated core pixel in cells at 6-8% of the median spacing, the 11-26 central-spike pattern. Premise check ok (PyAutoArray@1d14ed4f).
- next: (a) retire; (b, recommended) re-scope to central-spike research (core coarsening / AdaptSplit floor / mass-model arms, RAL); (c) pair fix anyway; (d) clip adapt-image saturation
- tier: supervised — merge mode: human /prm

## start-here-multistart-compile-time
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/757
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (877f7249-30db-4c75-9c01-a506ac0e26a8)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/autolens_workspace/issues/757#issuecomment-7917973465
- prompt: active/start_here_multistart_compile_time.md
- note: no repo claim, branch or worktree. Does not reproduce: last 10 Release Integrate runs (12-13..12-21) PASS start_here.py in 64-106 s (witness cap 900 s); local release-profile run compiles the 48-wide vmapped JAX objective in ~50 s (JAX · CPU · fp64), 2:44 wall. Premise check ok (autolens_workspace@00353853, PyAutoFit@6bbd287f).
- next: (a) retire; (b, recommended) workspace PR dropping BUILD_SCRIPT_TIMEOUT 3600 from the imaging/start_here release-profile override; (c) b plus explicit batch_size in start_here.py
- tier: glance — merge mode: human /prm

## positions-source-jacobian-default-rerun-note
- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/566
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (703e8d00-d321-498a-9f29-ebe5389812ae)
- status: pr-open
- worktree: ~/Code/PyAutoLabs-wt/positions-source-jacobian-default-rerun-note
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/567
- next: PR open, labelled decision-taken (no plain-lane rerun: jacobian/magnification fused per-call ratio 1.01 on laptop); human /prm
- prompt: active/positions_source_jacobian_default_rerun_note.md
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot (effective level supervised)
- heart-ack:
  - [red] release validation FAILED (stage integrate)
- repos:
  - autolens_profiling: feature/positions-source-jacobian-default-rerun-note

## homeostasis-fair-order
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/915
- issued: 2026-12-22
- session: Claude desktop (WSL)
- status: library-shipped
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/918
- prompt: active/homeostasis_fair_order.md
- worktree: ~/Code/PyAutoLabs-wt/homeostasis-fair-order
- tier: supervised — plan approved by the human in chat 2026-12-22; merge mode: human /prm
- shares: PyAutoBrain with reduce-organ-lists and homeostasis-shift-publish, approved by the human 2026-12-22; edits the maintenance writer, brief composer and its own config file
- note: merge after the six-task trial shift is composed
- coordination: shares PyAutoBrain with heart-incident-fixtures and heart-incident-record, approved by the human in chat 2026-12-22 ("can we continue to phase 1")
- repos:
  - PyAutoBrain: feature/homeostasis-fair-order

## heart-incident-fixtures
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/922
- issued: 2026-12-22
- session: Claude desktop (WSL), e6929bc0-0574-455f-b302-a5e438df4f40
- status: library-shipped, awaiting the human's /prm
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/924
- prompt: active/heart_incident_replay_fixtures.md
- worktree: ~/Code/PyAutoLabs-wt/heart-incident-fixtures
- tier: supervised — plan approved by the human in chat 2026-12-22; merge mode: human /prm
- coordination: shares PyAutoBrain with heart-incident-record (stacked on this branch) and homeostasis-fair-order, approved by the human in chat 2026-12-22; adds test files only
- repos:
  - PyAutoBrain: feature/heart-incident-fixtures

## heart-incident-record
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/923
- issued: 2026-12-22
- session: Claude desktop (WSL), e6929bc0-0574-455f-b302-a5e438df4f40
- status: library-dev
- prompt: active/heart_incident_record.md
- worktree: ~/Code/PyAutoLabs-wt/heart-incident-record
- tier: supervised, --auto launched by the human in chat 2026-12-22; ends at PR-open; merge mode: human /prm
- coordination: stacked on heart-incident-fixtures; shares PyAutoBrain with homeostasis-fair-order, approved by the human in chat 2026-12-22
- repos:
  - PyAutoBrain: feature/heart-incident-record
