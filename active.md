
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
- session: shift worker 2026-12-17-pm (328f4c50-fcc0-4e6c-9d1c-463381943aff)
- status: workspace-dev (resumed after Q52: 6 arms; edits are local commits on main of Science/development/adapt_snr_cap, no remote)
- prompt: active/adaptive_rectangular_meshes_repeat_the_adapt_ima_s2_rectangular_fit_arms_prepared_not.md
- epic: adaptive-rectangular-meshes-repeat-the-adapt-ima (slice 2 of 3)
- tier: supervised — merge mode: none (local commits in Science/development/adapt_snr_cap, no remote; no PR)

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

## certified-tables-artifact-false-positive
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/939
- issued: 2026-12-17
- session: shift worker 2026-12-17-pm (9ee82633-ad8a-41f0-8ccc-79c34decb826)
- session: shift worker 2026-12-18-am (6a2737ec-8ed8-4b65-90f0-63e9295a614f)
- status: pr-open
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/862
- question: https://github.com/PyAutoLabs/PyAutoLens/issues/939#issuecomment-7820388835 (answered Q61: A)
- worktree: /home/jammy/Code/PyAutoLabs-wt/certified-tables-artifact-false-positive
- repos:
  - PyAutoBrain: feature/certified-tables-artifact-false-positive
- prompt: active/maint_artifacts_pyautolens_autolens_point_solver_certified_data_ce.md
- note: the flagged npz is packaged runtime data (tables.py loads it; package-data ships it). Human chose A: fix the detector in PyAutoBrain; PyAutoLens untouched.
- next: human /prm on PyAutoBrain#862 (label decision-taken: pyproject package-data is the declaration; MANIFEST.in/setup.cfg not read); after merge a fresh hygiene day should show the key absent; close PyAutoLens#939
- tier: judge — merge mode: human /prm

## lp-sersic-elliptical-effective-radius
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/888
- issued: 2026-12-18
- session: shift worker 2026-12-18-am (47b22c9b-20e4-4968-9747-ceae130d49ec)
- status: pr-open
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/889
- worktree: /home/jammy/Code/PyAutoLabs-wt/lp-sersic-elliptical-effective-radius
- repos:
  - PyAutoGalaxy: feature/lp-sersic-elliptical-effective-radius
- prompt: active/lp_sersic_elliptical_effective_radius_nameerror.md
- heart-ack:
  - [stale] release validation incomplete: no rehearsal for current source
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot (effective level: supervised)

## ep-moments-uniform-scale-outer-window
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1878
- issued: 2026-12-18
- session: shift worker 2026-12-18-am (97e92762-538b-4004-9383-155cc8b49835)
- status: awaiting-input (fix pushed on branch, no PR; Witness holds only at n_quadrature >= 128)
- question: https://github.com/PyAutoLabs/PyAutoFit/issues/1878#issuecomment-7836719609
- worktree: ~/Code/PyAutoLabs-wt/ep-moments-uniform-scale-outer-window
- prompt: active/ep_moments_uniform_scale_outer_window.md
- repos:
  - PyAutoFit: feature/ep-moments-uniform-scale-outer-window

## sersic-gradient-remove-dead-mge
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/890
- issued: 2026-12-18
- session: shift worker 2026-12-18-am (0b805249-c4f9-4d08-8647-f50aa59d5297)
- status: library-dev (PR open; close-out merges)
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/891
- prompt: active/sersic_gradient_decompose_convergence_via_mge_missing_method.md
- worktree: /home/jammy/Code/PyAutoLabs-wt/sersic-gradient-remove-dead-mge
- repos:
  - PyAutoGalaxy: feature/sersic-gradient-remove-dead-mge
- tier: supervised — merge mode: auto-merge on green if the Witness passes after a merge slot
- heart-ack:
  - [stale] release validation incomplete: no rehearsal for current source

## ep-tutorial-converging-search
- issue: https://github.com/PyAutoLabs/autofit_workspace_test/issues/126
- issued: 2026-12-18
- session: shift worker 2026-12-18-am (dfb0e0e8-952f-4594-a403-2bf98e9ffc38)
- status: pr-open
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/127
- worktree: ~/Code/PyAutoLabs-wt/ep-tutorial-converging-search
- prompt: active/maint_no_run_autofit_workspace_test_graphical_ep_py.md
- heart-ack:
  - [stale] release validation incomplete: no rehearsal for current source
