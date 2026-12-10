
## witt-wynne-b-norm-sky-pa
- issue: none (PRs opened directly 2026-12-02; claim registered retroactively by /health cleanup 2026-12-03)
- issued: 2026-12-02
- status: awaiting-review
- worktree: none (pushed to origin; local removed 2026-12-03)
- repos:
  - euclid_strong_lens_modeling_pipeline: feature/witt-wynne-b-norm-sky-pa (PR https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/pull/147)
  - ECLIPSE_lens_catalogue: feature/witt-wynne-frame-note (PR https://github.com/PyAutoLabs/ECLIPSE_lens_catalogue/pull/14)
- next: human /prm; merge ECLIPSE#14 together with euclid#147 (or once regenerated Witt-Wynne files are uploaded). Recreate a worktree from the remote branches if more edits are needed.
- tier: judge — merge mode: human /prm

## pyautolens-ii-case-studies
- issue: https://github.com/PyAutoLabs/autolens_workspace_developer/issues/147
- issued: 2026-11-12
- session: OpenAI Codex desktop
- status: workspace-dev
- worktree: /home/jammy/Code/PyAutoLabs/.worktrees/pyautolens-ii-case-studies
- repos:
  - autolens_workspace_developer: feature/pyautolens-ii-case-studies
- prompt: active/pyautolens_ii_case_studies.md
- coordination: human approved PyAutoLens/paper_jax/paper.md-only edits alongside magnification-maps-wiring; no library code changes
- conflict-override: cluster-tutorial-timing shares autolens_workspace_developer (human approved 2026-12-10); it only adds cluster_tutorial_timing/, disjoint from this task's files
- next: validate JWST PSF/noise and export calibrated ALMA visibilities, then joint gradient check and bounded pilots
- tier: judge — merge mode: human /prm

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

## nautilus-ring-latent-placement
- issue: https://github.com/PyAutoLabs/autolens_inference/issues/76
- issued: 2026-11-25
- status: workspace-dev
- prompt: active/nautilus_ring_latent_placement.md
- worktree: /home/jammy/Code/PyAutoLabs/.worktrees/dev/nautilus-ring-latent-placement
- repos:
  - autolens_inference: feature/nautilus-ring-latent-placement
- epic: nautilus-fast-likelihoods
- conflict-override: multi-galaxy-hard-n40 (human 2026-12-02, autolens_profiling#540): adds new multi_galaxy_hard files in autolens_inference only — CLOSED 2026-12-07 (autolens_inference#78 merged; complete/2026/12/multi-galaxy-hard-n40.md)
- conflict-override: source-label-switching (human 2026-12-09, autolens_inference#79): feature/nautilus-ring-latent-placement has no diff from main (last commit 2026-11-25), so the file sets cannot collide
- conflict-override: fixed-stage-problems-2a (human 2026-12-09, autolens_inference#81): adds new fixed-problem files under scripts/misc/searches/ and a figures field in export_inference_summary.py on feature/fixed-stage-problems-2a; file sets are disjoint
- tier: judge — merge mode: human /prm

## intake-memory-workspace-root
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/723
- issued: 2026-11-25
- status: issued
- prompt: active/intake_apply_crashes_on_memory_citations_when.md
- summary: |
    Filed 2026-11-25 from a Science session; the filing session skipped create_issue step 4, so this row was backfilled during the repo cleanup. Not started: no worktree or branch yet.

## vmap-jit-recompiles-per-nautilus-batch-length
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1811
- issued: 2026-11-26
- session: shift worker 2026-11-26-pm2 (04ca20f9-79a0-4372-9b9b-1a21cf73502d)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/PyAutoFit/issues/1811#issuecomment-7204076931
- prompt: active/vmap_jit_recompiles_per_nautilus_batch_length.md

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
- repos:
  - autolens_profiling: feature/multi-galaxy-hard-pixelized
  - autolens_inference: feature/multi-galaxy-hard-pixelized
- coordination: autolens_profiling shared with multi-galaxy-hard-n40 (its profiling PR #541 merged; human override 2026-12-04). autolens_inference is added at phase 2; UNBLOCKED 2026-12-07: multi-galaxy-hard-n40's inference PR autolens_inference#78 merged (854e6f28) and the task closed (complete/2026/12/multi-galaxy-hard-n40.md)
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/548 (MERGED 2026-12-07, 68e6546c)
- next: phase 1 MERGED 2026-12-07 (autolens_profiling#548, 68e6546c; Pulse ingested). PHASE 2 RUNNING 2026-12-07: autolens_inference feature/multi-galaxy-hard-pixelized @7b7b1a5 pushed (no PR); delaunay N=35, rectangular N=37; draw-0 parity exact (16117.674 / 12885.123); log L at truth 23996.50 / 19935.50; laptop rect Nautilus pilot complete. Deviations: Nautilus n_batch 20 (n_batch 100 asked for a 59 GB allocation), af.NSS chunk_size 20. RAL worktree /mnt/ral/jnightin/inference/autolens_inference_wt/multi-galaxy-hard-pixelized (SETUP_OK, pin 2026.12.1.1), campaign mghpix_phase2, A100 only, 64gb, 16h cap, at most 3 GPUs: probe 421072 COMPLETED; NSS 421073_0/_1 baseline 500/50/5 del/rect, _2/_3 reference 250/125/d (resume segments expected); Nautilus 421076_0..3 (150 del, 150 rect, 500 del, 500 rect; %1 after the probe). Probe result gates the pixelized hybrid-NS runs (replacing GalileanNS, human 2026-12-07): Delaunay gradient agrees with small-step FD (35/35 parameters, 12/12 directions, max error 6e-8); rectangular does NOT (no plateau, 0/12 directions). RTU VARIANT 2026-12-07 (human): rectangular_rtu (RectangularRTUAdaptImage 35x35, kernel defaults, N=37, probe-only, no sampler legs) @45c7870, RAL SETUP_OK 45c7870; laptop log L truth 19927.262 / rect draw-0 12723.988; A100 probe 421079: forward 75.7 ms, value_and_grad 287 ms; at step 1e-8 AD matches FD on 37/37 parameters and 12/12 directions (worst 1.4e-5), plateau rule 31/37 and 4/12 (drift ~1e-2 from 3e-8 on mass directions); comment https://github.com/PyAutoLabs/autolens_profiling/issues/544#issuecomment-7482530099. Hybrid-NS pixelized candidates: delaunay, rectangular_rtu (not bilinear rectangular). On completion: hpc/sync pull, judge on mode, probe → hybrid-NS decision, export + Insight validate, /ship_workspace. Comment: https://github.com/PyAutoLabs/autolens_profiling/issues/544#issuecomment-7481558161 HYBRID NS 2026-12-07 (Science/development/galilean_ns, uncommitted): 421078 N=40 MGE validation (30 h, at it70 controller at caps, ~26 h est), 421080 delaunay (48 h segments, est 230-290 h total, R2 NaN early), 421082 rectangular_rtu CANCELLED by human (est ~700 h); bilinear rectangular not submitted (probe failed). Decide pixelized hybrid continuation from 421078's controller behaviour. GalileanNS mgh40 summary restored on RAL from autolens_inference 2632b94. STATUS 2026-12-08 10:20Z: NSS baseline 421073_0/_1 TIMEOUT at 16 h (checkpoint flushed); resume segments 421139 (del, afterany:421073_2) and 421140 (rect, afterany:421073_3) submitted via hpc/sync --campaign mghpix_phase2 (EXTRA_ARGS=--resume; held so af.NSS stays at 2 A100s). Nautilus 150 del 421076_0 COMPLETED in wrong mode (max log L 22803.6 vs truth 23996.5); 150 rect 421076_1 near its 16 h limit. Hybrid 421078 N=40 MGE it1780, maxL 26306 (truth 26338), dlogZ ~18 halving per ~100 it (~35 s/it); 421080 delaunay it110, ~680 s/it, ell_acc 0, maxL -3924.
- conflict-override: fixed-stage-problems-2a (human 2026-12-09, autolens_inference#81): adds new fixed-problem files under scripts/misc/searches/ and a figures field in export_inference_summary.py on feature/fixed-stage-problems-2a; file sets are disjoint
- tier: judge — merge mode: human /prm
- coordination: certified-solver-profiling (autolens_profiling#545) also works in autolens_profiling from 2026-12-06 (its brief, approved by the human in chat 2026-12-06, anticipated the shared repo); file sets are disjoint (point_source_image / cluster image-plane cells, _profile_cli point-solver flag, migration-map token)
- conflict-override: source-label-switching (human 2026-12-09, autolens_inference#79): starts now on its own branch feature/source-label-switching from main; both branches rewrite build_model_realistic in _multi_galaxy_hard.py, so whichever merges second rebases by hand; never push it to the RAL pixelized worktree

## interferometer-dirty-map-noise
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/724
- issued: 2026-12-03
- user-facing: true
- community: https://github.com/PyAutoLabs/.github/discussions/47
- status: filed
- prompt: active/interferometer_dirty_maps_noise_units.md
- repos:
  - PyAutoArray (no branch — filed, not started; primary; suggested feature/interferometer-dirty-map-noise)
  - PyAutoGalaxy (no branch — filed, not started)
  - PyAutoLens (no branch — filed, not started)
- next: /start_dev to plan and claim; reply to @HRSAstro in discussions/47 links this issue; companion draft draft/research/autoarray/interferometer_uv_sign_convention.md (blocked on reporter answers + human frame decision)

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

## results-library-p5c-dr1-census
- issue: https://github.com/PyAutoLabs/PyAutoCortex/issues/111
- issued: 2026-12-06
- session: shift worker 2026-12-08-pm (73d294a3-d3d3-4800-b8f6-dde9b0058bbb)
- status: awaiting-job
- prompt: active/results_library_p5c_dr1_census.md
- epic: results-library (phase 5c)
- note: Q49 (b) acted on in shift 2026-12-08-pm. 415560 died because the bundle lacked census.py (exit 2 masked by the trailing rm). Hardened census.sbatch.20261206 submitted via euclid_dr1 hpc/sync submit as RAL job 421193 (ral, 2 CPU, 24 h; PENDING; test-only start estimate ~2026-12-15). Logged as a Cortex euclid_dr1 note (a retired ledger lists no runs). No repo code change. https://github.com/PyAutoLabs/PyAutoCortex/issues/111#issuecomment-7519474255
- note2: 2026-12-10 421193 FAILED in 1 s (exit 127: compute nodes have no `tar`); 415560 had died on a bundle without census.py. Both unpacked on NFS ($TMPDIR=/mnt/ral/jnightin/tmp). census.sbatch.20261210 unpacks with the venv Python into node-local /tmp; resubmitted via euclid_dr1 hpc/sync submit as RAL job 421681 (ral, 2 CPU, 24 h), RUNNING on compute-10-4 from 17:12Z: imports ok, 562 tiles resolved, 1,559 index roots. README_2026-12-10.md in Science/scratch/results_library_p5c_census/
- next: once `sacct -j 421681` shows COMPLETED, run shape steps 3–4 (pull census/ + index/, README, af.export.verify, cortex library euclid_dr1); if it failed, read census.421681.err first
- tier: supervised — merge mode: human /prm

## rectangular-mesh-coverage
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/725
- issued: 2026-12-08
- session: shift worker 2026-12-08-pm (64c24d03-e085-44c1-9c06-39148c5678fc)
- status: research (offline, in the science project Science/development/adapt_snr_cap; no claim/worktree, no library or workspace edits)
- prompt: active/adaptive_rectangular_meshes_repeat_the_adapt_ima_s1_offline_rectangular_mesh_coverage.md
- epic: adaptive-rectangular-meshes-repeat-the-adapt-ima (slice 1 of 3)
- tier: supervised — merge mode: none (research page for the human to judge; no PR)

## rectangular-fit-arms
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/725
- issued: 2026-12-08
- session: shift worker 2026-12-08-pm (292fd36e-0fd0-4340-95f8-19df786c9213)
- status: parked (waiting on slice 1's arms question on PyAutoArray#725; no edits made)
- prompt: active/adaptive_rectangular_meshes_repeat_the_adapt_ima_s2_rectangular_fit_arms_prepared_not.md
- epic: adaptive-rectangular-meshes-repeat-the-adapt-ima (slice 2 of 3)
- tier: supervised — merge mode: none (local commits in Science/development/adapt_snr_cap, no remote; no PR)

## route-a-star-selection-wfc3-ir
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/97
- issued: 2026-12-08
- session: shift worker 2026-12-08-pm (0bc258fa-6c8f-400f-87ad-04aec3d999ce)
- status: awaiting-input (parked before the first edit: point-source reference for the IR star test; question on the issue)
- prompt: active/route_a_star_selection_on_wfc3_ir.md
- tier: supervised — merge mode: auto-merge on green if the Witness passes after a merge slot

## source-label-switching
- issue: https://github.com/PyAutoLabs/autolens_inference/issues/79
- issued: 2026-12-09
- session: Claude Code desktop (this session)
- status: awaiting-merge
- workspace-pr: https://github.com/PyAutoLabs/autolens_inference/pull/80 (opened 2026-12-09, b84cd4b; merge mode human /prm)
- prompt: active/source_label_switching_in_multi_galaxy_hard.md
- worktree: /home/jammy/Code/PyAutoLabs-wt/source-label-switching
- repos:
  - autolens_inference: feature/source-label-switching
- coordination: autolens_inference shared with multi-galaxy-hard-pixelized and nautilus-ring-latent-placement by human override 2026-12-09 (was queued in planned.md); pixelized also rewrites build_model_realistic, second to merge rebases
- conflict-override: fixed-stage-problems-2a (human 2026-12-09, autolens_inference#81): adds new fixed-problem files under scripts/misc/searches/ and a figures field in export_inference_summary.py on feature/fixed-stage-problems-2a; file sets are disjoint
- tier: judge — merge mode: human /prm (effective level supervised)

## cluster-tutorial-timing
- issue: https://github.com/PyAutoLabs/autolens_workspace_developer/issues/148
- issued: 2026-12-10
- session: Claude Code desktop (Opus 5.5)
- status: awaiting-merge
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_developer/pull/149
- worktree: /home/jammy/Code/PyAutoLabs-wt/cluster-tutorial-timing
- repos:
  - autolens_workspace_developer: feature/cluster-tutorial-timing
- prompt: active/cluster_usability_p4a_slow_path_timings.md
- coordination: shares autolens_workspace_developer with pyautolens-ii-case-studies (#147), human approved 2026-12-10; disjoint files (new cluster_tutorial_timing/ only)
- epic: cluster-usability (phase 4a)
- next: human /prm on autolens_workspace_developer#149; then pick the 4b fix (draft/feature/autolens/cluster_usability_p4b_critical_curve_speed.md)
- tier: judge — merge mode: human /prm

## cluster-critical-curve-speed
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/842
- issued: 2026-12-10
- session: Claude Code desktop (Opus 5.5)
- status: library-dev
- worktree: /home/jammy/Code/PyAutoLabs-wt/cluster-critical-curve-speed
- repos:
  - PyAutoGalaxy: feature/cluster-critical-curve-speed
  - PyAutoLens: feature/cluster-critical-curve-speed
- prompt: active/cluster_usability_p4b_critical_curve_speed.md
- epic: cluster-usability (phase 4b; human chose fix 1, one Hessian per figure, 2026-12-10)
- next: reference outputs, LensCalc Hessian reuse + combined plot helper, bit-identity check, re-time with the 4a harness; then ship_library; file 4c (autolens_profiling + Pulse)
- tier: judge — merge mode: human /prm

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

## campaign-per-stage-status-root
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1846
- issued: 2026-12-10
- session: shift worker 2026-12-10-pm (b4ce5720)
- status: awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1847
- worktree: /home/jammy/Code/PyAutoLabs-wt/campaign-per-stage-status-root
- prompt: active/campaign_per_stage_status_root.md
- repos:
  - PyAutoFit: feature/campaign-per-stage-status-root

## no-run-cluster-visualization
- issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/384
- issued: 2026-12-10
- session: shift worker 2026-12-10-pm (5f570a1d)
- status: awaiting-merge
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/385
- tier: glance — decision-taken (shipped on the CI retime 200.1s; local witness run hit 300s on a loaded laptop) → human /prm
- worktree: /home/jammy/Code/PyAutoLabs-wt/no-run-cluster-visualization
- prompt: active/maint_no_run_autolens_workspace_test_cluster_visualization.md
- repos:
  - autolens_workspace_test: feature/no-run-cluster-visualization

## rectangular-coverage-reconstructions
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/725
- issued: 2026-12-10
- session: shift worker 2026-12-10-pm (ee433db1-fd64-4789-9a4b-32d567e9c8fc)
- status: research (offline, in the science project Science/development/adapt_snr_cap; local commits, no remote; no claim/worktree, no library or workspace edits)
- prompt: active/adaptive_rectangular_meshes_coverage_page_source_reconstructions.md
- epic: adaptive-rectangular-meshes-repeat-the-adapt-ima (follow-up to slice 1)
- tier: supervised — merge mode: none (research page for the human to judge; no PR)

## ep-workspace-unpark
- issue: https://github.com/PyAutoLabs/autofit_workspace/issues/187
- issued: 2026-12-10
- session: shift worker 2026-12-10-pm (c29eec69-6559-4e29-a36e-4538f4cb72ac)
- status: awaiting-review
- worktree: /home/jammy/Code/PyAutoLabs-wt/ep-workspace-unpark
- repos:
  - autofit_workspace: feature/ep-workspace-unpark
- prompt: active/maint_no_run_autofit_workspace_features_expectation_propagation_py.md
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace/pull/188
- next: human /prm (decision-taken: un-park while workspace_test EP entries and PyAutoFit#1332 stay open)
- tier: supervised — merge mode: human /prm

## brain-board-deploy-retry
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/850
- issued: 2026-12-10
- session: shift worker 2026-12-10-pm (de8c3289-b724-4563-9eae-5321c725b31d)
- status: library-dev
- worktree: ~/Code/PyAutoLabs-wt/brain-board-deploy-retry
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/851
- prompt: active/maint_ci_pyautobrain_brain_board.md
- repos:
  - PyAutoBrain: feature/brain-board-deploy-retry

## array-in-collection-json-reload
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1848
- issued: 2026-12-10
- session: shift worker 2026-12-10-pm (820b6728)
- status: library-dev
- worktree: /home/jammy/Code/PyAutoLabs-wt/array-in-collection-json-reload
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1849
- prompt: active/array_in_collection_dropped_on_model_json_reload.md
- repos:
  - PyAutoFit: feature/array-in-collection-json-reload
