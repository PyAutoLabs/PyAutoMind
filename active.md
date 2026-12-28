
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
- conflict-override: make-delaunay-smooth — live human, 2026-12-28, asked "Do you want me to override the `pulse-experiment-cards` claim on `autolens_profiling` for this task, so I can push the scripts and results to `claude/tender-mayer-0qwj5w` there?" and answered "Yes, override the pulse-experiment-cards claim and push the scripts"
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

## make-delaunay-smooth
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/806
- issued: 2026-12-28
- session: claude.ai cloud session
- location: cloud session with clones, no task worktree
- status: research; phases 1-3 running in the cloud session, no library change
- prompt: active/make_delaunay_smooth.md
- heart-red-override: live human, 2026-12-28, this session: asked "Do you override Heart RED for `make_delaunay_smooth`, so that I can open the issue, run phases 1–3 and push the scripts, results and notes to `claude/tender-mayer-0qwj5w` in `autolens_profiling` and PyAutoMind, with no library change and no merge?" and answered "Yes, override Heart RED and run phases 1–3". RED reasons: listed on the issue
- tier: judge — merge mode: human /prm
- repos:
  - autolens_profiling: claude/tender-mayer-0qwj5w

## ep-laplace-gamma-beta
- issue: none; follow-up of PyAutoMind#671 (closed)
- issued: 2026-12-28
- session: claude.ai cloud session
- location: cloud session with clones, no task worktree
- status: PR open, awaiting /prm
- prompt: active/laplace_fits_of_ep_factors_on_gamma.md
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1912
- note: CI of the first push failed on two legs: the known SIGTERM test, and a new test of this PR that showed a real bug (rounding decided whether a sum was used); fixed in the second push. Task 1 of 4. LaplaceOptimiser fits Gamma and Beta variables in log/logit space, with the mean and variance summed over a lattice. Task 2's workspace script does not need it
- tier: judge — merge mode: human /prm
- repos:
  - PyAutoFit: claude/funny-heisenberg-79rkza-gamma-beta-laplace

## ep-exact-factors-in-factor-graph
- issue: none; follow-up of PyAutoMind#671 (closed)
- issued: 2026-12-28
- session: claude.ai cloud session
- location: cloud session with clones, no task worktree
- status: PR open, awaiting /prm
- prompt: active/use_the_exact_ep_factors_in_a.md
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1911
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/138
- note: task 2 of 4, both slices. Merge the library PR first: the script needs it
- tier: judge — merge mode: human /prm
- repos:
  - PyAutoFit: claude/funny-heisenberg-79rkza-exact-in-factor-graph
  - autofit_workspace_test: claude/funny-heisenberg-79rkza

## ep-constant-cost-per-update
- issue: none; follow-up of PyAutoMind#671 (closed)
- issued: 2026-12-28
- session: claude.ai cloud session
- location: cloud session with clones, no task worktree
- status: PR open, awaiting /prm
- prompt: active/constant_cost_per_update_for_an_ep.md
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1910
- note: task 3 of 4, both slices. Results change by rounding with more than 100 factors per variable (accepted on PyAutoMind#671, question 3); Laplace fits amplify that, up to 1.5e-7 sigma (accepted by the human on 2026-12-28). CI: test_sigusr1_then_sigterm_in_a_fitting_process failed on two legs, which is draft/bug/autofit/a_fit_sometimes_ignores_sigterm_after_sigusr1.md; re-run on 2026-12-28 as the human allowed
- tier: judge — merge mode: human /prm
- repos:
  - PyAutoFit: claude/funny-heisenberg-79rkza-constant-cost

## ep-compile-once-every-search
- issue: none; follow-up of PyAutoMind#671 (closed)
- issued: 2026-12-28
- session: claude.ai cloud session
- location: cloud session with clones, no task worktree
- status: PR open, awaiting /prm
- prompt: active/reuse_the_compiled_likelihood_for_every_kind.md
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1913
- note: task 4 of 4. Latent variables, and the likelihood of Emcee and Zeus fits, are compiled once by default (the human accepted on 2026-12-28 that the last digit of some log posteriors changes). PYAUTO_JAX_EP_REUSE_LOG_POSTERIOR=0 turns the second off
- tier: judge — merge mode: human /prm
- repos:
  - PyAutoFit: claude/funny-heisenberg-79rkza-compile-once
