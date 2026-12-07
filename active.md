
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
- next: phase 1 MERGED 2026-12-07 by human /prm: autolens_profiling#548 (68e6546c; A100 rows delaunay 52.65 ms / vmap16 29.6 ms, rectangular 40.56 / 22.7 ms; grad/forward 1.66/1.70; FD hazard flagged as on existing pixelized rows). Pulse ingested it 10:32 UTC (c6af23d, receipt ok, 1672 lens records); pyauto-pulse check --offline OK. PHASE 2 (autolens_inference) UNBLOCKED: autolens_inference#78 merged, multi-galaxy-hard-n40 closed (complete/2026/12/multi-galaxy-hard-n40.md). Phase 2 next: worktree_add_repo multi-galaxy-hard-pixelized autolens_inference; GPU only (human 2026-12-04); Nautilus 150/500 kept as confirming legs under the N=40 finding "Nautilus does not scale to high N" (human 2026-12-07); af.NSS baseline 500/50/5 + a mcmc≈d reference leg; GalileanNS. Suggested before booking GalileanNS A100 time (not yet a human decision): small-step (1e-8..1e-6, truth-centred) FD gradient probe per the certified pixelized harness, since the profiling FD rule uses 1e-3/5e-4 steps. Follow-up: switch the pixelized A100 submits from provisional to measured walls.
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
- session: shift worker 2026-12-06-pm (e7e14635-8e93-4f6d-9c98-f296f7fc0302)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/PyAutoCortex/issues/111
- prompt: active/results_library_p5c_dr1_census.md
- epic: results-library (phase 5c)
- note: no claim/worktree, no repo code change. RAL unreachable from the shift (ssh BatchMode refused); job 415560 logs unread. Hardened sbatch at Workspace/Science/scratch/results_library_p5c_census/census.sbatch.20261206 (README_2026-12-06.md).
- next: human picks (a) resubmit with the hardened sbatch and give the job id, (b) fix shift SSH + grant a one-off hpc/sync submit, or (c) defer; then steps 3–4 after the job ends
- tier: supervised — merge mode: human /prm

## shift-reliability-p1a-filing-text
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/809
- issued: 2026-12-07
- session: Claude Code (Opus worker, local)
- status: library-shipped, awaiting-merge
- prompt: active/shift_reliability_p1a_brain_filing_text_marker.md
- worktree: ~/Code/PyAutoLabs-wt/shift-reliability-p1a-filing-text
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/812
- repos:
  - PyAutoBrain: feature/shift-reliability-p1a-filing-text
- conflict-override: shift-reliability-p2b-force-flag, shift-reliability-ral-worker-agent (human 2026-12-07: parallel PyAutoBrain tasks, no file overlap)
- next: human /prm (Consequence: glance; stop at PR-open)

## shift-reliability-p2b-force-flag
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/810
- issued: 2026-12-07
- session: claude-code local (Opus sub-agent from chat)
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/813
- prompt: active/shift_reliability_p2b_force_flag_chat_agents.md
- worktree: /home/jammy/Code/PyAutoLabs-wt/shift-reliability-p2b-force-flag
- repos:
  - PyAutoBrain: feature/shift-reliability-p2b-force-flag
- conflict-override: shift-reliability-p1a-filing-text, shift-reliability-ral-worker-agent (human 2026-12-07: parallel PyAutoBrain tasks, no file overlap)
- tier: effective level: human-required; merge mode: human /prm

## shift-reliability-ral-worker-agent
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/811
- issued: 2026-12-07
- session: claude-code local (Opus sub-agent from chat)
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/814
- prompt: active/shift_reliability_p3c_worker_ral_agent_socket.md
- worktree: /home/jammy/Code/PyAutoLabs-wt/shift-reliability-ral-worker-agent
- repos:
  - PyAutoBrain: feature/shift-reliability-ral-worker-agent
- conflict-override: shift-reliability-p1a-filing-text, shift-reliability-p2b-force-flag (human 2026-12-07: parallel PyAutoBrain tasks, no file overlap)
- tier: effective level: supervised; merge mode: human /prm
