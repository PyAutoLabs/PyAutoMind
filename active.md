
## sersic-cse-qr
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/776
- issued: 2026-11-29
- session: claude-code local (desktop Code tab), claude --resume 2e178117-4431-464d-9817-017634962bbe
- status: library-dev
- worktree: ~/Code/PyAutoLabs-wt/sersic-cse-qr
- prompt: active/sersic_family_cse_deflections_disagree_between_n.md
- coordination: shares PyAutoGalaxy with piemass-e0-exact, jax-trace-mass-profiles (human-approved parallel run 2026-11-29; different files, merge order sersic-cse-qr → piemass-e0-exact → jax-trace-mass-profiles, later PRs rebase)
- repos:
  - PyAutoGalaxy: feature/sersic-cse-qr
- tier: judge — merge mode: human /prm (effective level supervised)

## piemass-e0-exact
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/777
- issued: 2026-11-29
- session: claude-code local (desktop Code tab), claude --resume 2e178117-4431-464d-9817-017634962bbe
- status: library-dev
- worktree: ~/Code/PyAutoLabs-wt/piemass-e0-exact
- prompt: active/piemass_dpiemassb0_meaningful_ell_comps_gradient.md
- coordination: shares PyAutoGalaxy with sersic-cse-qr, jax-trace-mass-profiles (human-approved parallel run 2026-11-29; different files, merge order sersic-cse-qr → piemass-e0-exact → jax-trace-mass-profiles, later PRs rebase)
- repos:
  - PyAutoGalaxy: feature/piemass-e0-exact
- tier: judge — merge mode: human /prm (effective level supervised)

## jax-trace-mass-profiles
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/778
- issued: 2026-11-29
- session: claude-code local (desktop Code tab), claude --resume 2e178117-4431-464d-9817-017634962bbe
- status: library-dev
- worktree: ~/Code/PyAutoLabs-wt/jax-trace-mass-profiles
- prompt: active/make_the_six_jax_untraceable_mass_profiles.md
- coordination: shares PyAutoGalaxy with sersic-cse-qr, piemass-e0-exact (human-approved parallel run 2026-11-29; different files, merge order sersic-cse-qr → piemass-e0-exact → jax-trace-mass-profiles, later PRs rebase)
- repos:
  - PyAutoGalaxy: feature/jax-trace-mass-profiles
- tier: judge — merge mode: human /prm (effective level supervised)

## maintenance-out-of-tier-findings
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/767
- issued: 2026-11-29
- session: claude-code local (desktop Code tab), session ac24e905-02cf-416c-8232-0d02b9df136e
- status: library-shipped, awaiting-merge
- worktree: ~/Code/PyAutoLabs-wt/maintenance-out-of-tier-findings
- prompt: active/maintenance_brief_silently_drops_out_of_tier_findings.md
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/768
- witness: passed 2026-11-29 on a live preview (29 read = 0 filed + 4 skipped + 25 out of tier)
- repos:
  - PyAutoBrain: feature/maintenance-out-of-tier-findings
- epic: autonomous-orchestrators
- tier: glance — merge mode: auto-merge on green if the Witness passes (effective level supervised); this run stops at PR-open for the human's /prm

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
