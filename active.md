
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

## maint-escapes-interferometer-pixelization
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/721
- issued: 2026-11-29
- session: shift worker 2026-11-29-pm (9ae1d7fb-2eb7-450b-ae55-b0c5b43ff9c2)
- status: workspace-shipped, awaiting-merge (glance: close-out runs the Witness and merges on green)
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/726
- worktree: ~/Code/PyAutoLabs-wt/maint-escapes-interferometer-pixelization
- repos:
  - autolens_workspace: feature/maint-escapes-interferometer-pixelization
- prompt: active/maint_escapes_autolens_workspace_scripts_interferometer_features_p.md
- coordination: shift 2026-11-29-pm runs maint_escapes_autolens_workspace_scripts_interferometer_features_{a,l,m,p} in parallel on autolens_workspace; each edits one disjoint likelihood_function.py on its own branch
- tier: glance — effective level: supervised; merge mode: auto-merge on green if the Witness passes after a merge slot

## maintenance-scope-review
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/769
- issued: 2026-11-29
- session: claude-code local (desktop Code tab)
- status: research — plan approved by the human 2026-11-29; slices M1–M8 filed as drafts; awaiting human close
- prompt: active/fable_review_maintenance_orchestrator_scope.md
- summary: |
    Review and sliced plan in Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md (copied into the issue). No repo claims: the review edits no repository.
- tier: judge — merge mode: human /prm (effective level supervised)

## maintenance-cli-noise-plan
- issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/380
- issued: 2026-11-29
- session: claude-code remote (claude.ai/code session_016nhQ8P9CQaW7Hy1BGZEhwk)
- status: research — plan approved by the human 2026-11-29; build slices M7a–M7d filed as drafts; awaiting human close
- prompt: active/maintenance_m7_cli_noise_findings_plan.md
- note: plan only, no repo claim/worktree. Slices: draft/feature/pyautoheart/maintenance_m7a_unit_warnings_capture.md, draft/feature/pyautohands/maintenance_m7b_smoke_warnings_capture.md, draft/feature/pyautoheart/maintenance_m7c_noise_board_block.md, draft/feature/pyautobrain/maintenance_m7d_noise_source.md
- tier: judge — effective level: supervised; merge mode: human /prm

## profiles-declare-once-s3-fixed
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/789
- issued: 2026-11-29
- session: Claude Code remote (https://claude.ai/code/session_016nhQ8MKv32GLaxLF2aste1)
- location: remote session clone /home/user/PyAutoGalaxy (no task worktree)
- status: library-shipped, awaiting-merge
- repos:
  - PyAutoGalaxy: feature/profiles-declare-once-s3-fixed
- prompt: active/pyautogalaxy_profiles_declare_each_profile_once_s3_sph_and_fixed_parameter.md
- epic: pyautogalaxy-profiles-declare-each-profile-once
- commit: PyAutoGalaxy e1ad3f56 on feature/profiles-declare-once-s3-fixed
- validation: identity golden unchanged; numeric compare 0 (NumPy+JAX) vs baseline on 6779e480; test_derive passed (one Parameters section per derived class); full test_autogalaxy 2528 passed, 11 skipped; PyAutoLens 1161 passed against branch; public-names CLEAN; Heart dev-ship GREEN
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/790
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/790
- next: auto-merge on green (glance, Witness passed) via /prm, then slice 4 (radial functions; judge tier)
- tier: glance — merge mode: auto-merge on green if the Witness passes

## maintenance-census-fresh-pass
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/778
- issued: 2026-11-29
- session: claude-code remote (claude.ai/code session_016nhQ8P9CQaW7Hy1BGZEhwk)
- status: library-shipped, awaiting-merge (human /prm)
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/779
- location: cloud session checkout (no ~/Code worktree)
- repos:
  - PyAutoBrain: claude/maintenance-scope-round-2-2lh8mu
- prompt: active/maintenance_m2b_census_fresh_pass_glance.md
- summary: |
    Brain half of M2 (plan approved 2026-11-29 with "do that fresh pass"). Heart half merged as PyAutoHeart#384.
- tier: judge — effective level: supervised; merge mode: human /prm

## maintenance-unit-warnings-capture
- issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/385
- issued: 2026-11-29
- session: claude-code remote (claude.ai/code session_016nhQ8P9CQaW7Hy1BGZEhwk)
- status: library-shipped, awaiting-merge (human /prm)
- library-pr: https://github.com/PyAutoLabs/PyAutoHeart/pull/386
- location: cloud session checkout (no ~/Code worktree)
- repos:
  - PyAutoHeart: claude/maintenance-scope-round-2-2lh8mu
- prompt: active/maintenance_m7a_unit_warnings_capture.md
- summary: |
    M7a of the CLI-noise plan (PyAutoHeart#380). Plan approved 2026-11-29.
- tier: judge — effective level: supervised; merge mode: human /prm

## maintenance-dependency-cap-drift
- issue: https://github.com/PyAutoLabs/PyAutoDNA/issues/9
- issued: 2026-11-29
- session: claude-code remote (claude.ai/code session_016nhQ8P9CQaW7Hy1BGZEhwk)
- status: library-shipped, awaiting-merge (M5a human /prm; M5b pending on PyAutoBrain after M6)
- library-pr: https://github.com/PyAutoLabs/PyAutoDNA/pull/10
- location: cloud session checkout (no ~/Code worktree)
- repos:
  - PyAutoDNA: claude/maintenance-scope-round-2-2lh8mu
- prompt: active/maintenance_m5_dependency_cap_drift_findings.md
- summary: |
    Slice M5. Plan approved 2026-11-29 (exemption seed and library/organ scope approved). M5a (DNA caps.json) building; M5b (Brain hygiene deps reads it) follows M6 in the Brain queue.
- tier: judge — effective level: supervised; merge mode: human /prm
