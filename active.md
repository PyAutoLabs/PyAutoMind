
## profiling-block-format
- conflict-override: joint-inversion-p8b may share autolens_profiling on its own branch (human, in chat 2026-12-22)
- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/571
- issued: 2026-12-22
- session: Claude desktop (WSL), 8f9109a1-de74-49d0-99e1-8760b269101b
- status: library-dev
- prompt: active/profiling_block_format.md
- worktree: ~/Code/PyAutoLabs-wt/profiling-block-format
- tier: supervised; the human approved fix, review and merge once green in chat 2026-12-22 ("Fix and merge")
- coordination: blocks lens-likelihood-properties (#570), which merges after it; edits only scripts/misc/likelihood_breakdown
- repos:
  - autolens_profiling: feature/profiling-block-format

## lens-likelihood-properties
- conflict-override: joint-inversion-p8b may share autolens_profiling on its own branch (human, in chat 2026-12-22)
- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/570
- issued: 2026-12-22
- session: Claude desktop (WSL), 8f9109a1-de74-49d0-99e1-8760b269101b
- status: library-dev
- prompt: active/lens_properties.md
- worktree: ~/Code/PyAutoLabs-wt/lens-likelihood-properties
- tier: supervised, --auto launched by the human in chat 2026-12-22 ("Prm and then continue can you do 3 more phases in auto mode?"); ends at PR-open; merge mode: human /prm
- coordination: shares autolens_profiling with positions-source-jacobian-default-rerun-note (#567); edits none of its files
- repos:
  - autolens_profiling: feature/lens-likelihood-properties

## pulse-likelihood-properties
- issue: https://github.com/PyAutoLabs/PyAutoPulse/issues/118
- issued: 2026-12-22
- session: Claude desktop (WSL), 8f9109a1-de74-49d0-99e1-8760b269101b
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoPulse/pull/119
- prompt: active/pulse_likelihood_sections.md
- worktree: ~/Code/PyAutoLabs-wt/pulse-likelihood-properties
- tier: supervised, --auto launched by the human in chat 2026-12-22 ("Prm and then continue can you do 3 more phases in auto mode?"); ends at PR-open; merge mode: human /prm
- coordination: built alongside lens-likelihood-properties to the record format already in REFERENCE.md
- repos:
  - PyAutoPulse: feature/pulse-likelihood-properties

## matern-evidence-without-jitter
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/775
- issued: 2026-12-22
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.6)
- status: library-dev (human in chat 2026-12-22: "Build it", to an open PR)
- prompt: active/matern_evidence_without_jitter.md
- epic: regularization-evidence-precision
- worktree: ~/Code/PyAutoLabs-wt/matern-evidence-without-jitter
- note: stacked on matern-relative-jitter (PyAutoArray#772), same session
- repos:
  - PyAutoArray: feature/matern-evidence-without-jitter

## matern-relative-jitter
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/771
- issued: 2026-12-22
- session: claude-code desktop (WSL), ~/Code/PyAutoLabs session (Opus 5.6)
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/772
- scale prior: not changed; the human ruled out a cap (2026-12-22). The jitter-free evidence removes the need: active/matern_evidence_without_jitter.md
- prompt: active/matern_relative_jitter_default.md
- epic: regularization-evidence-precision (phase 2 of 3)
- worktree: ~/Code/PyAutoLabs-wt/matern-relative-jitter
- conflict-override: matern-evidence-without-jitter shares PyAutoArray on its own branch, stacked on this one (same session, 2026-12-22)
- repos:
  - PyAutoArray: feature/matern-relative-jitter
- tier: judge — merge mode: human /prm

## joint-figures-per-band
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/905
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/970
- prompt: active/joint_figures_one_source_and_stack_per_band.md
- status: library-shipped, awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/906
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/971
- autonomy: supervised
- worktree: ~/Code/PyAutoLabs-wt/joint-figures-per-band
- repos:
  - PyAutoGalaxy: feature/joint-figures-per-band
  - PyAutoLens: feature/joint-figures-per-band

## joint-inversion-p8c
- issue: https://github.com/PyAutoLabs/autolens_inference/issues/93
- prompt: active/joint_inversion_p8c_colour_inference.md
- status: workspace-dev
- autonomy: supervised
- worktree: ~/Code/PyAutoLabs-wt/joint-inversion-p8c
- repos:
  - autolens_inference: feature/joint-inversion-p8c

## joint-inversion-p8b
- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/572
- prompt: active/joint_inversion_p8b_colour_profiling.md
- status: workspace-dev
- autonomy: supervised
- worktree: ~/Code/PyAutoLabs-wt/joint-inversion-p8b
- repos:
  - autolens_profiling: feature/joint-inversion-p8b

## joint-inversion-p8a
- issue: https://github.com/PyAutoLabs/autolens_visualization/issues/27
- prompt: active/joint_inversion_p8a_colour_figures.md
- status: workspace-shipped, Eyes review PASSED by the human 2026-12-22; awaiting-merge, after joint-figures-per-band
- workspace-pr: https://github.com/PyAutoLabs/autolens_visualization/pull/28
- autonomy: supervised
- worktree: ~/Code/PyAutoLabs-wt/joint-inversion-p8a
- repos:
  - autolens_visualization: feature/joint-inversion-p8a

## joint-inversion-p7
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/768
- issued: 2026-12-22
- session: claude-code desktop (WSL), Opus 5.6, --auto; session ID unavailable
- status: workspace-shipped, awaiting-merge (after autolens_workspace#767 and the next library release)
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/769
- prompt: active/joint_inversion_p7_wavelength_dependence.md
- epic: joint-inversion (phase 7)
- release-gate: PyAutoArray
- release-gate: PyAutoGalaxy
- release-gate: PyAutoLens
- worktree: ~/Code/PyAutoLabs-wt/joint-inversion-p7
- repos:
  - autolens_workspace: feature/joint-inversion-p7
- note: stacked on joint-inversion-p3 (autolens_workspace#767), which merges first
- tier: judge — merge mode: human /prm

## joint-inversion-p3
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/766
- issued: 2026-12-22
- session: claude-code desktop (WSL), Opus 5.6, --auto; session ID unavailable
- status: workspace-shipped, awaiting-merge (after the next library release; PyAutoLens#962 is merged)
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/767
- prompt: active/joint_inversion_p3_same_wavelength.md
- epic: joint-inversion (phase 3)
- release-gate: PyAutoArray
- release-gate: PyAutoGalaxy
- release-gate: PyAutoLens
- conflict-override: joint-inversion-p7 may share autolens_workspace on its own branch, stacked on this one (human, in chat 2026-12-22)
- worktree: ~/Code/PyAutoLabs-wt/joint-inversion-p3
- repos:
  - autolens_workspace: feature/joint-inversion-p3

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

## intake-memory-workspace-root
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/723
- issued: 2026-11-25
- status: issued
- prompt: active/intake_apply_crashes_on_memory_citations_when.md
- summary: |
    Filed 2026-11-25 from a Science session; the filing session skipped create_issue step 4, so this row was backfilled during the repo cleanup. Not started: no worktree or branch yet.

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

## start-here-multistart-compile-time
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/757
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (877f7249-30db-4c75-9c01-a506ac0e26a8)
- status: awaiting-input
- question: https://github.com/PyAutoLabs/autolens_workspace/issues/757#issuecomment-7917973465
- prompt: active/start_here_multistart_compile_time.md
- note: no repo claim, branch or worktree. Does not reproduce: last 10 Release Integrate runs (12-13..12-21) PASS start_here.py in 64-106 s (witness cap 900 s); local release-profile run compiles the 48-wide vmapped JAX objective in ~50 s (JAX · CPU · fp64), 2:44 wall. Premise check ok (autolens_workspace@00353853, PyAutoFit@6bbd287f).
- next: (a) retire; (b, recommended) workspace PR dropping BUILD_SCRIPT_TIMEOUT 3600 from the imaging/start_here release-profile override; (c) b plus explicit batch_size in start_here.py
- tier: glance — merge mode: human /prm

## positions-source-jacobian-default-rerun-note
- conflict-override: joint-inversion-p8b may share autolens_profiling on its own branch (human, in chat 2026-12-22)
- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/566
- issued: 2026-12-21
- session: shift worker 2026-12-21-pm (703e8d00-d321-498a-9f29-ebe5389812ae)
- status: pr-open
- worktree: ~/Code/PyAutoLabs-wt/positions-source-jacobian-default-rerun-note
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/567
- next: PR open, labelled decision-taken (no plain-lane rerun: jacobian/magnification fused per-call ratio 1.01 on laptop); human /prm
- prompt: active/positions_source_jacobian_default_rerun_note.md
- tier: glance — merge mode: auto-merge on green if the Witness passes after a merge slot (effective level supervised)
- heart-ack:
  - [red] release validation FAILED (stage integrate)
- repos:
  - autolens_profiling: feature/positions-source-jacobian-default-rerun-note

## insight-gaussian-x3-release-drift-verdict-20261222
- adaptation-step: insight/gaussian-x3-release-drift/nss_blend_release_check
- issued: 2026-12-22
- status: awaiting-ruling
- proposal: PyAutoInsight/proposals/gaussian-x3-release-drift-nss-blend-release-check.md
- workspace-pr: https://github.com/PyAutoLabs/PyAutoInsight/pull/58
- prompt: active/insight-gaussian-x3-release-drift-verdict-20261222.md

## heart-recovery-in-auto
- coordination: remodelling-discovery (human approved phase 2 only, isolated files, no shared infrastructure); hold-clock-unregistered (test helper only, separate files)
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/932
- issued: 2026-12-22
- session: Claude desktop (WSL), e6929bc0-0574-455f-b302-a5e438df4f40
- status: awaiting-merge
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/937
- prompt: active/heart_recovery_in_auto.md
- worktree: ~/Code/PyAutoLabs-wt/heart-recovery-in-auto
- tier: supervised, --auto launched by the human in chat 2026-12-22; ends at PR-open; merge mode: human /prm
- coordination: heart-incident-dashboard (phase 6, same epic and session) is stacked on this branch, launched in auto mode by the human in chat 2026-12-22
- repos:
  - PyAutoBrain: feature/heart-recovery-in-auto

## certified-solve-speed
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/969
- issued: 2026-12-22
- session: claude-code desktop (WSL), Opus 5.6; session ID unavailable
- status: research (timing runs in Science/development/cluster_solver_flags, RAL only; no claim/worktree)
- prompt: active/cluster_usability_certified_solve_speed.md
- next: RAL jobs submitted 2026-12-22 on the human's go: smoke 425138, A100 425139, CPU 425143 (arrays start only if the smoke passes); pull with hpc/sync, run scripts/speed/summarise.py, then stop for the human's decision
- tier: judge — merge mode: human /prm

## remodelling-discovery
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/936
- issued: 2026-12-22
- session: Codex (WSL), ID unavailable
- status: library-dev
- prompt: active/remodelling_discovery.md
- worktree: ~/Code/PyAutoLabs-wt/remodelling-discovery
- tier: supervised, human /prm
- coordination: heart-recovery-in-auto (human approved phase 2 only, separate files); heart-incident-dashboard (human approved in chat 2026-12-22, separate files); hold-clock-unregistered (test helper only, separate files)
- repos:
  - PyAutoBrain: feature/remodelling-discovery

## heart-incident-dashboard
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/933
- issued: 2026-12-22
- session: Claude desktop (WSL), e6929bc0-0574-455f-b302-a5e438df4f40
- status: library-dev
- prompt: active/heart_incident_verification_and_dashboard.md
- worktree: ~/Code/PyAutoLabs-wt/heart-incident-dashboard
- tier: supervised, --auto launched by the human in chat 2026-12-22 ("Continue auto mode"); ends at PR-open; merge mode: human /prm
- coordination: stacked on heart-recovery-in-auto (PyAutoBrain#937), same epic and session; merges after it; shares PyAutoBrain with remodelling-discovery, approved by the human in chat 2026-12-22; hold-clock-unregistered (test helper only, separate files)
- repos:
  - PyAutoBrain: feature/heart-incident-dashboard

## hold-clock-unregistered
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/938
- issued: 2026-12-22
- session: Claude desktop (WSL), e6929bc0-0574-455f-b302-a5e438df4f40
- status: library-dev
- prompt: active/hold_clock_unregistered_modules.md
- worktree: ~/Code/PyAutoLabs-wt/hold-clock-unregistered
- tier: supervised, human /prm; the human asked for it in chat 2026-12-22, from a brief that named the other PyAutoBrain claims
- coordination: tests/_helpers.py and its tests only; no file shared with heart-recovery-in-auto, heart-incident-dashboard or remodelling-discovery
- repos:
  - PyAutoBrain: feature/hold-clock-unregistered
