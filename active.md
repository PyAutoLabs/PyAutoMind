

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
- status: workspace-dev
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

## fixed-stage-problems-2b
- issue: https://github.com/PyAutoLabs/autolens_inference/issues/83
- issued: 2026-12-10
- session: claude-code desktop (WSL), bounded worker (Opus 5.5) of the parent Insight phase 2b session
- status: running-on-ral
- branch-head: 256a47a (pushed; no PR yet)
- ral: campaign insight_phase2b; RAL worktree /mnt/ral/jnightin/inference/autolens_inference_wt/fixed-stage-problems-2b (pin 2026.12.1.1); jobs 421672 (Nautilus, 0-29%1, 6 h/task) and 421673 (NSS, 0-29%1, 24 h/task), gpu partition, gres/gpu=1, 4 CPU, 64 GB, no-requeue; submitted 2026-12-10 16:37 UTC
- on-completion:
  - pull results/ only from the RAL worktree (rsync results/ + hpc/batch_gpu/{output,error} logs). NOT a full hpc/sync pull, which copies output/ and is slow
  - run scripts/misc/tooling/export_inference_summary.py; validate offline against PyAutoInsight origin/main (pyauto-insight board --offline --from lens=<worktree>)
  - commit the 60 rows + seed-0 fit.png; revert results/misc/simulators; then /ship_workspace (PR body carries the heart-red-override; autonomy_log row outcome red-override)
  - any acceptance ruling for a row failing the 3-sigma rule needs the human's explicit OK first
- interim-review (2026-12-11, 31/60 rows done): pixelized rows whose max log L sits above log L at truth (imaging delaunay/delaunay_nn/rectangular, group, multi_dataset; up to 670 above, mass offsets up to 80 sigma) were shown to the human as seed-0 fit subplots (Science/scratch/insight_phase2b/problem_fits/). Residuals are noise-level. Human, in chat: "above truth is ok they are good fits". At ship, propose the 2a-style fit-quality ruling (completed, max log L >= log L at truth) for these rows plus a check that Nautilus and NSS agree; confirm the exact row list with the human before committing it
- preview: bash /mnt/c/Users/Jammy/Workspace/Science/scratch/insight_phase2b/refresh_preview.sh (pulls results/, exports, renders the Insight board offline into that folder; read-only on RAL, commits nothing)
- prompt: active/fixed_stage_comparison_problems_phase2b_pixelized.md
- worktree: /home/jammy/Code/PyAutoLabs-wt/fixed-stage-problems-2b
- repos:
  - autolens_inference: feature/fixed-stage-problems-2b
