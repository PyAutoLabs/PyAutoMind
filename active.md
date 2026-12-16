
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

## lens-calc-jacobian-rotation
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/864
- issued: 2026-12-16
- session: Claude Code desktop; session ID unavailable
- status: library-dev
- note: effective-los-shear (PyAutoLens#929) depends on this; merge this first
- conflict-override: mge-clamp-ell-comps-gradient (human 2026-12-16, in chat): shares PyAutoGalaxy on separate branches; no shared files
- prompt: active/lens_calc_critical_curves_ignore_jacobian_rotation.md
- tier: judge — merge mode: human /prm
- worktree: ~/Code/PyAutoLabs-wt/lens-calc-jacobian-rotation
- repos:
  - PyAutoGalaxy: feature/lens-calc-jacobian-rotation

## effective-los-shear
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/927
- issued: 2026-12-16
- session: Claude Code desktop; session ID unavailable
- status: library-dev
- note: moved from PyAutoGalaxy to PyAutoLens by the human on 2026-12-16; PyAutoGalaxy#859 closed unmerged, issue transferred from PyAutoGalaxy#857. Includes the tracer support that was slice 2.
- conflict-override: mass-sheet-frame (human 2026-12-16, in chat, for PyAutoGalaxy; the human then moved this task to PyAutoLens): separate branches of PyAutoLens; mass-sheet-frame edits analysis/ and mock_tracer.py, and docs/api/mass.rst may be shared, second to merge rebases
- prompt: active/effective_los_shear_s1_line_of_sight_fields.md
- tier: judge — merge mode: human /prm
- worktree: ~/Code/PyAutoLabs-wt/effective-los-shear
- repos:
  - PyAutoLens: feature/effective-los-shear

## frame-registration-residuals
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/136
- issued: 2026-12-16
- session: Claude Code desktop (Opus 5.5), --auto
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/140
- worktree: ~/Code/PyAutoLabs-wt/data-reduction-p6-rest
- prompt: active/frame_registration_residuals_wrong_but_reliable.md
- repos:
  - PyAutoReduce: feature/frame-registration-residuals
- merge-order: PyAutoReduce 140, 141, 142, 143, 144, then autoreduce_workspace 25
- coordination: keck-sky-angle (human 2026-12-16, own small PR): edits the NIRC2 files only; shares just docs/design/fits_contract.md, in another section
- note: one linear stack of four branches in one worktree: residuals -> 6e -> 6c -> 6d
- tier: judge — merge mode: human /prm

## data-reduction-p6e-align-cr
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/137
- issued: 2026-12-16
- session: Claude Code desktop (Opus 5.5), --auto
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/141
- follow-on-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/144 (WFC3/IR default, merges last)
- worktree: ~/Code/PyAutoLabs-wt/data-reduction-p6-rest
- prompt: active/data_reduction_p6e_align_and_ir_cosmic_rays.md
- repos:
  - PyAutoReduce: feature/data-reduction-p6e-align-cr (+ feature/data-reduction-p6-wfc3ir-cr-default, top of the stack)
- merge-order: PyAutoReduce 140, 141, 142, 143, 144, then autoreduce_workspace 25
- coordination: keck-sky-angle (human 2026-12-16, own small PR): edits the NIRC2 files only; shares just docs/design/fits_contract.md, in another section
- note: one linear stack of four branches in one worktree: residuals -> 6e -> 6c -> 6d
- tier: judge — merge mode: human /prm

## data-reduction-p6c-exposures
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/138
- issued: 2026-12-16
- session: Claude Code desktop (Opus 5.5), --auto
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/142
- worktree: ~/Code/PyAutoLabs-wt/data-reduction-p6-rest
- prompt: active/data_reduction_p6c_wfc3ir_exposure_product.md
- repos:
  - PyAutoReduce: feature/data-reduction-p6c-exposures
- merge-order: PyAutoReduce 140, 141, 142, 143, 144, then autoreduce_workspace 25
- coordination: keck-sky-angle (human 2026-12-16, own small PR): edits the NIRC2 files only; shares just docs/design/fits_contract.md, in another section
- note: one linear stack of four branches in one worktree: residuals -> 6e -> 6c -> 6d
- tier: judge — merge mode: human /prm

## data-reduction-p6d-centring
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/139
- issued: 2026-12-16
- session: Claude Code desktop (Opus 5.5), --auto
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/143
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/25 (after all five library PRs)
- worktree: ~/Code/PyAutoLabs-wt/data-reduction-p6-rest
- prompt: active/pyautoreduce_should_check_that_the_packaged_cuto.md
- repos:
  - PyAutoReduce: feature/data-reduction-p6d-centring
  - autoreduce_workspace: feature/data-reduction-p6-rest
- merge-order: PyAutoReduce 140, 141, 142, 143, 144, then autoreduce_workspace 25
- coordination: keck-sky-angle (human 2026-12-16, own small PR): edits the NIRC2 files only; shares just docs/design/fits_contract.md, in another section
- note: one linear stack of four branches in one worktree: residuals -> 6e -> 6c -> 6d
- tier: glance — merge mode: human /prm

## latent-smoke-mass-sheet-frame
- issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/392
- issued: 2026-12-16
- session: claude-code desktop (WSL), Opus 5.5
- status: awaiting-merge
- pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/393
- worktree: ~/Code/PyAutoLabs-wt/latent-smoke-mass-sheet-frame
- repos:
  - autolens_workspace_test: feature/latent-smoke-mass-sheet-frame
- prompt: active/latent_smoke_mass_sheet_frame_keys.md
- tier: judge — merge mode: human /prm

## keck-sky-angle
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/145
- issued: 2026-12-16
- session: Claude Code desktop (Opus 5.5), plan approved in chat
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/146 (independent of 140-144)
- worktree: ~/Code/PyAutoLabs-wt/keck-sky-angle
- prompt: active/keck_nirc2_sky_angle_sign.md
- repos:
  - PyAutoReduce: feature/keck-sky-angle
- tier: judge — merge mode: human /prm

## gnfw-m200-inner-slope
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/863
- issued: 2026-12-16
- session: Claude Code desktop (Opus 5.5); session ID unavailable
- status: library-dev
- prompt: active/gnfw_m200_ignores_inner_slope.md
- tier: supervised — merge mode: human /prm
- worktree: ~/Code/PyAutoLabs-wt/gnfw-m200-inner-slope
- repos:
  - PyAutoGalaxy: feature/gnfw-m200-inner-slope

## mass-sheet-frame-example
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/750
- issued: 2026-12-16
- session: Claude Code desktop (Opus 5.5); session ID unavailable
- status: workspace-dev
- note: waits for gnfw-m200-inner-slope to merge first
- prompt: active/stars_gnfw_lens_model_in_the_mass_s4_workspace_example.md
- tier: supervised — merge mode: human /prm
- worktree: ~/Code/PyAutoLabs-wt/mass-sheet-frame-example
- repos:
  - autolens_workspace: feature/mass-sheet-frame-example
