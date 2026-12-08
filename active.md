
## profile-prior-constant-cosmology
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/839
- issued: 2026-12-08
- session: Claude Code desktop (Opus 5.5), health chat
- status: library-shipped, awaiting-merge
- worktree: ~/Code/PyAutoLabs-wt/profile-prior-constant-cosmology
- prompt: active/profile_prior_configs_make_cosmology_and_redshif.md
- repos:
  - PyAutoGalaxy: feature/profile-prior-constant-cosmology
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/841
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/841
- tier: judge — merge mode: human /prm
- heart-red-override: human 2026-12-08 (health chat), answered "Override for both" to "Authorize the development-only Heart RED override for these two tasks? It allows commit, push and opening PRs only; merging still needs a separate /prm with green checks, and no release." RED reasons: "release validation FAILED (stage integrate)"; "PyAutoHeart/workflows/Release Integrate: failure"; "Release validation: NOT release_ready — v2026.12.7.1.dev91701 profile=release". Gates: PyAutoGalaxy 2817 passed, 3 skipped (guard test + witness prior_count==5 added); PyAutoLens 1332 passed, 1 xfailed; autolens_workspace smoke 4/4 scripts exit 0; review none recorded.

## sensitivity-test-mode-grid
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1830
- issued: 2026-12-08
- session: Claude Code desktop (Opus 5.5), health chat
- status: library-shipped, awaiting-merge
- worktree: ~/Code/PyAutoLabs-wt/sensitivity-test-mode-grid
- prompt: active/sensitivity_mapping_scripts_need_a_fast_test.md
- repos:
  - PyAutoFit: feature/sensitivity-test-mode-grid
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1832
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1832
- tier: judge — merge mode: human /prm
- heart-red-override: human 2026-12-08 (health chat), answered "Override for both" to "Authorize the development-only Heart RED override for these two tasks? It allows commit, push and opening PRs only; merging still needs a separate /prm with green checks, and no release." RED reasons: "release validation FAILED (stage integrate)"; "PyAutoHeart/workflows/Release Integrate: failure"; "Release validation: NOT release_ready — v2026.12.7.1.dev91701 profile=release". Gates: PyAutoFit 4446 passed, 2 skipped, 1 xfailed (6 new test_mode tests); release-profile runs of all autolens_workspace sensitivity scripts exit 0 (group 3x3 596 s, imaging 260 s on laptop); review none recorded.

## colab-latest-release-branch
- issue: https://github.com/PyAutoLabs/PyAutoHands/issues/350
- issued: 2026-12-08
- session: Claude Code desktop (Opus 5.5)
- status: library-shipped, awaiting-merge
- worktree: ~/Code/PyAutoLabs-wt/colab-latest-release-branch
- library-pr: https://github.com/PyAutoLabs/PyAutoHands/pull/351
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1831
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/840
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/915
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1831
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/840
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/915
- note: `latest-release` created at 2026.12.3.1 in the 7 workspaces 2026-12-08 (29 linked notebooks verified); library PRs safe to merge; 21 backlog bump PRs to close (human OK pending)
- prompt: active/colab_bump_prs_without_manual_merge.md
- heart-ack: RED at the start_dev door 2026-12-08 (release validation failed at integrate; PyAutoPulse dashboard); human development-only override ("Override and plan")
- repos:
  - PyAutoHands: feature/colab-latest-release-branch
  - PyAutoFit: feature/colab-latest-release-branch
  - PyAutoGalaxy: feature/colab-latest-release-branch
  - PyAutoLens: feature/colab-latest-release-branch