- tier: supervised — merge mode: human /prm
- conflict-override: autolens_inference shared with multi-galaxy-hard-pixelized, source-label-switching and nautilus-ring-latent-placement (human 2026-12-10, in chat): this task adds new PROBLEMS entries, pixelized builders and a truth adapt-image helper in scripts/misc/searches/_fixed_problem.py plus new samplers/fixed_search.py leaves and submit scripts; file sets are disjoint
- heart-red-override:
  - authorized: live human, in chat 2026-12-10 (relayed by the parent session), development only (commit, push, open this task's PR); merge needs a separate /prm with green checks; no release
  - red-reasons: PyAutoFit unit test test_fit_status.py::test_sigusr1_then_sigterm_in_a_fitting_process failing on main after PyAutoFit#1842 (parent-reported); local snapshot: PyAutoFit 13 / PyAutoArray 5 / PyAutoGalaxy 4 / PyAutoLens 2 commits behind origin, euclid pipeline open PR 8d, release validation incomplete, push credential check stale
  - recorded: https://github.com/PyAutoLabs/autolens_inference/issues/83#issuecomment-7590131171; autonomy_log row and PR body at PR time
  - branch-gates: passed at 256a47a, posted https://github.com/PyAutoLabs/autolens_inference/issues/83#issuecomment-7593151521
- conflict-override: cluster-inference-tiers (human 2026-12-13): shares autolens_inference with cluster-inference-tiers (autolens_inference#84), which edits cluster files only (scripts/misc/slam/_cluster.py, scripts/misc/simulators/cluster.py, results/cluster); regenerated dashboard/catalogue files may need regenerating by whichever PR merges second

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

## hpc-keep-temp-off-home-phase-b
- issue: https://github.com/PyAutoLabs/autofit_profiling/issues/44
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (16c1d4a2-87bd-4bbb-b6de-1b1ca11d45ab)
- status: pr-open — awaiting close-out (witness, CI, merge)
- workspace-pr: https://github.com/PyAutoLabs/autofit_profiling/pull/45
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/563 — merged 2026-12-21 (6bbdc68, shift close-out)
- workspace-pr: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/pull/156
- worktree: ~/Code/PyAutoLabs-wt/hpc-keep-temp-off-home-phase-b
- prompt: active/hpc_keep_temp_off_home_phase_b.md
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot (effective level supervised)
- heart-ack:
  - [red] release validation FAILED (stage integrate)
- repos:
  - autofit_profiling: feature/hpc-keep-temp-off-home-phase-b
  - autolens_profiling: feature/hpc-keep-temp-off-home-phase-b
  - euclid_strong_lens_modeling_pipeline: feature/hpc-keep-temp-off-home-phase-b

## combined-effective-einstein-radius
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/895
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (1c0f54d4-b5d9-416b-8a49-c8ffa7a21b2d)
- status: library-shipped, awaiting-merge (decision-taken: human /prm; merge order Galaxy → Lens → workspace)
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/896
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/949
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/758
- worktree: ~/Code/PyAutoLabs-wt/combined-effective-einstein-radius
- prompt: active/add_a_combined_profile_effective_einstein_radius.md
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot (effective level safe)
- heart-ack:
  - [red] release validation FAILED (stage integrate)
- repos:
  - PyAutoGalaxy: feature/combined-effective-einstein-radius
  - PyAutoLens: feature/combined-effective-einstein-radius
  - autolens_workspace: feature/combined-effective-einstein-radius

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

## maint-no-run-ep-exact
- issue: https://github.com/PyAutoLabs/autofit_workspace_test/issues/133
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (c5f30936-b2f9-463c-805f-f642700590b0)
- status: pr-open — awaiting /prm (judge)
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/134
- worktree: /home/jammy/Code/PyAutoLabs-wt/maint-no-run-ep-exact
- repos:
  - autofit_workspace_test: feature/maint-no-run-ep-exact
- prompt: active/maint_no_run_autofit_workspace_test_graphical_ep_exact_py.md
- heart-ack:
  - [red] release validation FAILED (stage integrate)
- tier: judge — merge mode: human /prm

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

## smoke-env-output-locks
- issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/409
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (c847dd52-9c8d-4799-81dc-733a7697db0f)
- status: awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoHeart/pull/410
- prompt: active/smoke_env_rebuild_and_output_wipe_under_running_run.md
- worktree: ~/Code/PyAutoLabs-wt/smoke-env-output-locks
- repos:
  - PyAutoHeart: feature/smoke-env-output-locks

## jax-profiling-pixelization-pins
- issue: https://github.com/PyAutoLabs/autolens_workspace_developer/issues/150
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (2ac027cd-5512-4645-a44a-a958e067dc70)
- status: pr-open (decision-taken; human /prm)
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_developer/pull/151
- worktree: ~/Code/PyAutoLabs-wt/jax-profiling-pixelization-pins
- prompt: active/jax_profiling_pixelization_pins_after_756.md
- tier: judge — merge mode: human /prm
- heart-ack:
  - [red] release validation FAILED (stage integrate)
- repos:
  - autolens_workspace_developer: feature/jax-profiling-pixelization-pins

## ai-options-autolens-leg
- issue: https://github.com/PyAutoLabs/autolens_assistant/issues/213
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (3e07cc66-59fc-413d-8ccd-efdc621f2643)
- status: pr-open (decision-taken: human /prm; merge PyAutoBrain#884 first)
- worktree: ~/Code/PyAutoLabs-wt/ai-options-autolens-leg
- prompt: active/ai_options_page_autolens_leg.md
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot (effective level supervised); decision-taken label blocks the unattended merge
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/884
- workspace-pr: https://github.com/PyAutoLabs/autolens_assistant/pull/214
- repos:
  - PyAutoBrain: feature/ai-options-autolens-leg
  - autolens_assistant: feature/ai-options-autolens-leg

## delaunay-callback-cache-miss
- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/564
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (6ac4e6f3-f5f7-453f-abaa-3f46fd721d35)
- status: pr-open
- worktree: ~/Code/PyAutoLabs-wt/delaunay-callback-cache-miss
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/565
- prompt: active/delaunay_callback_persistent_cache_miss.md
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot (effective level supervised)
- heart-ack:
  - [red] release validation FAILED (stage integrate)
- repos:
  - autolens_profiling: feature/delaunay-callback-cache-miss

## prior-exit-sampler-coverage
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1888
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (fb3dac61-8dab-44bf-b548-27026bec8162)
- status: library-dev
- worktree: ~/Code/PyAutoLabs-wt/prior-exit-sampler-coverage
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1889
- prompt: active/prior_exit_sampler_coverage.md
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot (effective level safe)
- repos:
  - PyAutoFit: feature/prior-exit-sampler-coverage

## coolest-pixel-grid-export
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/950
- prompt: active/coolest_pixel_grid_export.md
- session: shift worker 2026-12-21-pm (bbcf1c22-93b0-44cb-83ec-400c7ca0d963)
- status: awaiting-merge (PR open; decision-taken — needs /prm)
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/951
- workspace-pr: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/pull/157
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/759
- worktree: ~/Code/PyAutoLabs-wt/coolest-pixel-grid-export
- heart-ack:
  - [red] release validation FAILED (stage integrate)
- repos:
  - PyAutoLens: feature/coolest-pixel-grid-export
  - euclid_strong_lens_modeling_pipeline: feature/coolest-pixel-grid-export
  - autolens_workspace: feature/coolest-pixel-grid-export

## fix-subhalo-detect-false-detections
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/760
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (e27113cf-dbc0-4099-93ed-a58e4b62f0b9)
- status: awaiting-merge (PR open; decision-taken — needs /prm)
- prompt: active/fix_subhalo_detect_example_false_detections.md
- worktree: ~/Code/PyAutoLabs-wt/fix-subhalo-detect-false-detections
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/761
- repos:
  - autolens_workspace: feature/fix-subhalo-detect-false-detections
## sparse-operator-int32-indexes
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/760
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (56c6a72f-8d68-4fd8-bcc4-a9b280a5bbcf)
- status: library-shipped
- worktree: ~/Code/PyAutoLabs-wt/sparse-operator-int32-indexes
- prompt: active/sparse_operator_int32_indexes.md
- tier: supervised — merge mode: auto-merge on green after a merge slot
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/761
- repos:
  - PyAutoArray: feature/sparse-operator-int32-indexes

## o-riordan-m-max-to-virial-mass
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/952
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (eef767fb-7276-4e6c-bb7d-b551d86558f6)
- status: awaiting-input
- verdict: https://github.com/PyAutoLabs/PyAutoLens/issues/952#issuecomment-7920236721
- prompt: active/o_riordan_m_max_to_virial_mass.md
- note: research, no repo claim, branch or worktree. Table 1 reproduced (5/5 rows, v_max ≤1.1%, M_max ≤0.02 dex): M_vir is a Bryan-Norman field-halo virial mass with v_max set to V_vir (Δ_BN·ρ_m), r_max from their A,B law; not the NFW mass of (v_max, r_max), not a pre-infall mass. Simulator conversion M200c/M_max = f(c200c)/f(2.163) = 4.25→2.65 (Moliné22, z=0.5). Note + script in Science/scratch/o_riordan_m_max_to_virial_mass/. Premise check unknown (Science paths resolved under the wrong root).
- next: human rules on the verdict: close as answered, optionally email O'Riordan to confirm the Δ, optionally a dm_sightlines SUMMARY caption fix
- tier: supervised — merge mode: none (verdict, no PR)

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
## mapping-overlay-follow-ups
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/762
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (056aef79-d89d-430b-a77a-7ca9f1cce79c)
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/763
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/898
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/762
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/763
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/898
- next: close-out merges PyAutoArray#763 and PyAutoGalaxy#898 before autolens_workspace#762 (the workspace needs the regions= pass-through)
- worktree: ~/Code/PyAutoLabs-wt/mapping-overlay-follow-ups
- prompt: active/mapping_overlay_follow_ups_forward_regions_throu.md
- tier: supervised — merge mode: auto-merge on green if the Witness passes after a merge slot
- repos:
  - PyAutoArray: feature/mapping-overlay-follow-ups
  - PyAutoGalaxy: feature/mapping-overlay-follow-ups
  - autolens_workspace: feature/mapping-overlay-follow-ups