- tier: judge — merge mode: human /prm (effective level: supervised)
- repos:
  - autofit_workspace_test: feature/ep-tutorial-converging-search

## joint-inversion-p1b
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/749
- prompt: active/joint_inversion_p1b_dataset_model_linear_map.md
- session: shift worker 2026-12-18-am (d7ab508b-8916-4d2c-b0c3-9857479d7b6d)
- status: library-dev
- worktree: ~/Code/PyAutoLabs-wt/joint-inversion-p1b
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/750
- repos:
  - PyAutoArray: feature/joint-inversion-p1b

## point-gradient-mode-test-speed
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/942
- issued: 2026-12-18
- session: shift worker 2026-12-18-am (233a5e5d-06b5-4ed5-beab-68184be1c47e)
- status: pr-open
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/943
- worktree: /home/jammy/Code/PyAutoLabs-wt/point-gradient-mode-test-speed
- repos:
  - PyAutoLens: feature/point-gradient-mode-test-speed
- prompt: active/maint_slow_unit_pyautolens_test_autolens_point_model_test_analysis.md
- tier: supervised — merge mode: human /prm

## interferometer-primary-beam-persistence-mirror
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/944
- session: shift worker 2026-12-18-am (0e8ce28c-0704-4168-84f9-ba4a61d57cd2)
- status: library-dev
- worktree: ~/Code/PyAutoLabs-wt/interferometer-primary-beam-persistence-mirror
- prompt: active/interferometer_primary_beam_persistence_mirror.md
- repos:
  - PyAutoLens: feature/interferometer-primary-beam-persistence-mirror
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/945

## jax-enable-x64-fp32-leg
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1879
- issued: 2026-12-18
- session: shift worker 2026-12-18-am (7422be3f-b3af-4287-9f4f-95b07288e8a6)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/PyAutoFit/issues/1879#issuecomment-7837247345
- prompt: active/jax_enable_x64_env_ignored_and_fp32_leg_runs_fp64.md
- note: no repo claim, branch or worktree. Does not reproduce: a local_jax_cpu_fp32 bfgs row records device.x64 False (Nerves#223 fixed the override, and its tests pin it), and X64_WARNING's "JAX_ENABLE_X64=0 leaves it off" is now true. There are no fp32 rows to invalidate. The only open part is the witness clause "checked by a test".
- next: (a) retire the draft; (b, recommended) one PyAutoFit PR adding a subprocess test pinning the env behaviour X64_WARNING describes; (c) b plus an autofit_inference README note
- tier: supervised — merge mode: human /prm

## north-arrow-dataset-plots
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/751
- issued: 2026-12-18
- session: shift worker 2026-12-18-am (acca26e2-7798-4a25-9295-58629d4bad31)
- status: pr-open
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/752
- worktree: /home/jammy/Code/PyAutoLabs-wt/north-arrow-dataset-plots
- next: human /prm on PyAutoArray#752 (label decision-taken: interferometer dirty image follows Interferometer.sky_frame, always unknown until north-up phase 2c, so no real interferometer plot shows the arrow yet); then slice 2 (Fit subplots pass north_arrow=True on their data panel)
- repos:
  - PyAutoArray: feature/north-arrow-dataset-plots
- prompt: active/plot_a_north_arrow_on_every_data_s1_arrow_in_the_shared_plotting.md
- heart-ack:
  - [stale] release validation incomplete: no rehearsal for current source
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot (effective level: supervised)

## campaign-zip-complete-pattern
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1880
- issued: 2026-12-18
- session: shift worker 2026-12-18-am (7d2d49fd-7ff5-4647-bebb-05a3699f763b)
- status: shipped — PR open, awaiting human /prm (decision-taken)
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1881
- prompt: active/campaign_zip_complete_pattern.md
- next: human /prm on PyAutoFit#1881 (judge tier, decision-taken: resolution order, >1 match fails, from_campaign resolves at build). Then phase 5f draft/feature/euclid/dr1_campaign_zip_success_checks.md can use zip_complete: "output/{sample}/{tile}/initial_lens_model/vis_lp" (directory form) or a .../*.zip glob.
- worktree: /home/jammy/Code/PyAutoLabs-wt/campaign-zip-complete-pattern
- repos:
  - PyAutoFit: feature/campaign-zip-complete-pattern
- tier: judge — merge mode: human /prm (effective level supervised)
