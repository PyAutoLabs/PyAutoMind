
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
- conflict-override: source-label-switching (human 2026-12-09, autolens_inference#79): feature/nautilus-ring-latent-placement has no diff from main (last commit 2026-11-25), so the file sets cannot collide
- conflict-override: fixed-stage-problems-2a (human 2026-12-09, autolens_inference#81): adds new fixed-problem files under scripts/misc/searches/ and a figures field in export_inference_summary.py on feature/fixed-stage-problems-2a; file sets are disjoint
- tier: judge — merge mode: human /prm
- conflict-override: cluster-inference-tiers (human 2026-12-13): shares autolens_inference with cluster-inference-tiers (autolens_inference#84), which edits cluster files only (scripts/misc/slam/_cluster.py, scripts/misc/simulators/cluster.py, results/cluster); regenerated dashboard/catalogue files may need regenerating by whichever PR merges second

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
  - autolens_inference: feature/multi-galaxy-hard-pixelized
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
- session: shift worker 2026-12-08-pm (292fd36e-0fd0-4340-95f8-19df786c9213)
- status: parked (waiting on slice 1's arms question on PyAutoArray#725; no edits made)
- prompt: active/adaptive_rectangular_meshes_repeat_the_adapt_ima_s2_rectangular_fit_arms_prepared_not.md
- epic: adaptive-rectangular-meshes-repeat-the-adapt-ima (slice 2 of 3)
- tier: supervised — merge mode: none (local commits in Science/development/adapt_snr_cap, no remote; no PR)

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
- conflict-override: cluster-inference-tiers (human 2026-12-13): shares autolens_inference with cluster-inference-tiers (autolens_inference#84), which edits cluster files only (scripts/misc/slam/_cluster.py, scripts/misc/simulators/cluster.py, results/cluster); regenerated dashboard/catalogue files may need regenerating by whichever PR merges second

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

## plus-y-north-at-fits-load
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/737
- issued: 2026-12-11
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.5)
- status: research (no claim/worktree; evidence in Science/scratch/plus_y_north_research_2026-12/)
- prompt: active/plus_y_north_at_fits_load.md
- repos:
  - PyAutoArray (no branch — research, read-only)
  - PyAutoGalaxy (no branch — research, read-only)
  - PyAutoLens (no branch — research, read-only)
- note: full A/B/C comparison chosen by human 2026-12-11 (expects A or whatever the research points to, building on A). Heart RED overridden by human 2026-12-11 (development only). Euclid DR1 shipped, gate cleared. Follow-up build prompts filed only after the human judges decision.md.
- next: DECIDED 2026-12-11 by human: A staged. Build epic active/north_up_imaging_staged.md (phase 1 = north-up-import, PyAutoArray#738) (stage 1 phases 1-5 opt-in, stage 2 default switch). Research deliverable complete; human to close #737 and this task.
- tier: judge — merge mode: human /prm

## north-up-imaging-staged
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/737
- issued: 2026-12-11
- status: filed (umbrella epic; each phase is its own /start_dev at pick-up)
- prompt: active/north_up_imaging_staged.md
- repos:
  - PyAutoArray (no branch — umbrella; each phase claims at its own /start_dev)
- next: one convention (human 2026-12-13); phase 1 released 2026.12.13.1; 2a, 2b pending release; A1 shipped; B in library dev (PyAutoArray#745), then workspaces + A2 and euclid

## north-up-b-default-switch
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/745
- issued: 2026-12-13
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.5)
- status: library-shipped, workspace-pending
- worktree: /home/jammy/Code/PyAutoLabs-wt/north-up-b-default-switch
- repos:
  - PyAutoNerves: feature/north-up-b-default-switch
  - PyAutoArray: feature/north-up-b-default-switch
  - PyAutoGalaxy: feature/north-up-b-default-switch
  - PyAutoLens: feature/north-up-b-default-switch
  - PyAutoCTI: feature/north-up-b-default-switch
  - autolens_workspace_test: feature/north-up-b-default-switch
  - euclid_strong_lens_modeling_pipeline: feature/north-up-b-default-switch
  - autolens_workspace: feature/north-up-b-default-switch
- prompt: active/north_up_b_default_switch.md
- epic: north-up-imaging-staged (piece B; workspaces and euclid follow once their claims clear)
- note: NIRC2 merge gate cleared 2026-12-14 (PyAutoReduce#124 merged; complete/2026/12/nirc2-wcs-honest-label.md)
- library-pr: https://github.com/PyAutoLabs/PyAutoCTI/pull/135
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/390
- workspace-pr: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/pull/150
- library-pr: https://github.com/PyAutoLabs/PyAutoNerves/pull/228
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/746
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/853
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/926
- pending-release: PyAutoNerves@https://github.com/PyAutoLabs/PyAutoNerves/pull/228
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/746
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/853
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/926
- release (2026-12-14, human-authorized): first attempt (rehearsal Hands 49285745734 GREEN, integrate Heart 49297890372) failed 2 legs: multi_analysis.py regression from Galaxy#852 (database child fit has no model) -> fixed Galaxy#854 (8f85c8fd); check F ran candidate on the released workspace tag -> fixed Heart#401 (cc428ebb). Second rehearsal Hands run 49308610433 GREEN (testpypi 2026.12.14.1.dev92701, Galaxy 8f85c8fd), integrate Heart run 49313418057 GREEN (843p/0f); after re-running autolens_workspace_test main smoke (pre-fix failure), readiness GREEN 100. Waiting on the human's version choice for `pyauto-brain release --rehearsal-run-id 49308610433`. Next: --stage3-plan, integrate, --ingest, then `pyauto-brain release --rehearsal-run-id 49308610433` with the human's version choice.
- A2 (2026-12-14): autolens_workspace#747 MERGED (5e96a1bd); euclid#151 MERGED. A2 complete: release can be cut (notes: re-run old fits; orientation="native" / fits.default_orientation native for old datasets; delete cached smacs0723 data.fits). After release: euclid PR 2 (north-up conversion, remove pin in config/ + hpc/config), then close #745 and the task.
- A2 detail: autolens_workspace#747 (group 102021990 scaling_galaxies.csv y flipped; other group coordinate files already north-up, main_lens_centres kept: stored centre 0.01" from the peak), euclid#151 (simulator stamps PYROWS=NATIVE, committed simulated dataset re-stamped, pixels unchanged). Merge both, then the release can be cut. HowToLens needs nothing (identifiers unchanged).
- merged (2026-12-14, human /prm): euclid#150 (9e3d0f16, native pin), autolens_workspace_test#390 (d0270ee3), Nerves#228 (9df7b749), Array#746 (98b299d3), Galaxy#853 (8d1988dc), Lens#926 (0df06be2); CTI#135 earlier. North-up default is now on library main. Remaining before the release cut: A2 + autolens_workspace/HowToLens docs (after cluster-list-from), euclid PR 2 (north-up conversion, removes pin). Release note must say: re-run old fits, orientation="native" / fits.default_orientation native for old datasets, delete cached smacs0723 data.fits. Local finding: autolens_workspace_test misc/database/scrape/multi_analysis.py fails on this laptop on main libs too (fit.model None in agg_util.adapt_images_from); GitHub smoke passes it.
- downstream (2026-12-14): library PRs all green but HELD — euclid + autolens_workspace_test CI test against library main and their committed FITS lack card+WCS. autolens_workspace_test#390 stamps cluster/test fixture (pixels identical). Euclid native pin PR euclid#150 (config/ + hpc/config overlay; tests 565 pass, control without pin 14F/46E; repo shared with dr1-campaign-sed-status-root on human OK). autolens_workspace/HowToLens tracked data already stamped (A1); A2 waits on cluster-list-from.
- identifier (2026-12-14, human): fit identifier must not depend on sky frame; SKY_FRAME_IN_IDENTIFIER=False switch added, tag code kept (Galaxy b160ddf6, Lens 11b3579a4; suites 2905/1351 passed). NIRC2 gate PR: PyAutoReduce#124.
- prm (2026-12-14): CTI#135 MERGED (7e9aaff3). Held: Nerves#228 (green, docs ship with Array), Array#746 (NIRC2 bug still draft), Galaxy#853 + Lens#926 (after Array). Re-run /prm once NIRC2 lands.
- resume (2026-12-14): CTI native pin added (PyAutoCTI 92379af6, test_autocti 279 passed); Heart dev-ship GREEN after tick; 5 PRs opened (CTI#135, Nerves#228, Array#746, Galaxy#853, Lens#926), bodies checked, issue #745 stays open. Merge order (human /prm): CTI#135 first; NIRC2 bug must land before Array#746; then Nerves, Array, Galaxy, Lens. Next: workspaces (autolens/autogalaxy_workspace, HowToLens) + A2 + euclid via /start_workspace in the same release.
- tier: supervised — merge mode: human /prm

## dr1-campaign-sed-status-root
- issue: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/issues/149
- issued: 2026-12-12
- session: shift worker 2026-12-12-pm (codex:312f50f0d73e448a83e098402f0b4217)
- status: workspace-dev
- worktree: /home/jammy/Code/PyAutoLabs-wt/dr1-campaign-sed-status-root
- repos:
  - euclid_strong_lens_modeling_pipeline: feature/dr1-campaign-sed-status-root
- prompt: active/dr1_campaign_sed_status_root.md
- coordination: euclid_strong_lens_modeling_pipeline shared with north-up-b-default-switch (human OK 2026-12-14): that task pins config/general.yaml + hpc/config/general.yaml to fits default_orientation native; this task's unpushed commit f2188a2 touches only hpc/README.md + hpc/campaign/dr1.yaml (disjoint).
- tier: glance — worker stops at PR-open

## cluster-list-from
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/743
- issued: 2026-12-13
- status: awaiting-merge
- prompt: active/cluster_usability_p3_9_workspace_list_from.md
- epic: cluster-usability (phase 3.9)
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.5)
- worktree: ~/Code/PyAutoLabs-wt/cluster-list-from
- repos:
  - autolens_workspace: feature/cluster-list-from
  - HowToLens: feature/cluster-list-from
  - autolens_profiling: feature/cluster-list-from
- coordination: autolens_workspace and HowToLens shared with north-up-b-default-switch (human OK 2026-12-14) for A2: that task edits dataset/group/* coordinate files only (and euclid); this task's PRs touch scripts/cluster/* and notebooks/cluster/* (autolens_workspace#744) and the HowToLens chapter 4 cluster tutorial (HowToLens#144) — disjoint.
- tier: human-required — merge mode: human /prm
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/744
- workspace-pr: https://github.com/PyAutoLabs/HowToLens/pull/144
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/557 (MERGED 2026-12-13, 7f5350d0e)
- release-gate: PyAutoLens
- next: PRs open 2026-12-13; all four scripts pass in test mode. Pandora cold laptop: first batch (compile) 256.4 -> 44.2 s, whole script 1749 -> 1779 s (host slower in after run). #744/#144 merge after a PyAutoLens release with #922; #557 can merge any time. Human /prm.

## cluster-inference-tiers
- issue: https://github.com/PyAutoLabs/autolens_inference/issues/84
- issued: 2026-12-13
- status: awaiting-merge
- pr: https://github.com/PyAutoLabs/autolens_inference/pull/85
- prompt: active/cluster_usability_p5_inference_tiers.md
- epic: cluster-usability (item 5, inference)
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.5)
- worktree: ~/Code/PyAutoLabs-wt/cluster-inference-tiers
- repos:
  - autolens_inference: feature/cluster-inference-tiers
- coordination: shares autolens_inference with nautilus-ring-latent-placement, multi-galaxy-hard-pixelized, source-label-switching and fixed-stage-problems-2b (human 2026-12-13); cluster files only
- tier: human-required — merge mode: human /prm
- decision: no image-plane inference where the certified solve is NaN; MACS image plane waits for cluster_usability_certified_solve_flags (human 2026-12-13)
- decision: Pandora recorded as unconverged, not re-modelled in this PR (human 2026-12-13)
- next: human /prm on autolens_inference#85; MACS source-plane sizing deferred to a follow-up (the family still refuses MACS)

## data-reduction-p6b-exposure-sky
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/125
- issued: 2026-12-14
- session: Claude Code desktop (Opus 5.5)
- status: library-shipped, awaiting-merge
- worktree: ~/Code/PyAutoLabs-wt/data-reduction-p6b-exposure-sky
- prompt: active/data_reduction_p6b_exposure_sky.md
- repos:
  - PyAutoReduce: feature/data-reduction-p6b-exposure-sky
  - autoreduce_workspace: feature/data-reduction-p6b-exposure-sky
- heart-override: Heart RED at the door 2026-12-14 (autolens_workspace_test smoke, PyAutoHands Dashboard); human overrode
- tier: supervised — merge mode: human /prm
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/126
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/20
- ship (2026-12-14): Heart dev-ship STALE (reduce repos not polled); shipped with the human's OK. Merge order (human /prm): PyAutoReduce#126 then autoreduce_workspace#20.
