
## dpie-hessian-off-centre
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/823
- issued: 2026-12-02
- session: claude-code desktop (WSL), Opus 5.5
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/827
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/827
- worktree: /home/jammy/Code/PyAutoLabs-wt/dpie-hessian-off-centre
- repos:
  - PyAutoGalaxy: feature/dpie-hessian-off-centre
- prompt: active/dpie_pie_analytical_hessian_nan_at_off_centre_points.md
- coordination: human approved 2026-12-02 parallel PyAutoGalaxy work with nfw-shear-foci, power-law-broken-ell-comps-jax, chameleon-precision, power-law-broken-high-ellipticity (no shared files)
- next: human /prm on PyAutoGalaxy#827 (judge tier); combined smoke pending
- tier: supervised — merge mode: human /prm

## nfw-shear-foci
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/824
- issued: 2026-12-02
- session: claude-code desktop (WSL), Opus 5.5
- status: library-dev
- worktree: /home/jammy/Code/PyAutoLabs-wt/nfw-shear-foci
- repos:
  - PyAutoGalaxy: feature/nfw-shear-foci
- prompt: active/nfw_elliptical_analytic_shear_wrong_at_foci.md
- coordination: human approved 2026-12-02 parallel PyAutoGalaxy work with dpie-hessian-off-centre, power-law-broken-ell-comps-jax, chameleon-precision, power-law-broken-high-ellipticity (no shared files)
- next: shear from the Keeton Jacobian for xi < 2, HK24 beyond; witness at the foci
- tier: supervised — merge mode: human /prm

## power-law-broken-ell-comps-jax
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/825
- issued: 2026-12-02
- session: claude-code desktop (WSL), Opus 5.5
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/828
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/828
- worktree: /home/jammy/Code/PyAutoLabs-wt/power-law-broken-ell-comps-jax
- repos:
  - PyAutoGalaxy: feature/power-law-broken-ell-comps-jax
- prompt: active/power_law_broken_ell_comps_not_traceable_under_jax.md
- coordination: human approved 2026-12-02 parallel PyAutoGalaxy work with dpie-hessian-off-centre, nfw-shear-foci, chameleon-precision, power-law-broken-high-ellipticity (no shared files)
- next: human /prm on PyAutoGalaxy#828 (judge tier), after #822 merges; combined smoke pending
- tier: supervised — merge mode: human /prm

## chameleon-precision
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/826
- issued: 2026-12-02
- session: claude-code desktop (WSL), Opus 5.5
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/829
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/829
- worktree: /home/jammy/Code/PyAutoLabs-wt/chameleon-precision
- repos:
  - PyAutoGalaxy: feature/chameleon-precision
- prompt: active/chameleon_far_field_precision_and_circular_clamp.md
- coordination: human approved 2026-12-02 parallel PyAutoGalaxy work with dpie-hessian-off-centre, nfw-shear-foci, power-law-broken-ell-comps-jax, power-law-broken-high-ellipticity (no shared files)
- next: human /prm on PyAutoGalaxy#829 (judge tier); combined smoke pending
- tier: supervised — merge mode: human /prm

## power-law-broken-high-ellipticity
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/821
- issued: 2026-12-02
- session: claude-code desktop (WSL), Opus 5.5
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/822
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/822
- worktree: /home/jammy/Code/PyAutoLabs-wt/power-law-broken-high-ellipticity
- repos:
  - PyAutoGalaxy: feature/power-law-broken-high-ellipticity
- prompt: active/power_law_broken_deflections_wrong_at_high_ellipticity.md
- next: human /prm on PyAutoGalaxy#822 (judge tier). Then queue #13/#14 (dPIE Hessian, NFW shear) can start.
- coordination: human approved 2026-12-02 parallel PyAutoGalaxy work with dpie-hessian-off-centre, nfw-shear-foci, power-law-broken-ell-comps-jax, chameleon-precision (no shared files)
- tier: supervised — merge mode: human /prm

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
- prompt: active/multi_galaxy_hard_n40_cell.md
- worktree: /home/jammy/Code/PyAutoLabs-wt/multi-galaxy-hard-n40
- repos:
  - PyAutoPulse: feature/multi-galaxy-hard-n40
  - autolens_profiling: feature/multi-galaxy-hard-n40
  - autolens_inference: feature/multi-galaxy-hard-n40
  - PyAutoInsight: feature/multi-galaxy-hard-n40
- coordination: autolens_inference shared with nautilus-ring-latent-placement (human override 2026-12-02); this task adds new multi_galaxy_hard files only
- next: phase 2 RAL legs submitted 2026-12-02 from RAL worktree profiling/autolens_profiling_wt/multi-galaxy-hard-n40 @ f27ac3a0 (pin PyAuto_2026.12.1.1): CPU array 419755 (ral), A100 419756 (gpu). On completion: hpc/sync pull (task-worktree sync.conf), copy output/mgh_p2/results into results/, drop NOT_YET_MEASURED entry, build_catalogue --validate-with ../PyAutoPulse + build_dashboard, replace WALL_GUESS_S, /ship_workspace (after PyAutoPulse#99 merged), Pulse ingest. Then phase 3 (autolens_inference) and phase 4 (GalileanNS + Insight).
- tier: judge — merge mode: human /prm
