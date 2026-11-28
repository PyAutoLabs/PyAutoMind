
## delaunaynn-barycentric-fallback
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/722
- issued: 2026-11-28
- session: claude-code desktop (session ID unavailable)
- status: library-dev
- prompt: active/delaunaynn_barycentric_fallback_for_failed_rows.md
- worktree: ~/Code/PyAutoLabs-wt/delaunaynn-barycentric-fallback
- repos:
  - PyAutoArray: feature/delaunaynn-barycentric-fallback
- tier: supervised — merge mode: human /prm

## autonomous-orchestrators-p4c
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/574
- issued: 2026-11-04
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session
- status: human-ops (pilot run; no worktree — briefs land in PyAutoMind/batches/ by the human)
- prompt: active/autonomous_orchestrators_p4c_pilot_run.md
- epic: autonomous-orchestrators (phase 4c of 4a–4c)
- pre-check: open shadow tick on system python3.10, minimal env — 6 notify proposals, 0 spawns (2026-11-04)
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

## maint-docstrings-al-point-source-fluxes
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/706
- issued: 2026-11-28
- session: shift worker 2026-11-28-pm (7eeefe0f-1863-404e-9be4-8fa273c3850b)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/autolens_workspace/issues/706#issuecomment-7241268868
- prompt: active/maint_docstrings_autolens_workspace_scripts_point_source_features.md
- note: no repo claim, branch or worktree yet. autolens_workspace held by cluster-solver-grid-default (#704, human chat; edits scripts/cluster/* only, no file overlap). Fix is one text edit: merge the two trailing docstrings at fluxes.py lines 271-282.
- next: on "allow sharing" (or once #704 releases the claim) branch feature/maint-docstrings-al-point-source-fluxes from the plan in the issue body
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot

## maint-escapes-al-imaging-llp
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/710
- issued: 2026-11-28
- session: shift worker 2026-11-28-pm2 (77528d30)
- status: pr-open
- worktree: ~/Code/PyAutoLabs-wt/maint-escapes-al-imaging-llp
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/715
- prompt: active/maint_escapes_autolens_workspace_scripts_imaging_features_linear_l.md
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot
- repos:
  - autolens_workspace: feature/maint-escapes-al-imaging-llp

## maint-escapes-al-imaging-mge
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/711
- issued: 2026-11-28
- session: shift worker 2026-11-28-pm2 (b9acd709-9d33-41c2-b141-657a6571eab7)
- status: workspace-shipped, awaiting-merge
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/714
- worktree: /home/jammy/Code/PyAutoLabs-wt/maint-escapes-al-imaging-mge
- repos:
  - autolens_workspace: feature/maint-escapes-al-imaging-mge
- prompt: active/maint_escapes_autolens_workspace_scripts_imaging_features_multi_ga.md
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot

## maint-escapes-al-imaging-potcorr
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/712
- issued: 2026-11-28
- session: shift worker 2026-11-28-pm2 (77f3cbb5-6f3f-4765-a05c-f87e5b0bd33a)
- status: pr-open
- worktree: ~/Code/PyAutoLabs-wt/maint-escapes-al-imaging-potcorr
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/716
- prompt: active/maint_escapes_autolens_workspace_scripts_imaging_features_advanced.md
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot
- repos:
  - autolens_workspace: feature/maint-escapes-al-imaging-potcorr

## maint-escapes-al-imaging-pixelization
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/713
- issued: 2026-11-28
- session: shift worker 2026-11-28-pm2 (c65412a1-b3ad-4368-bf6c-3393d692bf10)
- status: pr-open
- worktree: /home/jammy/Code/PyAutoLabs-wt/maint-escapes-al-imaging-pixelization
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/717
- repos:
  - autolens_workspace: feature/maint-escapes-al-imaging-pixelization
- prompt: active/maint_escapes_autolens_workspace_scripts_imaging_features_pixeliza.md
- coordination: shares autolens_workspace with the shift 2026-11-28-pm2 siblings maint_escapes_autolens_workspace_scripts_imaging_features_advanced, maint_escapes_autolens_workspace_scripts_imaging_features_linear_l and maint_escapes_autolens_workspace_scripts_imaging_features_multi_ga (one file each, no overlap)
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot
