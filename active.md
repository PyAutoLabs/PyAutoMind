## shift-reliability-p3b-worker-ral-ssh
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/798
- issued: 2026-12-06
- session: claude-code (WSL) Opus 5.5 worker, --auto (human launch in chat 2026-12-06)
- status: research-done, awaiting-human-ruling
- repos:
  - PyAutoBrain: none (diagnose only, no diff)
- prompt: active/shift_reliability_p3b_diagnose_worker_ral_ssh.md
- epic: shift-reliability (phase 3b, ruling R3 "Diagnose only")
- tier: judge — merge mode: human /prm (no PR)
- finding: watcher-started workers have no SSH_AUTH_SOCK (systemd user env + daemon spares; keychain only in interactive .bashrc); passphrase id_rsa unusable; ProxyJump inner ssh lacks BatchMode → finan "Too many authentication failures". Reproduced worker-shaped + control; options 1-6 on the issue
- next: human rules on the fix options on PyAutoBrain#798 (each a separate prompt); then close #798 and move prompt to complete/

## shift-reliability-p2-mind-checkout-check
- issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/395
- issued: 2026-12-06
- session: claude-code (WSL) Opus 5.5 execution worker, --auto (human approval in chat 2026-12-06)
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoHeart/pull/396
- worktree: ~/Code/PyAutoLabs-wt/shift-reliability-p2-mind-checkout-check
- repos:
  - PyAutoHeart: feature/shift-reliability-p2-mind-checkout-check
- prompt: active/shift_reliability_p2_dirty_mind_checkout_check.md
- epic: shift-reliability (phase 2, Heart half)
- tier: judge — merge mode: human /prm
- next: human /prm of PyAutoHeart#396 (workspace impact none)

## release-close-superseded-colab-prs
- issue: https://github.com/PyAutoLabs/PyAutoHands/issues/348
- issued: 2026-12-06
- session: claude-code (WSL) Opus 5.5 worker, --auto (human launch in chat 2026-12-06)
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoHands/pull/349
- worktree: ~/Code/PyAutoLabs-wt/release-close-superseded-colab-prs
- repos:
  - PyAutoHands: feature/release-close-superseded-colab-prs
- prompt: active/shift_reliability_p4_release_colab_bump_prs.md
- epic: shift-reliability (phase 4, ruling R4 "Close superseded")
- tier: judge — merge mode: human /prm
- next: human /prm of PyAutoHands#349; no workspace impact (release workflow only)

## certified-point-solver
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/909
- issue-fit: https://github.com/PyAutoLabs/PyAutoFit/issues/1824 (phase 2 hook, ships first)
- issued: 2026-12-03
- session: claude-code desktop (WSL), ~/Science session 4f6384e2 (Opus 5.5)
- status: library-dev (phase 2)
- worktree: ~/Code/PyAutoLabs-wt/certified-solver-wiring
- repos:
  - PyAutoFit: feature/certified-solver-wiring
  - PyAutoLens: feature/certified-solver-wiring
- prompt: active/certified_point_solver_port.md
- epic: cluster-pointsolver-speed (phase 1 of 3: PyAutoLens solver; then PyAutoLens wiring, autolens_workspace cluster scripts; later rename to PointSolver)
- note: ral1 judged passed 2026-12-04 (results/ral1/SUMMARY.md, port check7_m50)
- tier: judge — merge mode: human /prm
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/910
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/910
- next: phase 2 build (approved 2026-12-06, --auto supervised; spec Science/scratch/certified_phase2_handoff_2026-12-04/REVIEWED_PLAN.md part C): PyAutoFit#1824 hook PR first, then PyAutoLens wiring PR; then phase 3 (autolens_workspace cluster scripts)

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
- repos:
  - PyAutoPulse: feature/multi-galaxy-hard-n40
  - autolens_profiling: feature/multi-galaxy-hard-n40
  - autolens_inference: feature/multi-galaxy-hard-n40
  - PyAutoInsight: feature/multi-galaxy-hard-n40
