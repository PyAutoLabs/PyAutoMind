
## point-solver-evidence
- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/542
- issued: 2026-12-03
- session: claude-code desktop (WSL), ~/Science session 4f6384e2 (Opus 5.5)
- status: awaiting-review
- worktree: ~/Code/PyAutoLabs-wt/point-solver-evidence
- repos:
  - autolens_profiling: feature/point-solver-evidence
- prompt: active/point_solver_evidence_move_the_point_solver.md
- coordination: autolens_profiling shared with multi-galaxy-hard-n40 (human 2026-12-03: "Yes, share it"; override recorded on that entry)
- epic: cluster-pointsolver-speed (phase 1 of 2: evidence; then the PyAutoPulse Knowledge block)
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/543 (opened 2026-12-03)
- next: human /prm; then phase 2 (PyAutoPulse Knowledge block citing the merged commit); CPU timing (RAL 419805) as a follow-up PR
- tier: judge — merge mode: human /prm

## certified-point-solver
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/909
- issued: 2026-12-03
- session: claude-code desktop (WSL), ~/Science session 4f6384e2 (Opus 5.5)
- status: library-dev
- worktree: ~/Code/PyAutoLabs-wt/certified-point-solver
- repos:
  - PyAutoLens: feature/certified-point-solver
- prompt: active/certified_point_solver_port.md
- epic: cluster-pointsolver-speed (phase 1 of 3: PyAutoLens solver; then PyAutoLens wiring, autolens_workspace cluster scripts; later rename to PointSolver)
- note: merge gate: not before the final RAL validation run ral1 (point_solver_robust, jobs 419804 + 419932) is judged
- tier: judge — merge mode: human /prm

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
- conflict-override: multi-galaxy-hard-n40 (human 2026-12-02, autolens_profiling#540): adds new multi_galaxy_hard files in autolens_inference only
- tier: judge — merge mode: human /prm

## intake-memory-workspace-root
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/723
- issued: 2026-11-25
- status: issued
- prompt: active/intake_apply_crashes_on_memory_citations_when.md
- summary: |
    Filed 2026-11-25 from a Science session; the filing session skipped create_issue step 4, so this row was backfilled during the repo cleanup. Not started: no worktree or branch yet.

## group-subhalo-sensitivity
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/702
- issued: 2026-11-26
- session: shift worker 2026-11-26-pm2 (0f971892-bf2d-4ebe-8fb3-1d104ea7a79c)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/autolens_workspace/issues/702#issuecomment-7203769475
- prompt: active/group_subhalo_sensitivity.md
- note: no repo claim, branch or worktree yet. #701 merged 2026-11-27, so autolens_workspace is free. Q40 answered: Witness = deterministic injected-signal S/N map with vs without companions. Imaging half already done; its no_run.yaml entry is stale (runs in 18s under smoke).
- next: next shift resumes — branch feature/group-subhalo-sensitivity from the plan in the issue body, with the S/N-map Witness
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot

## group-los-halos
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/703
- issued: 2026-11-26
- session: shift worker 2026-11-26-pm2 (1f616415-9676-4136-a025-6e1195558fab)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/autolens_workspace/issues/703#issuecomment-7203799575
- prompt: active/group_los_halos.md
- note: no repo claim, branch or worktree yet. #701 merged 2026-11-27, so autolens_workspace is free; Q39 answered: build the plan in the issue body. Imaging half already done (02f19489). LOS halo must sit in `galaxies` (analysis drops other collections).
- next: next shift resumes — branch feature/group-los-halos and build the plan in the issue body
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot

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

## multi-galaxy-hard-n40
- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/540
- issued: 2026-12-02
- status: workspace-dev
- library-pr: https://github.com/PyAutoLabs/PyAutoPulse/pull/99
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/541 (MERGED 2026-12-03)
- prompt: active/multi_galaxy_hard_n40_cell.md
- worktree: /home/jammy/Code/PyAutoLabs-wt/multi-galaxy-hard-n40
- conflict-override: point-solver-evidence / point_solver_evidence_move_the_point_solver (human 2026-12-03: "Yes, share it"): the point-solver evidence move adds new files under autolens_profiling scripts/cluster/, truth files and results/notes/; multi-galaxy-hard-n40's autolens_profiling PR #541 is merged and its remaining steps are RAL runs and autolens_inference
- repos:
  - PyAutoPulse: feature/multi-galaxy-hard-n40
  - autolens_profiling: feature/multi-galaxy-hard-n40
  - autolens_inference: feature/multi-galaxy-hard-n40
  - PyAutoInsight: feature/multi-galaxy-hard-n40
- coordination: autolens_inference shared with nautilus-ring-latent-placement (human override 2026-12-02); this task adds new multi_galaxy_hard files only
- next: phase 1 PyAutoPulse#99 MERGED 2026-12-03 (443e33a2). Phase 2 MERGED: autolens_profiling#541 (b9bb627f, 2026-12-03); Pulse ingested it (197c6de, receipt ok). Phase 3 submitted 2026-12-03 09:30 UTC from RAL worktree inference/autolens_inference_wt/multi-galaxy-hard-n40 @ 1108b6b (campaign mgh40_phase3): 419780_0/1 Nautilus A100 live150/500, 419782 af.NSS A100, 419783 Nautilus ral CPU. Interim 12-03: 419780_0 (Nautilus live150) COMPLETED in a WRONG MODE (max log L -479,010 vs +26,338 at truth; Einstein radii ~5-6" vs 0.5-1.0"); live500 GPU/CPU look stuck the same; human decision 12-03: let all finish, decide the prior/rerun question afterwards. On completion: hpc/sync pull (PROJECT_NAME=autolens_inference_wt/multi-galaxy-hard-n40), export + Insight validate, /ship_workspace autolens_inference. 419782 af.NSS COMPLETED in the TRUE mode (max log L 26,349, log Z 26,103.7, 1.82M evals, 3.6 h). Phase 4 SUBMITTED 12-03 14:07: GalileanNS RAL job 419786 (A100, 40 h; Science/development/galilean_ns/galilean_ns_mgh40.py, hpc/sync push-submit; ~22.6 s/iteration, est. ~16 h). af.NSS settings scan SUBMITTED 12-03 21:33: RAL array 419965 (campaign mgh40_nss_scan, legs A-E,G,H,I, %3, 12 h each; autolens_inference 3cc161c); H (n_live 250, del 125, mcmc 40) is the log Z reference (baseline NSS only ~15.5 evals/new point at d=40). Before the inference PR: regenerate dashboard/ (export --check stale since 1108b6b). GalileanNS On completion: hpc/sync pull output from that folder, commit only its summary JSON to autolens_inference, Insight.
- tier: judge — merge mode: human /prm

## interferometer-dirty-map-noise
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/724
- issued: 2026-12-03
- user-facing: true
- community: https://github.com/PyAutoLabs/.github/discussions/47
- status: filed
- prompt: active/interferometer_dirty_maps_noise_units.md
- repos: PyAutoArray (primary), PyAutoGalaxy, PyAutoLens; suggested branch feature/interferometer-dirty-map-noise
- next: /start_dev to plan and claim; reply to @HRSAstro in discussions/47 links this issue; companion draft draft/research/autoarray/interferometer_uv_sign_convention.md (blocked on reporter answers + human frame decision)

## ep-scaling-community-48
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1823
- issued: 2026-12-03
- user-facing: true
- community: https://github.com/PyAutoLabs/.github/discussions/48
- status: filed (umbrella; each PR is its own /start_dev at pick-up)
- prompt: active/ep_scaling_community_48.md
- repos: PyAutoFit
- split: @mwiet opens PR 1a (name dedupe, item 3); maintainers do PR 1b (matrixabs NotADirectoryError typo + factor_step catch) and PRs 2-7, crediting the reporter; tag @mwiet to test each at scale
- next: PR 1b + PR 2 are XS/S and ready; PR 7 (batched factor_step) needs a human decision on the 2026-09-09 no-pool ruling; reply to @mwiet posted in discussions/48 links #1823

## noise-empirical-calibration
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/85
- issued: 2026-12-03
- session: Claude Code desktop (Opus 5.5); session ID unavailable
- status: library-shipped, workspace-pending
- worktree: ~/Code/PyAutoLabs-wt/noise-empirical-calibration
- repos:
  - PyAutoReduce: feature/noise-empirical-calibration
- prompt: active/the_hst_noise_map_applies_casertano_r.md
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/86
- heart: STALE at ship (PyAutoReduce not polled); human go-ahead 2026-12-03
- next: James /prm #86; then /start_workspace for autoreduce_workspace guides (noise_maps.py, hst_wfc3_ir/step_by_step.py, keck_nirc2/start_here.py)
- tier: judge — merge mode: human /prm

## worktree-activate-derive-libs
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/794
- issued: 2026-12-03
- session: Claude Code desktop (Opus 5.5); session ID unavailable
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/795
- worktree: ~/Code/PyAutoLabs-wt/worktree-activate-derive-libs
- repos:
  - PyAutoBrain: feature/worktree-activate-derive-libs
- prompt: active/worktree_activate_misses_reduce_library.md
- next: human /prm on PyAutoBrain#795 (judge); after merge regenerate existing bundles' activate.sh (noise-empirical-calibration first)
- tier: judge — merge mode: human /prm