- conflict-override: profile-prior-constant-cosmology, sensitivity-test-mode-grid (human 2026-12-08, health chat: "Override, run alongside"): those edit PyAutoGalaxy config/priors and PyAutoFit autofit/non_linear/grid/sensitivity only; this task's PyAutoFit/PyAutoGalaxy edits are docs-only (README.md, docs/, paper/)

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
- tier: judge — merge mode: human /prm
- coordination: certified-solver-profiling (autolens_profiling#545) also works in autolens_profiling from 2026-12-06 (its brief, approved by the human in chat 2026-12-06, anticipated the shared repo); file sets are disjoint (point_source_image / cluster image-plane cells, _profile_cli point-solver flag, migration-map token)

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
- next: once `sacct -j 421193` shows COMPLETED, a ral-lane shift runs shape steps 3–4 (pull census/ + index/, README, af.export.verify, cortex library euclid_dr1); if it failed, read census.421193.err first
- tier: supervised — merge mode: human /prm

## rectangular-mesh-coverage
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/725
- issued: 2026-12-08
- session: shift worker 2026-12-08-pm (64c24d03-e085-44c1-9c06-39148c5678fc)
- status: research (offline, in the science project Science/development/adapt_snr_cap; no claim/worktree, no library or workspace edits)
- prompt: active/adaptive_rectangular_meshes_repeat_the_adapt_ima_s1_offline_rectangular_mesh_coverage.md
- epic: adaptive-rectangular-meshes-repeat-the-adapt-ima (slice 1 of 3)
- tier: supervised — merge mode: none (research page for the human to judge; no PR)

## local-weight-deficit-detector-angle
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/91
- issued: 2026-12-08
- session: shift worker 2026-12-08-pm (69548298-3e52-45bb-87c6-438e9bcb72f3)
- status: awaiting-review
- worktree: ~/Code/PyAutoLabs-wt/local-weight-deficit-detector-angle
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/92
- prompt: active/local_weight_deficit_cannot_see_detector_column.md
- next: human decides (1) accept witness 0.786 vs band 0.82±0.02 or bilinear, (2) keep/revert bits 336 (issue #91 comment); then /prm
- repos:
  - PyAutoReduce: feature/local-weight-deficit-detector-angle
- heart-ack:
  - [red] release validation FAILED (stage integrate)
- tier: glance (effective supervised) — merge mode: auto-merge on green if the Witness passes after a merge slot
## record-calibration-state
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/93
- issued: 2026-12-08
- session: shift worker 2026-12-08-pm (d7e5a905-9441-4556-9ad6-93993151e13c)
- status: awaiting-review
- worktree: ~/Code/PyAutoLabs-wt/record-calibration-state
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/94
- prompt: active/record_the_calibration_state_and_exposure_facts.md
- next: human accepts key name acquire.exposure_facts (vs acquire.exposures as dicts) — PR is decision-taken; then /prm
- repos:
  - PyAutoReduce: feature/record-calibration-state
- heart-ack:
  - [red] release validation FAILED (stage integrate)
- tier: glance (effective supervised) — merge mode: auto-merge on green if the Witness passes after a merge slot

## rectangular-fit-arms
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/725
- issued: 2026-12-08
- session: shift worker 2026-12-08-pm (292fd36e-0fd0-4340-95f8-19df786c9213)
- status: parked (waiting on slice 1's arms question on PyAutoArray#725; no edits made)
- prompt: active/adaptive_rectangular_meshes_repeat_the_adapt_ima_s2_rectangular_fit_arms_prepared_not.md
- epic: adaptive-rectangular-meshes-repeat-the-adapt-ima (slice 2 of 3)
- tier: supervised — merge mode: none (local commits in Science/development/adapt_snr_cap, no remote; no PR)

## residual-sky-pedestal-noise
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/95
- issued: 2026-12-08
- session: shift worker 2026-12-08-pm (90673262-ca85-4287-8b16-49bf3e90cae9)
- status: library-shipped, awaiting-merge
- worktree: ~/Code/PyAutoLabs-wt/residual-sky-pedestal-noise
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/96
- prompt: active/residual_sky_pedestal_enters_the_hst_noise.md
- next: decision-taken (global blank-sky median sky; applied in empirical + ivm) -> human /prm; witness 1.0047/1.0066/1.0057 <= 1.01
- repos:
  - PyAutoReduce: feature/residual-sky-pedestal-noise
- heart-ack:
  - [red] release validation FAILED (stage integrate)
  - [yellow] PyAutoFit: open PR 11d old
  - [yellow] PyAutoGalaxy: open PR 11d old
  - [yellow] PyAutoLens: open PR 11d old
- tier: glance (effective supervised) — merge mode: auto-merge on green if the Witness passes after a merge slot

## route-a-star-selection-wfc3-ir
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/97
- issued: 2026-12-08
- session: shift worker 2026-12-08-pm (0bc258fa-6c8f-400f-87ad-04aec3d999ce)
- status: awaiting-input (parked before the first edit: point-source reference for the IR star test; question on the issue)
- prompt: active/route_a_star_selection_on_wfc3_ir.md
- tier: supervised — merge mode: auto-merge on green if the Witness passes after a merge slot

## source-clumps-robust-scale
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/726
- issued: 2026-12-08
- session: shift worker 2026-12-08-pm (40b6340c)
- status: library-shipped, awaiting-merge
- worktree: ~/Code/PyAutoLabs-wt/source-clumps-robust-scale
- prompt: active/source_clumps_robust_scale.md
- repos:
  - PyAutoArray: feature/source-clumps-robust-scale
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/727
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/727
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot
- heart-ack:
  - [red] release validation FAILED (stage integrate)
  - [yellow] PyAutoFit: open PR 11d old
  - [yellow] PyAutoGalaxy: open PR 11d old
  - [yellow] PyAutoLens: open PR 11d old

## nufft-non-square-pixel-scales
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/728
- session: shift worker 2026-12-08-pm (97e14086)
- status: awaiting-review
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/729
- worktree: ~/Code/PyAutoLabs-wt/nufft-non-square-pixel-scales
- prompt: active/nufft_non_square_pixel_scales.md
- tier: supervised — merge mode: auto-merge on green if the Witness passes after a merge slot (shift merge-cap 0)
- repos:
  - PyAutoArray: feature/nufft-non-square-pixel-scales

## epsf-local-background
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/98
- issued: 2026-12-08
- session: shift worker 2026-12-08-pm (04c89281-1ea1-4cc0-a6cb-762a13eb9b73)
- status: awaiting-review
- worktree: ~/Code/PyAutoLabs-wt/epsf-local-background
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/99
- next: human decides the stellar size cut (decision-taken: method + ring median -5.9e-5 of peak, negative) at /prm
- prompt: active/subtract_a_local_background_from_epsf_star.md
- repos:
  - PyAutoReduce: feature/epsf-local-background
- heart-ack:
  - [red] release validation FAILED (stage integrate)
  - [yellow] PyAutoFit: open PR 11d old
  - [yellow] PyAutoGalaxy: open PR 11d old
  - [yellow] PyAutoLens: open PR 11d old
- tier: glance (effective supervised) — merge mode: auto-merge on green if the Witness passes after a merge slot
## targetspec-final-scale
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/100
- issued: 2026-12-08
- session: shift worker 2026-12-08-pm (a23a9d4b-c7b7-43d3-b4ce-eb66f8a25572)
- status: awaiting-review
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/101
- next: close-out runs the witness (TestFinalScaleResolution), waits for CI, merges on green after siblings #92/#94/#96/#99
- worktree: ~/Code/PyAutoLabs-wt/targetspec-final-scale
- prompt: active/targetspec_final_scale_ignores_the_instrument_s.md
- repos:
  - PyAutoReduce: feature/targetspec-final-scale
- heart-ack:
  - [red] release validation FAILED (stage integrate)
  - [yellow] PyAutoFit: open PR 11d old
  - [yellow] PyAutoGalaxy: open PR 11d old
  - [yellow] PyAutoLens: open PR 11d old
- tier: glance (effective supervised) — merge mode: auto-merge on green if the Witness passes after a merge slot