- coordination: autolens_inference shared with nautilus-ring-latent-placement (human override 2026-12-02); this task adds new multi_galaxy_hard files only
- conflict-override: multi-galaxy-hard-pixelized (human 2026-12-04, autolens_profiling#544): this row's autolens_profiling PR #541 has merged; the follow-on adds new pixelized legs only, and its autolens_inference phase waits for this row's inference PR to merge
- next: phase 1 PyAutoPulse#99 MERGED 2026-12-03 (443e33a2). Phase 2 MERGED: autolens_profiling#541 (b9bb627f, 2026-12-03); Pulse ingested it (197c6de, receipt ok). Phase 3 submitted 2026-12-03 09:30 UTC from RAL worktree inference/autolens_inference_wt/multi-galaxy-hard-n40 @ 1108b6b (campaign mgh40_phase3): 419780_0/1 Nautilus A100 live150/500, 419782 af.NSS A100, 419783 Nautilus ral CPU. Interim 12-03: 419780_0 (Nautilus live150) COMPLETED in a WRONG MODE (max log L -479,010 vs +26,338 at truth; Einstein radii ~5-6" vs 0.5-1.0"); live500 GPU/CPU look stuck the same; human decision 12-03: let all finish, decide the prior/rerun question afterwards. On completion: hpc/sync pull (PROJECT_NAME=autolens_inference_wt/multi-galaxy-hard-n40), export + Insight validate, /ship_workspace autolens_inference. 419782 af.NSS COMPLETED in the TRUE mode (max log L 26,349, log Z 26,103.7, 1.82M evals, 3.6 h). Phase 4 SUBMITTED 12-03 14:07: GalileanNS RAL job 419786 (A100, 40 h; Science/development/galilean_ns/galilean_ns_mgh40.py, hpc/sync push-submit; ~22.6 s/iteration, est. ~16 h). 12-04 results: GalileanNS 419786 COMPLETED true mode (log Z 26,145.2±0.7, 11.6 h; summary at RAL development/galilean_ns/output/mgh40/summary_a100_latent.json). Scan: true mode = baseline s1 (26,103.7), G s2 (26,156.0), B 500/250 (26,097.9) -> 58-nat log Z scatter at 5 steps; wrong mode = A 500/100, C, D, E (all n_live<=250 at 5 steps); H (mcmc 40) in true region, ~10 h total; I (mcmc 20) times out ~18:00 12-04 -> resume job 420154 queued (afternotok:419965_7, --resume, autolens_inference 81cfda0; row flagged timing_comparable:false). Before the inference PR: decide whether the exporter honours timing_comparable. Nautilus A100 live500 TIMEOUT no row; CPU 419783 still stuck. af.NSS settings scan SUBMITTED 12-03 21:33: RAL array 419965 (campaign mgh40_nss_scan, legs A-E,G,H,I, %3, 12 h each; autolens_inference 3cc161c); H (n_live 250, del 125, mcmc 40) is the log Z reference (baseline NSS only ~15.5 evals/new point at d=40). Before the inference PR: regenerate dashboard/ (export --check stale since 1108b6b). GalileanNS On completion: hpc/sync pull output from that folder, commit only its summary JSON to autolens_inference, Insight.
- tier: judge — merge mode: human /prm
- coordination: certified-solver-profiling (autolens_profiling#545) also works in autolens_profiling from 2026-12-06 (its brief, approved by the human in chat 2026-12-06, anticipated the shared repo); file sets are disjoint (point_source_image / cluster image-plane cells, _profile_cli point-solver flag, migration-map token)

## multi-galaxy-hard-pixelized
- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/544
- issued: 2026-12-04
- status: workspace-dev
- prompt: active/multi_galaxy_hard_pixelized.md
- worktree: /home/jammy/Code/PyAutoLabs-wt/multi-galaxy-hard-pixelized
- repos:
  - autolens_profiling: feature/multi-galaxy-hard-pixelized
- coordination: autolens_profiling shared with multi-galaxy-hard-n40 (its profiling PR #541 merged; human override 2026-12-04). autolens_inference is added at phase 2, after multi-galaxy-hard-n40's inference PR merges
- next: phase 1 SUBMITTED 2026-12-04: branch feature/multi-galaxy-hard-pixelized @ f7abe161 pushed (no PR). Cells delaunay N=35 / rectangular N=37, 1940 tests pass, laptop pilot parity ok, gradients finite (FD hazard as existing pixelized rows). RAL worktree profiling/autolens_profiling_wt/multi-galaxy-hard-pixelized SETUP_OK; A100 jobs 420326 (delaunay) + 420328 (rectangular), 3 h, runtime->breakdown->gradient, submitted via hpc/sync submit --gpu (local worktree hpc/sync.conf PROJECT_NAME points at the RAL worktree). On completion: hpc/sync pull, commit rows, regenerate catalogue/dashboard, --validate-with ../PyAutoPulse, /ship_workspace, Pulse ingest + pyauto-pulse check --offline. GPU ONLY for both phases (human 2026-12-04). Decisions on #544: build_model_realistic priors unchanged, truth-derived adapt image, free hyperparameters. Phase 2 (autolens_inference) waits for multi-galaxy-hard-n40's inference PR.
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

## mind-filed-rows-no-branch-marker
- issue: https://github.com/PyAutoLabs/PyAutoMind/issues/621
- issued: 2026-12-06
- session: Claude Code subagent (--auto from chat 2026-12-06); session ID unavailable
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoMind/pull/622
- prompt: active/shift_reliability_p1a_filed_rows_no_branch_marker.md
- worktree: ~/Code/PyAutoLabs-wt/mind-filed-rows-no-branch-marker
- repos:
  - PyAutoMind: feature/mind-filed-rows-no-branch-marker
- tier: glance — merge mode: auto-merge on green if the Witness passes (this run ends at PR-open by launch instruction)
- next: human /prm on PyAutoMind#622 (decision-taken: Witness clause on Brain filing text met only when follow-up draft/feature/pyautobrain/shift_reliability_p1a_brain_filing_text_marker.md lands). No workspace impact (doc-only).

## filed-rows-hold-nothing
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/796
- issued: 2026-12-06
- session: claude-code --auto worker (subagent of chat session 0b66c3f4)
- status: library-shipped, awaiting-merge
- prompt: active/shift_reliability_p1a_branchless_rows_hold_nothing.md
- worktree: ~/Code/PyAutoLabs-wt/filed-rows-hold-nothing
- repos:
  - PyAutoBrain: feature/filed-rows-hold-nothing
- epic: shift-reliability
- tier: judge — merge mode: human /prm (effective level safe; ends at PR-open)
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/797
