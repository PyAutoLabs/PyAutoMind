
## adapt-evidence-failures
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/766
- issued: 2026-12-22
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.6)
- status: decided (human 2026-12-22, in chat: option b, then Matern, then ask about *Power defaults)
- prompt: active/investigate_why_adapt_and_adaptsplit_give_failed.md
- note: research done 2026-12-22, no claim/worktree, no library edits. Cause: float64 rounding in H (grows as c^4) swamps the data on the constant mode of F+H. Write-up: Science/scratch/adapt_evidence_failures/README.md
- next: work continues in epic regularization-evidence-precision, phase 1 first; close this once phase 1 is issued
- tier: supervised — merge mode: human /prm (no PR expected)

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

## maintenance-scope-review
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/769
- issued: 2026-11-29
- session: claude-code local (desktop Code tab)
- status: research — plan approved by the human 2026-11-29; slices M1–M8 filed as drafts; awaiting human close
- prompt: active/fable_review_maintenance_orchestrator_scope.md
- summary: |
    Review and sliced plan in Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md (copied into the issue). No repo claims: the review edits no repository.
- tier: judge — merge mode: human /prm (effective level supervised)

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

## adaptive-mesh-degenerate-pixel-pair
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/759
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (7969a873-99d4-478b-93b5-605e7bb197a5)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/PyAutoArray/issues/759#issuecomment-7917830499
- prompt: active/adaptive_mesh_degenerate_pixel_pair.md
- note: no repo claim, branch or worktree. Does not reproduce: the current RAL fit of Tile102008532RA0683486015030DECNEG0642073552911 vis_pix (55ab89a6…zip, 2026-09-27) has 0 mesh pairs under 5% of local spacing. Its spike (16.9 = 133x p99) is an isolated core pixel in cells at 6-8% of the median spacing, the 11-26 central-spike pattern. Premise check ok (PyAutoArray@1d14ed4f).
- next: (a) retire; (b, recommended) re-scope to central-spike research (core coarsening / AdaptSplit floor / mass-model arms, RAL); (c) pair fix anyway; (d) clip adapt-image saturation
- tier: supervised — merge mode: human /prm

## pulse-experiment-cards
- issue: https://github.com/PyAutoLabs/PyAutoPulse/issues/121
- issued: 2026-12-23
- session: Claude desktop (WSL), 8f9109a1-de74-49d0-99e1-8760b269101b
- status: library-dev
- library-pr: https://github.com/PyAutoLabs/PyAutoPulse/pull/122
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/582
- next: PyAutoPulse#122 merged 2026-12-23 (65f6adae5); autolens_profiling#582 merged 2026-12-23 (24050efbb); PyAutoPulse#121 stays open until one property and one gradient experiment have run
- resume: PAUSED 2026-12-23, laptop off. Both code halves are merged. The human approved "Run and merge" for the first two experiments (steps in the epic log). No result exists: the first run was stopped before it wrote anything, and was not looked at.
- prompt: active/pulse_experiment_cards.md
- worktree: ~/Code/PyAutoLabs-wt/pulse-experiment-cards
- tier: supervised (--auto; plan on the issue, not pre-approved); the human merges
- repos:
  - PyAutoPulse: feature/laptop-checks-first-results
  - autolens_profiling: feature/laptop-checks-first-results

## insight-gaussian-x3-release-drift-verdict-20261222
- adaptation-step: insight/gaussian-x3-release-drift/nss_blend_release_check
- issued: 2026-12-22
- status: awaiting-ruling
- proposal: PyAutoInsight/proposals/gaussian-x3-release-drift-nss-blend-release-check.md
- workspace-pr: https://github.com/PyAutoLabs/PyAutoInsight/pull/58
- prompt: active/insight-gaussian-x3-release-drift-verdict-20261222.md

## smooth-ray-counts-default
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/801
- session: Claude Code on the web, https://claude.ai/code/session_016nhQ8QuwkJubUJ11ekq2Wb
- location: cloud session (no worktree on the laptop)
- status: library-dev
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/802
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/992
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/409
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/802
- next: merge PyAutoArray#802 first, then PyAutoLens#992 and autolens_workspace_test#409 straight after (test numbers only); the Delaunay result and the list of workspace scripts to re-pin go on the PR; then the human decides on the merge
- prompt: active/smooth_ray_counts_default.md
- tier: supervised (interactive); the human merges
- heart-red-override: live human, 2026-12-28, this session: asked to start this PR "as a draft with no merge, even if Heart is still RED", answered "Yes do the merge and then do the pr which makes it default." RED: release validation FAILED (stage integrate); PyAutoHeart/Release Integrate: failure; PyAutoHeart/workflows/Release Integrate: failure; PyAutoHeart/workflows/Workspace Smoke: failure; Release readiness: release validation FAILED (stage integrate); autolens_test: red; Workspace validation: NOT ready — 1657p / 3f / 99s @ cloud#52091287913; test_run: red; autolens: red; Release validation: NOT release_ready — v2026.12.28.1.dev95401 profile=release (2026-12-28T02:01:29+00:00); validation_report/stages/integrate: fail; PyAutoBrain: red; autolens_inference: red; Worktree drift: 3 orphan / 0 missing / 2 dirty
- heart-red-override: live human, 2026-12-28, this session: asked to open the PyAutoLens PR "as a draft with no merge, even though Heart is still RED", answered "yes open the PyAutoLens PR as a draft". Same RED reasons.
- heart-red-override: live human, 2026-12-28, this session: asked to open a draft PR in autolens_workspace_test "with no merge, even though Heart is still RED", answered "yes open the autolens_workspace_test PR as a draft". Same RED reasons.
- repos:
  - PyAutoArray: claude/optimistic-lamport-a2t7zf
  - PyAutoLens: claude/optimistic-lamport-a2t7zf
  - autolens_workspace_test: claude/optimistic-lamport-a2t7zf
