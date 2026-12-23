# Questions

Parked questions from shift workers, waiting for the human (M3.5,
PyAutoBrain#645). The shift watcher adds entries through its one Mind writer;
a `/questions` chat (PyAutoBrain `skills/questions`) answers, defers or drops
them with `scripts/questions_edit.py`. Never edit by hand: the section an
entry sits under is its state, and `lifecycle.py check` validates the file.
An answer releases the parked task: the next shift resumes it with the answer
in its prompt. Kind `ruling` is filed by the readiness pass (PyAutoBrain
`batch ready`, M3.3) for a gate on a queued task: it carries `gate:`, may have
no `issue:`, never holds or releases a parked task, and answering it records
the ruling on the prompt.

```markdown
### Q<n>. <task> — <short ask>
- task: draft/<work-type>/<target>/<name>.md
- issue: https://github.com/<owner>/<repo>/issues/<n>
- kind: question
- gate: <kebab-case slug>         (kind ruling only; a ruling may have no issue:)
- ask: <one line>
- options: (a) <first> · (b) <second>
- shift: <slot>
- asked: <YYYY-MM-DDTHH:MMZ>
- worker: <session key>
```

## Open

## Deferred      <!-- entries add: - until: YYYY-MM-DD (absent: until the next sitting) -->

## Answered      <!-- entries add: - answered: <time> by <login> (chat|issue), - answer:, - answer-comment: <url> -->

### Q47. maint_no_run_autolens_workspace_test_misc_database_scrape_multi_an — multi_analysis_jax scrape needs ~1300s on CI vs the 300s cap (and has…
- task: active/maint_no_run_autolens_workspace_test_misc_database_scrape_multi_an.md
- issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/380
- kind: question
- ask: multi_analysis_jax scrape needs ~1300s on CI vs the 300s cap (and has a latent grid_offset crash). How should it be handled?
- options: (a) A: cut search budgets ~10x, keep 5 stages, fix crash, un-park if CI retime fits · (b) B: drop pixelization stages, fix crash, un-park · (c) C: keep parked (release-only), fix crash, record measured reason · (d) D: retire the script if slam_*_jax siblings cover it
- shift: 2026-12-03-pm
- asked: 2026-12-03T13:35Z
- worker: 82ea7d39
- answered: 2026-12-03T17:40Z by Jammy2211 (chat)
- answer: none of A–D: run the scrape scripts under PYAUTO_TEST_MODE=2 in smoke after fixing the scrape path, two PyAutoGalaxy aggregator reload bugs and two script bugs; rename dropping _jax. Started via start_dev in chat (pilot: Science/scratch/scrape_test_mode_2026-12-03/).

### Q3. dataset_model_free_grid_offset_pytree_roundtrip — PyAutoFit is claimed by ep-projected-model-shared-prior (#1773). No f…
- task: active/dataset_model_free_grid_offset_pytree_roundtrip.md
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1777
- kind: question
- ask: PyAutoFit is claimed by ep-projected-model-shared-prior (#1773). No files overlap. Allow a separate worktree off main for this fix?
- options: (a) Override: separate worktree off main now (recommended) · (b) Wait until #1773 merges · (c) Drop: blocks nothing today
- shift: 2026-11-16-pm
- asked: 2026-11-16T18:38Z
- worker: b778571d
- answered: 2026-11-16T18:42Z by Jammy2211 (issue)
- answer: Use 1: (a) override — separate worktree off main for this fix alongside #1773, since no files overlap.
- answer-comment: https://github.com/PyAutoLabs/PyAutoFit/issues/1777#issuecomment-6925624924

### Q1. cluster_regime_narrative — The `features/extended_source/` example and the `autolens_workspace_t…
- task: active/cluster_regime_narrative.md
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/670
- kind: question
- ask: The `features/extended_source/` example and the `autolens_workspace_test` script are parked with a question on the issue (`awaiting-input`): which data, how the mass model is handed off, and whether…
- shift: 2026-11-14-pm2
- asked: 2026-11-14T17:56Z
- worker: a033837e
- answered: 2026-11-18 by Jammy2211 (chat)
- answer: Not now — cluster extended sources will not be developed for a while. The questions moved unanswered to draft/feature/workspaces/cluster_pixelized_analysisfactor.md ("Deferred"); prose half merged as autolens_workspace#671.
- answer-comment: https://github.com/PyAutoLabs/autolens_workspace/issues/670#issuecomment-6974154944

### Q8. results_library_p5c_dr1_census — `results_library_p5c_dr1_census` cannot start: repo PyAutoFit is clai…
- task: draft/feature/autofit/results_library_p5c_dr1_census.md
- kind: ruling
- gate: claimed
- ask: `results_library_p5c_dr1_census` cannot start: repo PyAutoFit is claimed by `ep-projected-model-shared-prior` in active.md with no coordination line naming it.
- options: (a) wait for ep-projected-model-shared-prior to ship · (b) record a coordination line · (c) drop it from the queue
- shift: ready-2026-11-18
- asked: 2026-11-18T09:23Z
- worker: readiness pass
- answered: 2026-11-18T09:35Z by Jammy2211 (chat)
- answer: (b) record a coordination line: the census touches only PyAutoCortex and reads released PyAutoFit on RAL, so it shares PyAutoFit with ep-projected-model-shared-prior with no file overlap. Coordination line added to that claim in active.md.

### Q4. hpc_sync_submit_pass_time_requeue_env — `hpc_sync_submit_pass_time_requeue_env` is Unattended: never, so no s…
- task: draft/feature/autolens_inference/hpc_sync_submit_pass_time_requeue_env.md
- kind: ruling
- gate: unattended
- ask: `hpc_sync_submit_pass_time_requeue_env` is Unattended: never, so no shift starts it.
- options: (a) make it ready (slice or size it) · (b) keep it for an attended session · (c) drop it from the queue
- shift: ready-2026-11-18
- asked: 2026-11-18T09:23Z
- worker: readiness pass
- answered: 2026-11-18T12:14Z by Jammy2211 (chat)
- answer: (a) make it ready: slice or size it so a shift can start it

### Q6. numba_wtilde_validation_legs_stall_nautilus — `numba_wtilde_validation_legs_stall_nautilus` is Unattended: never, s…
- task: draft/research/autolens_inference/numba_wtilde_validation_legs_stall_nautilus.md
- kind: ruling
- gate: unattended
- ask: `numba_wtilde_validation_legs_stall_nautilus` is Unattended: never, so no shift starts it.
- options: (a) make it ready (slice or size it) · (b) keep it for an attended session · (c) drop it from the queue
- shift: ready-2026-11-18
- asked: 2026-11-18T09:23Z
- worker: readiness pass
- answered: 2026-11-18T12:14Z by Jammy2211 (chat)
- answer: (a) make it ready: slice or size it so a shift can start it

### Q9. results_library_p5c_dr1_census — `results_library_p5c_dr1_census` is Unattended: never, so no shift st…
- task: draft/feature/autofit/results_library_p5c_dr1_census.md
- kind: ruling
- gate: unattended
- ask: `results_library_p5c_dr1_census` is Unattended: never, so no shift starts it.
- options: (a) make it ready (slice or size it) · (b) keep it for an attended session · (c) drop it from the queue
- shift: ready-2026-11-18
- asked: 2026-11-18T09:23Z
- worker: readiness pass
- answered: 2026-11-18T12:14Z by Jammy2211 (chat)
- answer: (a) make it ready: slice or size it so a shift can start it

### Q10. results_library_p5c_dr1_census — `results_library_p5c_dr1_census` is Autonomy: human-required, so a sh…
- task: draft/feature/autofit/results_library_p5c_dr1_census.md
- kind: ruling
- gate: human-required
- ask: `results_library_p5c_dr1_census` is Autonomy: human-required, so a shift worker would park at ship.
- options: (a) lower it to supervised · (b) keep it for an attended session · (c) drop it from the queue
- shift: ready-2026-11-18
- asked: 2026-11-18T09:23Z
- worker: readiness pass
- answered: 2026-11-18T12:14Z by Jammy2211 (chat)
- answer: (a) lower it to supervised

### Q7. hpc_campaign_epic — Epic hpc-campaign is queued but no next-phase prompt is filed (no ope…
- task: draft/research/autofit/hpc_campaign_epic.md
- kind: ruling
- gate: no-next-phase
- ask: Epic hpc-campaign is queued but no next-phase prompt is filed (no open Phase: member in draft/ or active/).
- options: (a) file the next phase's prompt · (b) close the epic · (c) drop it from the queue
- shift: ready-2026-11-18
- asked: 2026-11-18T09:23Z
- worker: readiness pass
- answered: 2026-11-18T12:14Z by Jammy2211 (chat)
- answer: (a) file the next phase's prompt — the human asked for it to be done now

### Q11. campaign_fill_submit_without_dependency — `campaign_fill_submit_without_dependency` cannot start: repo PyAutoFi…
- task: draft/feature/autofit/campaign_fill_submit_without_dependency.md
- kind: ruling
- gate: claimed
- ask: `campaign_fill_submit_without_dependency` cannot start: repo PyAutoFit is claimed by `compound-prior-model-json` in active.md with no coordination line naming it.
- options: (a) wait for compound-prior-model-json to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-11-18-pm
- asked: 2026-11-18T17:32Z
- worker: readiness pass
- answered: 2026-11-18T17:44Z by Jammy2211 (chat)
- answer: (a) — the gate is clear: compound-prior-model-json shipped (PyAutoFit#1783 merged 2026-11-18T17:40Z by human /prm) and its active.md claim is released; PyAutoFit is free for this task.

### Q12. campaign_per_stage_status_root — `campaign_per_stage_status_root` cannot start: repo PyAutoFit is clai…
- task: draft/feature/autofit/campaign_per_stage_status_root.md
- kind: ruling
- gate: claimed
- ask: `campaign_per_stage_status_root` cannot start: repo PyAutoFit is claimed by `compound-prior-model-json` in active.md with no coordination line naming it.
- options: (a) wait for compound-prior-model-json to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-11-18-pm
- asked: 2026-11-18T17:32Z
- worker: readiness pass
- answered: 2026-11-18T17:44Z by Jammy2211 (chat)
- answer: (a) — the gate is clear: compound-prior-model-json shipped (PyAutoFit#1783 merged 2026-11-18T17:40Z by human /prm) and its active.md claim is released; PyAutoFit is free for this task.

### Q13. campaign_zip_complete_pattern — `campaign_zip_complete_pattern` cannot start: repo PyAutoFit is claim…
- task: draft/feature/autofit/campaign_zip_complete_pattern.md
- kind: ruling
- gate: claimed
- ask: `campaign_zip_complete_pattern` cannot start: repo PyAutoFit is claimed by `compound-prior-model-json` in active.md with no coordination line naming it.
- options: (a) wait for compound-prior-model-json to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-11-18-pm
- asked: 2026-11-18T17:32Z
- worker: readiness pass
- answered: 2026-11-18T17:44Z by Jammy2211 (chat)
- answer: (a) — the gate is clear: compound-prior-model-json shipped (PyAutoFit#1783 merged 2026-11-18T17:40Z by human /prm) and its active.md claim is released; PyAutoFit is free for this task.

### Q5. numba_wtilde_validation_legs_stall_nautilus — `numba_wtilde_validation_legs_stall_nautilus` cannot start: repo PyAu…
- task: draft/research/autolens_inference/numba_wtilde_validation_legs_stall_nautilus.md
- kind: ruling
- gate: claimed
- ask: `numba_wtilde_validation_legs_stall_nautilus` cannot start: repo PyAutoArray is claimed by `galaxy-duplicate-pytree-registration` in active.md with no coordination line naming it.
- options: (a) wait for galaxy-duplicate-pytree-registration to ship · (b) record a coordination line · (c) drop it from the queue
- shift: ready-2026-11-18
- asked: 2026-11-18T09:23Z
- worker: readiness pass
- answered: 2026-11-18T17:44Z by Jammy2211 (chat)
- answer: (a) — the gate is clear: galaxy-duplicate-pytree-registration shipped (PyAutoArray#702, completed in Mind 8918e26d2) and its active.md claim is released; PyAutoArray is free for this task.

### Q18. latent_total_source_flux_jax_vs_numpy_regression — The jit-vs-NumPy total_source_flux gap no longer reproduces (green on…
- task: active/latent_total_source_flux_jax_vs_numpy_regression.md
- issue: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/issues/137
- kind: question
- ask: The jit-vs-NumPy total_source_flux gap no longer reproduces (green on main CI 2026-11-16 and locally). How should the bug be closed?
- options: (a) Close as fixed upstream; file the hpc/sync items as their own prompt (recommended) · (b) Bisect the library commits from 09-30 to 11-16 to name the root cause, then close · (c) Keep it open; fix only the hpc/sync items under #137
- shift: 2026-11-20-am
- asked: 2026-11-20T08:43Z
- worker: 8333550b
- answered: 2026-11-20T11:55Z by Jammy2211 (issue)
- answer: 1 — (a) close as fixed upstream; file the hpc/sync items as their own prompt
- answer-comment: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/issues/137#issuecomment-7038440330

### Q19. slam_simultaneous_subhalo_grid_search_fits_last — SLaM simultaneous grid-search fix is blocked: SearchGridSearch over a…
- task: active/slam_simultaneous_subhalo_grid_search_fits_last.md
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/683
- kind: question
- ask: SLaM simultaneous grid-search fix is blocked: SearchGridSearch over a FactorGraphModel crashes in PyAutoFit make_result (KeyError). How to proceed?
- options: (a) Fix PyAutoFit first (follow-up draft queued), then resume this branch (recommended) · (b) Ship a workspace-only interim: grid search on band 0 with its dataset_model, documented as single-band · (c) Leave the stage as is with a note in the script; close #683
- shift: 2026-11-20-am
- asked: 2026-11-20T09:06Z
- worker: 24ac8476
- answered: 2026-11-20T11:56Z by Jammy2211 (issue)
- answer: 1 — (a) fix PyAutoFit first (the queued follow-up draft/bug/autofit/grid_search_factor_graph_make_result_keyerror.md), then resume branch feature/slam-simultaneous-subhalo-grid-search and open the PR
- answer-comment: https://github.com/PyAutoLabs/autolens_workspace/issues/683#issuecomment-7038127994

### Q20. numba_wtilde_validation_legs_stall_nautilus — Phase-4 stalls explained (rectangular SMA is flat on every route; dat…
- task: active/numba_wtilde_validation_legs_stall_nautilus.md
- issue: https://github.com/PyAutoLabs/autolens_inference/issues/73
- kind: question
- ask: Phase-4 stalls explained (rectangular SMA is flat on every route; datacube ~50% not-PD and unreproducible in-run values). Which remedy per leg?
- options: (a) Rect: raise SMA S/N + rerun both routes; Datacube: 1 CPU-h RAL worker-vs-serial test first (recommended) · (b) Rect: guard zero adapt image, record unmeasurable; Datacube: shrink mesh or raise prior floor, rerun · (c) Record both as limitations only; mark the #59 rows invalid · (d) Other (answer on the issue)
- shift: 2026-11-20-am
- asked: 2026-11-20T09:22Z
- worker: da579b3a
- answered: 2026-11-20T11:57Z by Jammy2211 (issue)
- answer: do a and d — rectangular SMA: raise the SMA cell's S/N, re-simulate and rerun the rectangular legs on both routes; datacube SMA: first run the ~1 CPU-hour controlled RAL test on current main (frozen points re-evaluated inside a Nautilus-style worker pool vs serial) before choosing a remedy
- answer-comment: https://github.com/PyAutoLabs/autolens_inference/issues/73#issuecomment-7038206561

### Q17. sed_chain_waveband_fit_can_spin_forever — SED waveband hang: n_like_max=50000 already exists but caps calls, no…
- task: active/sed_chain_waveband_fit_can_spin_forever.md
- issue: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/issues/136
- kind: question
- ask: SED waveband hang: n_like_max=50000 already exists but caps calls, not time. Which cap, and who runs the RAL repro/witness?
- options: (a) (1) Wall-clock cap: PyAutoFit Nautilus timeout + pipeline constants, marker, test (recommended) · (b) (2) Pipeline only: lower n_like_max named constant + capped marker + test · (c) (3) Close as covered by SED_SKIP_BANDS gap-fill
- shift: 2026-11-20-am
- asked: 2026-11-20T08:41Z
- worker: 79ac305d
- answered: 2026-11-20T12:05Z by Jammy2211 (issue)
- answer: 1 — (a) wall-clock cap: library-first PyAutoFit PR adding a timeout to af.Nautilus, then the pipeline PR with per-band WAVEBAND_TIMEOUT_S, a lower named WAVEBAND_N_LIKE_MAX, a capped marker, QA column and a fast test
- answer-comment: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/issues/136#issuecomment-7039080077

### Q14. cti_upkeep_epic — `cti_upkeep_epic` cannot start: repo PyAutoHeart is claimed by `colab…
- task: draft/maintenance/autocti/cti_upkeep_epic.md
- kind: ruling
- gate: claimed
- ask: `cti_upkeep_epic` cannot start: repo PyAutoHeart is claimed by `colab_gate_colossus_rationale_is_stale_once` in active.md with no coordination line naming it.
- options: (a) wait for colab_gate_colossus_rationale_is_stale_once to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-11-19-pm2
- asked: 2026-11-19T21:49Z
- worker: readiness pass
- answered: 2026-11-23T09:43Z by human (chat)
- answer: (a) waited: colab_gate_colossus_rationale_is_stale_once has shipped (complete/2026/11/colab-gate-colossus-rationale-is-stale-once.md), so the PyAutoHeart claim is released and this gate no longer applies.

### Q26. sparse_terms_nufft_origin_and_mask_compatibility — Should this task include a coordinated PyAutoGalaxy PR to preserve th…
- task: active/sparse_terms_nufft_origin_and_mask_compatibility.md
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/707
- kind: question
- ask: Should this task include a coordinated PyAutoGalaxy PR to preserve the mask fingerprint through FITS reload?
- options: (a) Include PyAutoGalaxy and coordinate the reader change with the aggregator-reload task. · (b) Ship the two PyAutoArray fixes first and track the FITS round trip separately.
- shift: 2026-11-23-am3
- asked: 2026-11-23T11:37Z
- worker: codex:1b72ba278ac443b1bf858031a61c1c9a
- answered: 2026-11-23T16:59Z by Jammy2211 (issue)
- answer: go with the recommendation
- answer-comment: https://github.com/PyAutoLabs/PyAutoArray/issues/707#issuecomment-7107940971

### Q27. sensitivity_slam_source_pixelized_mappervalued — Which subhalo should the pixelized sensitivity example inject and fit?
- task: complete/2026/11/sensitivity-slam-source-pixelized-mappervalued.md
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/685
- kind: question
- ask: Which subhalo should the pixelized sensitivity example inject and fit?
- options: (a) Keep spherical Ludlow NFW and express the injection and fit prior using mass_at_200. · (b) Use spherical generalized NFW with the script’s explicit inner slope 2.2 and concentration 12.
- shift: 2026-11-23-am3
- asked: 2026-11-23T11:41Z
- worker: codex:b1a928033a0d472f97e99ca81604b708
- answered: 2026-11-23T16:59Z by Jammy2211 (issue)
- answer: use Keep the declared spherical Ludlow NFW model. Use its mass_at_200 parameter, with a fixed injection of 10⁹ solar masses and a log-uniform fit prior from 10⁶ to 10¹² solar masses, following the sensitivity start_here example's parameterization.
- answer-comment: https://github.com/PyAutoLabs/autolens_workspace/issues/685#issuecomment-7107827909

### Q25. pr504_sibling_guards_net_gap_proxy — Open the Lens guard PR with the two pre-existing JIT timing failures…
- task: active/pr504_sibling_guards_net_gap_proxy.md
- issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/369
- kind: question
- ask: Open the Lens guard PR with the two pre-existing JIT timing failures documented, or wait for the separate cache fix?
- options: (a) Open the Lens PR with both timing failures documented · (b) Wait for the separate JIT-cache fix, then rerun the scripts
- shift: 2026-11-23-am3
- asked: 2026-11-23T11:25Z
- worker: codex:6c263331ed1148a5bab5c2774723a66f
- answered: 2026-11-23T17:03Z by Jammy2211 (chat)
- answer: Open the Lens PR now and document the two existing JIT timing failures.
- answer-comment: https://github.com/PyAutoLabs/autolens_workspace_test/issues/369#issuecomment-7108088891

### Q28. smoke_cache_stats_warnings_nameerror — Should the cache-stats repair wait for the active PyAutoHeart #364 cl…
- task: active/smoke_cache_stats_warnings_nameerror.md
- issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/365
- kind: question
- ask: Should the cache-stats repair wait for the active PyAutoHeart #364 claim to clear, or proceed in a separate coordinated worktree?
- options: (a) Resume once #364 releases PyAutoHeart · (b) Authorize separate coordinated worktrees
- shift: 2026-11-23-am3
- asked: 2026-11-23T11:46Z
- worker: codex:5fc344efb14046e589cd52ab4d7cf254
- answered: 2026-11-23T17:03Z by Jammy2211 (chat)
- answer: Resume the cache-statistics repair once the existing PyAutoHeart #364 claim clears through the approved PR merge.
- answer-comment: https://github.com/PyAutoLabs/PyAutoHeart/issues/365#issuecomment-7108095009

### Q15. cti_upkeep_epic — `cti_upkeep_epic` is Unattended: needs-slicing, so no shift starts it.
- task: draft/maintenance/autocti/cti_upkeep_epic.md
- kind: ruling
- gate: unattended
- ask: `cti_upkeep_epic` is Unattended: needs-slicing, so no shift starts it.
- options: (a) make it ready (slice or size it) · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-11-19-pm2
- asked: 2026-11-19T21:49Z
- worker: readiness pass
- answered: 2026-11-26T18:03Z by Jammy2211 (chat)
- answer: (a) make it ready: slice or size it so a shift can start it.

### Q16. cti_upkeep_epic — `cti_upkeep_epic` is Autonomy: human-required, so a shift worker woul…
- task: draft/maintenance/autocti/cti_upkeep_epic.md
- kind: ruling
- gate: human-required
- ask: `cti_upkeep_epic` is Autonomy: human-required, so a shift worker would park at ship.
- options: (a) lower it to supervised · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-11-19-pm2
- asked: 2026-11-19T21:49Z
- worker: readiness pass
- answered: 2026-11-26T18:06Z by Jammy2211 (chat)
- answer: (a) lower it to supervised.

### Q21. dr1_campaign_sed_status_root — `dr1_campaign_sed_status_root` waits for draft/feature/autofit/campai…
- task: draft/feature/euclid/dr1_campaign_sed_status_root.md
- kind: ruling
- gate: blocked-by
- ask: `dr1_campaign_sed_status_root` waits for draft/feature/autofit/campaign_per_stage_status_root.md (per-stage `status_root:` must be merged into PyAutoFit first) (its Blocked-by).
- options: (a) wait for draft/feature/autofit/campaign_per_stage_status_root.md (per-stage `status_root:` must be merged into PyAutoFi… · (b) remove the Blocked-by · (c) drop it from the queue
- shift: 2026-11-20-am
- asked: 2026-11-20T09:30Z
- worker: readiness pass
- answered: 2026-11-26T18:07Z by Jammy2211 (chat)
- answer: (a) wait for campaign_per_stage_status_root; blocker promoted to #1 of the autopilot queue.

### Q22. dr1_campaign_zip_success_checks — `dr1_campaign_zip_success_checks` waits for draft/feature/autofit/cam…
- task: draft/feature/euclid/dr1_campaign_zip_success_checks.md
- kind: ruling
- gate: blocked-by
- ask: `dr1_campaign_zip_success_checks` waits for draft/feature/autofit/campaign_zip_complete_pattern.md (`zip_complete` must accept a pattern in PyAutoFit first) (its Blocked-by).
- options: (a) wait for draft/feature/autofit/campaign_zip_complete_pattern.md (`zip_complete` must accept a pattern in PyAutoFit firs… · (b) remove the Blocked-by · (c) drop it from the queue
- shift: 2026-11-20-am
- asked: 2026-11-20T09:30Z
- worker: readiness pass
- answered: 2026-11-26T18:07Z by Jammy2211 (chat)
- answer: (a) wait for campaign_zip_complete_pattern; blocker promoted to the top of the autopilot queue.

### Q23. dr1_campaign_sed_status_root — `dr1_campaign_sed_status_root` cannot start: repo euclid_strong_lens_…
- task: draft/feature/euclid/dr1_campaign_sed_status_root.md
- kind: ruling
- gate: claimed
- ask: `dr1_campaign_sed_status_root` cannot start: repo euclid_strong_lens_modeling_pipeline is claimed by `sed-waveband-search-cap` in active.md with no coordination line naming it.
- options: (a) wait for sed-waveband-search-cap to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-11-23-am2
- asked: 2026-11-23T09:59Z
- worker: readiness pass
- answered: 2026-11-26T18:08Z by Jammy2211 (chat)
- answer: (a) resolved: sed-waveband-search-cap shipped 2026-11-24 and its euclid pipeline claim cleared.

### Q24. dr1_campaign_zip_success_checks — `dr1_campaign_zip_success_checks` cannot start: repo euclid_strong_le…
- task: draft/feature/euclid/dr1_campaign_zip_success_checks.md
- kind: ruling
- gate: claimed
- ask: `dr1_campaign_zip_success_checks` cannot start: repo euclid_strong_lens_modeling_pipeline is claimed by `sed-waveband-search-cap` in active.md with no coordination line naming it.
- options: (a) wait for sed-waveband-search-cap to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-11-23-am2
- asked: 2026-11-23T09:59Z
- worker: readiness pass
- answered: 2026-11-26T18:08Z by Jammy2211 (chat)
- answer: (a) resolved: sed-waveband-search-cap shipped 2026-11-24 and its euclid pipeline claim cleared.

### Q29. multi_dataset_jax_likelihood_delaunay_wrong_likelihood — Retire the September likelihood report now that fresh main passes, or…
- task: active/multi_dataset_jax_likelihood_delaunay_wrong_likelihood.md
- issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/371
- kind: question
- ask: Retire the September likelihood report now that fresh main passes, or provide the original inputs for a historical reproduction?
- options: (a) Retire the report · (b) Supply September g/r FITS files, stack revisions and configuration
- shift: 2026-11-24-am
- asked: 2026-11-24T08:07Z
- worker: codex:996ec11541bd477796142ec5b768b320
- answered: 2026-11-26T18:08Z by Jammy2211 (issue)
- answer: retire
- answer-comment: https://github.com/PyAutoLabs/autolens_workspace_test/issues/371#issuecomment-7127116263

### Q30. substructure_util_zero_padded_halo_slots_make — All four profile families pass the padded scan witness on main. Retir…
- task: draft/bug/autogalaxy/substructure_util_zero_padded_halo_slots_make.md
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/871
- kind: question
- ask: All four profile families pass the padded scan witness on main. Retire the duplicate draft or supply another failing population?
- options: (a) Retire the duplicate draft · (b) Supply a different failing population
- shift: 2026-11-24-am
- asked: 2026-11-24T08:32Z
- worker: codex:33cff8e853b042bc81657d044e7b878b
- answered: 2026-11-26T18:08Z by Jammy2211 (issue)
- answer: retire
- answer-comment: https://github.com/PyAutoLabs/PyAutoLens/issues/871#issuecomment-7127151259

### Q31. smoke_cache_stats_warnings_nameerror — see the question on the issue
- task: active/smoke_cache_stats_warnings_nameerror.md
- issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/365#issuecomment-7126294143
- kind: question
- ask: see the question on the issue
- shift: 2026-11-24-am
- asked: 2026-11-24T08:34Z
- worker: codex:64472140ca8443f8a5e1ce9c73f90fc7
- answered: 2026-11-26T18:08Z by Jammy2211 (issue)
- answer: resume after 369 merges (Heart#369 merged 2026-11-24T09:21Z)
- answer-comment: https://github.com/PyAutoLabs/PyAutoHeart/issues/365#issuecomment-7127183290

### Q39. group_los_halos — Group LOS halos: autolens_workspace is held by #701 (dataset FITS onl…
- task: active/group_los_halos.md
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/703
- kind: question
- ask: Group LOS halos: autolens_workspace is held by #701 (dataset FITS only, disjoint files). Wait for it to merge, or override the claim now?
- options: (a) Wait for #701 to merge, then build the plan in #703 as written · (b) Override the claim now (files disjoint) and build the plan · (c) Re-scope or retire the prompt (imaging half already done)
- shift: 2026-11-26-pm2
- asked: 2026-11-26T21:31Z
- worker: 1f616415
- answered: 2026-11-27T11:00Z by Jammy2211 (chat)
- answer: (a) wait for #701, then build the plan in #703 as written. #701 merged 2026-11-27T10:57Z; claim released.
- answer-comment: https://github.com/PyAutoLabs/autolens_workspace/issues/703#issuecomment-7216556772

### Q40. group_subhalo_sensitivity — Group subhalo sensitivity: autolens_workspace is held by #701, and un…
- task: active/group_subhalo_sensitivity.md
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/702
- kind: question
- ask: Group subhalo sensitivity: autolens_workspace is held by #701, and under smoke the Witness evidence map is all zeros. Wait or override, and accept an S/N-map Witness?
- options: (a) Wait for #701; accept the injected-signal S/N map (with vs without companions) as Witness · (b) Override the claim now; accept the S/N-map Witness · (c) Wait for #701; keep the evidence Witness, run with ENV: real_search · (d) Retire or re-scope the prompt (imaging half already done)
- shift: 2026-11-26-pm2
- asked: 2026-11-26T21:31Z
- worker: 0f971892
- answered: 2026-11-27T11:00Z by Jammy2211 (chat)
- answer: (a) wait for #701 (merged 2026-11-27T10:57Z, claim released); accept the injected-signal S/N map (with vs without companions) as the Witness.
- answer-comment: https://github.com/PyAutoLabs/autolens_workspace/issues/702#issuecomment-7216557095

### Q41. vmap_jit_recompiles_per_nautilus_batch_length — see the question on the issue
- task: active/vmap_jit_recompiles_per_nautilus_batch_length.md
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1811#issuecomment-7204076931
- kind: question
- ask: see the question on the issue
- shift: 2026-11-26-pm2
- asked: 2026-11-26T21:49Z
- worker: 04ca20f9
- answered: 2026-11-27T11:00Z by Jammy2211 (issue)
- answer: Option 1: pad in call_wrap so every batch compiles at one shape.
- answer-comment: https://github.com/PyAutoLabs/PyAutoFit/issues/1811#issuecomment-7216451269

### Q35. adaptive_rectangular_meshes_repeat_the_adapt_ima — `adaptive_rectangular_meshes_repeat_the_adapt_ima` cannot start: repo…
- task: draft/research/autoarray/adaptive_rectangular_meshes_repeat_the_adapt_ima.md
- kind: ruling
- gate: claimed
- ask: `adaptive_rectangular_meshes_repeat_the_adapt_ima` cannot start: repo PyAutoArray is claimed by `sparse_terms_nufft_origin_and_mask_compatibility` in active.md with no coordination line naming it.
- options: (a) wait for sparse_terms_nufft_origin_and_mask_compatibility to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-11-26-pm
- asked: 2026-11-26T20:56Z
- worker: readiness pass
- answered: 2026-11-27T11:00Z by Jammy2211 (chat)
- answer: (a) gate cleared: sparse_terms_nufft_origin_and_mask_compatibility shipped 2026-11-27 (PyAutoArray#721), so its PyAutoArray claim is released. Recorded at /prm; the needs-slicing ruling Q36 stays open.

### Q37. interferometer_adapt_image_get_the_imaging_mesh — `interferometer_adapt_image_get_the_imaging_mesh` cannot start: repo…
- task: draft/research/autoarray/interferometer_adapt_image_get_the_imaging_mesh.md
- kind: ruling
- gate: claimed
- ask: `interferometer_adapt_image_get_the_imaging_mesh` cannot start: repo PyAutoArray is claimed by `sparse_terms_nufft_origin_and_mask_compatibility` in active.md with no coordination line naming it.
- options: (a) wait for sparse_terms_nufft_origin_and_mask_compatibility to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-11-26-pm
- asked: 2026-11-26T20:56Z
- worker: readiness pass
- answered: 2026-11-27T11:00Z by Jammy2211 (chat)
- answer: (a) gate cleared: sparse_terms_nufft_origin_and_mask_compatibility shipped 2026-11-27 (PyAutoArray#721), so its PyAutoArray claim is released. Recorded at /prm; the needs-slicing ruling Q38 stays open.

### Q46. maint_docstrings_autolens_workspace_scripts_point_source_features — autolens_workspace is held by your chat task cluster-solver-grid-defa…
- task: active/maint_docstrings_autolens_workspace_scripts_point_source_features.md
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/706
- kind: question
- ask: autolens_workspace is held by your chat task cluster-solver-grid-default (#704, edits scripts/cluster/* only). Can this one-docstring fix to fluxes.py share the repo now?
- options: (a) Allow sharing: next shift ships the glance PR beside #704 · (b) Wait until #704 merges and releases the claim · (c) Drop: retire the draft
- shift: 2026-11-28-pm
- asked: 2026-11-28T15:13Z
- worker: 7eeefe0f
- answered: 2026-11-28T16:35Z by Jammy2211 (chat)
- answer: 1, share the repo: the human-approved conflict-override already covers this task; the worker guard ignoring overrides is a bug, filed.
- answer-comment: https://github.com/PyAutoLabs/autolens_workspace/issues/706#issuecomment-7242356011

### Q48. adopt_setup_flag_when_revived — see the question on the issue
- task: active/adopt_setup_flag_when_revived.md
- issue: https://github.com/PyAutoLabs/euclid_detailed/issues/1#issuecomment-7457141223
- kind: question
- ask: see the question on the issue
- shift: 2026-12-06-pm
- asked: 2026-12-06T12:10Z
- worker: 5684fa6e
- answered: 2026-12-06T14:45Z by Jammy2211 (chat)
- answer: The project is revived — go ahead and adopt --setup in place of --use_cpu.
- answer-comment: https://github.com/PyAutoLabs/euclid_detailed/issues/1#issuecomment-7459267124

### Q49. results_library_p5c_dr1_census — 5c census: the shift can't reach RAL (ssh refused). Copy the hardened…
- task: active/results_library_p5c_dr1_census.md
- issue: https://github.com/PyAutoLabs/PyAutoCortex/issues/111
- kind: question
- ask: 5c census: the shift can't reach RAL (ssh refused). Copy the hardened census.sbatch.20261206, read the 415560 logs and resubmit, or another route?
- options: (a) I copy census.sbatch.20261206, read the 415560 logs, sbatch it and reply with the job id · (b) Fix the shift's SSH to euclid_jump and grant a one-off hpc/sync submit · (c) Defer 5c (e.g. until DR1 v1.0) and take it out of shift scope
- shift: 2026-12-06-pm
- asked: 2026-12-06T12:10Z
- worker: e7e14635
- answered: 2026-12-06T14:45Z by Jammy2211 (chat)
- answer: (b) — fix the shift's SSH to euclid_jump and grant a one-off hpc/sync submit. Shift sessions should have RAL access.
- answer-comment: https://github.com/PyAutoLabs/PyAutoCortex/issues/111#issuecomment-7459267355

### Q51. adaptive_rectangular_meshes_repeat_the_adapt_ima_s1_offline_rectangular_mesh_coverage — Rectangular mesh coverage page is up (24 datasets): which arms should…
- task: active/adaptive_rectangular_meshes_repeat_the_adapt_ima_s1_offline_rectangular_mesh_coverage.md
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/725
- kind: question
- ask: Rectangular mesh coverage page is up (24 datasets): which arms should slice 2 prepare?
- options: (a) Both meshes x cap3/uncapped/soft, workspace priors (6 arms) · (b) Bilinear only x cap3/uncapped/soft, workspace priors (3 arms) · (c) As Bilinear-only, but rescale each adapt image to peak 1 so weight_floor means the same on all · (d) Something else (say on the issue)
- shift: 2026-12-08-pm
- asked: 2026-12-08T14:18Z
- worker: 64c24d03
- answered: 2026-12-10T19:10Z by Jammy2211 (chat)
- answer: 6 arms stand (the 2026-12-08 ruling: both image meshes on cap3/uncapped/soft, each adapt image rescaled to peak 1). The human's view of the reconstructions (density too coarse, uncapped looks best, soft over-adapted) is an impression, not a ruling; the real fits decide.
- answer-comment: https://github.com/PyAutoLabs/PyAutoArray/issues/725#issuecomment-7597367896

### Q52. adaptive_rectangular_meshes_repeat_the_adapt_ima_s2_rectangular_fit_arms_prepared_not — Slice 2 (rectangular fit arms) waits on slice 1's arms question on #7…
- task: active/adaptive_rectangular_meshes_repeat_the_adapt_ima_s2_rectangular_fit_arms_prepared_not.md
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/725#issuecomment-7520308057
- kind: question
- ask: Slice 2 (rectangular fit arms) waits on slice 1's arms question on #725: answer that one, then the next shift builds them as local commits.
- options: (a) Both meshes x cap3/uncapped/soft, workspace priors (6 arms) · (b) Bilinear only x cap3/uncapped/soft, workspace priors (3 arms) · (c) As Bilinear-only, but rescale each adapt image to peak 1 so weight_floor means the same on all · (d) Something else (say on the issue)
- shift: 2026-12-08-pm
- asked: 2026-12-08T14:36Z
- worker: 292fd36e
- answered: 2026-12-10T19:10Z by Jammy2211 (chat)
- answer: Build the 6 arms (both image meshes on cap3/uncapped/soft, adapt image rescaled to peak 1, workspace priors); witness is 19 lenses x 6 arms. Local commits in adapt_snr_cap; nothing submitted to RAL.
- answer-comment: https://github.com/PyAutoLabs/PyAutoArray/issues/725#issuecomment-7597367896

### Q53. route_a_star_selection_on_wfc3_ir — WFC3/IR route A star test: which point-source reference? 0946's own G…
- task: active/route_a_star_selection_on_wfc3_ir.md
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/97
- kind: question
- ask: WFC3/IR route A star test: which point-source reference? 0946's own Gaia stars are 0.87 of the library PSF, so the witness as written cannot pass
- options: (a) Field's own stellar locus (self-calibrated); witness restated vs the field's Gaia stars (recommended) · (b) Gaia DR3 star-identity prior, locus fallback; same restated witness · (c) Keep library PSF + witness as written: bring STDPSF into PyAutoReduce (bigger task) · (d) Something else (say on the issue)
- shift: 2026-12-08-pm
- asked: 2026-12-08T14:53Z
- worker: 0bc258fa
- answered: 2026-12-10T19:44Z by Jammy2211 (issue)
- answer: Gaia DR3 by default for every waveband whenever reachable, falling back to the field's own stellar locus when Gaia is unreachable or has too few stars (option 1 widened from IR-only to every adapter). Caveat: the 2026-12-08 18:47 evidence shows the locus fallback inherits the WFC3/IR size-cut problem.
- answer-comment: https://github.com/PyAutoLabs/PyAutoReduce/issues/97#issuecomment-7526138336

### Q36. adaptive_rectangular_meshes_repeat_the_adapt_ima — `adaptive_rectangular_meshes_repeat_the_adapt_ima` is Unattended: nee…
- task: draft/research/autoarray/adaptive_rectangular_meshes_repeat_the_adapt_ima.md
- kind: ruling
- gate: unattended
- ask: `adaptive_rectangular_meshes_repeat_the_adapt_ima` is Unattended: needs-slicing, so no shift starts it.
- options: (a) make it ready (slice or size it) · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-11-26-pm
- asked: 2026-11-26T20:56Z
- worker: readiness pass
- answered: 2026-12-10T19:44Z by Jammy2211 (chat)
- answer: (a) already done: sliced 2026-11-26 into 3 children; phases come in through the epic (phase 1 complete 2026-12-10, phase 2 next).

### Q38. interferometer_adapt_image_get_the_imaging_mesh — `interferometer_adapt_image_get_the_imaging_mesh` is Unattended: need…
- task: draft/research/autoarray/interferometer_adapt_image_get_the_imaging_mesh.md
- kind: ruling
- gate: unattended
- ask: `interferometer_adapt_image_get_the_imaging_mesh` is Unattended: needs-slicing, so no shift starts it.
- options: (a) make it ready (slice or size it) · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-11-26-pm
- asked: 2026-11-26T20:56Z
- worker: readiness pass
- answered: 2026-12-10T19:44Z by Jammy2211 (chat)
- answer: (a) already done: sliced into phase children; phases come in through the epic (phase 1 draft filed).

### Q50. cluster_usability — `cluster_usability` cannot start: repo PyAutoLens is claimed by `cert…
- task: draft/feature/autolens/cluster_usability.md
- kind: ruling
- gate: claimed
- ask: `cluster_usability` cannot start: repo PyAutoLens is claimed by `certified-point-solver` in active.md with no coordination line naming it.
- options: (a) wait for certified-point-solver to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-12-06-pm
- asked: 2026-12-06T12:42Z
- worker: readiness pass
- answered: 2026-12-10T19:44Z by Jammy2211 (chat)
- answer: (a) resolved: certified-point-solver is no longer claimed in active.md.

### Q32. cluster_usability — `cluster_usability` is Unattended: needs-slicing, so no shift starts…
- task: draft/feature/autolens/cluster_usability.md
- kind: ruling
- gate: unattended
- ask: `cluster_usability` is Unattended: needs-slicing, so no shift starts it.
- options: (a) make it ready (slice or size it) · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-11-26-pm
- asked: 2026-11-26T20:56Z
- worker: readiness pass
- answered: 2026-12-10T19:44Z by Jammy2211 (chat)
- answer: (b) keep for an attended session: cluster_usability is the epic ledger; its phases come in through the epic (phase 4b waits on the human's critical-curve fix choice).

### Q33. cluster_usability — `cluster_usability` is Autonomy: human-required, so a shift worker wo…
- task: draft/feature/autolens/cluster_usability.md
- kind: ruling
- gate: human-required
- ask: `cluster_usability` is Autonomy: human-required, so a shift worker would park at ship.
- options: (a) lower it to supervised · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-11-26-pm
- asked: 2026-11-26T20:56Z
- worker: readiness pass
- answered: 2026-12-10T19:44Z by Jammy2211 (chat)
- answer: (b) keep for an attended session: cluster_usability is the epic ledger; its phases come in through the epic (phase 4b waits on the human's critical-curve fix choice).

### Q34. cluster_usability — `cluster_usability` has no valid Lane:, so every unattended pick fail…
- task: draft/feature/autolens/cluster_usability.md
- kind: ruling
- gate: no-lane
- ask: `cluster_usability` has no valid Lane:, so every unattended pick fails closed.
- options: (a) declare Lane: any · (b) declare a laptop lane · (c) drop it from the queue
- shift: 2026-11-26-pm
- asked: 2026-11-26T20:56Z
- worker: readiness pass
- answered: 2026-12-10T19:44Z by Jammy2211 (chat)
- answer: (b) keep for an attended session: cluster_usability is the epic ledger; its phases come in through the epic (phase 4b waits on the human's critical-curve fix choice).

### Q42. blas_thread_oversubscription_multiprocess_searches — `blas_thread_oversubscription_multiprocess_searches` cannot start: re…
- task: draft/bug/autofit/blas_thread_oversubscription_multiprocess_searches.md
- kind: ruling
- gate: claimed
- ask: `blas_thread_oversubscription_multiprocess_searches` cannot start: repo PyAutoFit is claimed by `vmap-jit-recompiles-per-nautilus-batch-length` in active.md with no coordination line naming it.
- options: (a) wait for vmap-jit-recompiles-per-nautilus-batch-length to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-11-27-pm
- asked: 2026-11-27T23:49Z
- worker: readiness pass
- answered: 2026-12-10T19:44Z by Jammy2211 (chat)
- answer: (a) wait for vmap-jit-recompiles-per-nautilus-batch-length to release PyAutoFit.

### Q43. blas_thread_oversubscription_multiprocess_searches — `blas_thread_oversubscription_multiprocess_searches` is Unattended: n…
- task: draft/bug/autofit/blas_thread_oversubscription_multiprocess_searches.md
- kind: ruling
- gate: unattended
- ask: `blas_thread_oversubscription_multiprocess_searches` is Unattended: needs-slicing, so no shift starts it.
- options: (a) make it ready (slice or size it) · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-11-27-pm
- asked: 2026-11-27T23:49Z
- worker: readiness pass
- answered: 2026-12-10T19:44Z by Jammy2211 (chat)
- answer: (b) keep for an attended session: library change in PyAutoFit (+ Nerves marker); the human starts it with /start_dev once PyAutoFit is free.

### Q44. blas_thread_oversubscription_multiprocess_searches — `blas_thread_oversubscription_multiprocess_searches` is Autonomy: hum…
- task: draft/bug/autofit/blas_thread_oversubscription_multiprocess_searches.md
- kind: ruling
- gate: human-required
- ask: `blas_thread_oversubscription_multiprocess_searches` is Autonomy: human-required, so a shift worker would park at ship.
- options: (a) lower it to supervised · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-11-27-pm
- asked: 2026-11-27T23:49Z
- worker: readiness pass
- answered: 2026-12-10T19:44Z by Jammy2211 (chat)
- answer: (b) keep for an attended session: library change in PyAutoFit (+ Nerves marker); the human starts it with /start_dev once PyAutoFit is free.

### Q45. blas_thread_oversubscription_multiprocess_searches — `blas_thread_oversubscription_multiprocess_searches` has no valid Lan…
- task: draft/bug/autofit/blas_thread_oversubscription_multiprocess_searches.md
- kind: ruling
- gate: no-lane
- ask: `blas_thread_oversubscription_multiprocess_searches` has no valid Lane:, so every unattended pick fails closed.
- options: (a) declare Lane: any · (b) declare a laptop lane · (c) drop it from the queue
- shift: 2026-11-27-pm
- asked: 2026-11-27T23:49Z
- worker: readiness pass
- answered: 2026-12-10T19:44Z by Jammy2211 (chat)
- answer: (b) keep for an attended session: library change in PyAutoFit (+ Nerves marker); the human starts it with /start_dev once PyAutoFit is free.

### Q54. joint_inversion_p1_joint_inversion — `joint_inversion_p1_joint_inversion` cannot start: repo PyAutoArray i…
- task: draft/feature/autoarray/joint_inversion_p1_joint_inversion.md
- kind: ruling
- gate: claimed
- ask: `joint_inversion_p1_joint_inversion` cannot start: repo PyAutoArray is claimed by `interferometer-dirty-map-noise` in active.md with no coordination line naming it.
- options: (a) wait for interferometer-dirty-map-noise to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-12-12-pm
- asked: 2026-12-12T17:53Z
- worker: readiness pass
- answered: 2026-12-17T20:08Z by Jammy2211 (chat)
- answer: (a) gate cleared: interferometer-dirty-map-noise shipped and its PyAutoArray claim is released; phase 1 can start.

### Q55. joint_inversion_epic — `joint_inversion_epic` cannot start: repo PyAutoLens is claimed by `c…
- task: draft/feature/autoarray/joint_inversion_epic.md
- kind: ruling
- gate: claimed
- ask: `joint_inversion_epic` cannot start: repo PyAutoLens is claimed by `cluster-shared-family-tracing` in active.md with no coordination line naming it.
- options: (a) wait for cluster-shared-family-tracing to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-12-12-pm
- asked: 2026-12-12T17:53Z
- worker: readiness pass
- answered: 2026-12-17T20:08Z by Jammy2211 (chat)
- answer: (a) gate cleared: cluster-shared-family-tracing shipped and its PyAutoLens claim is released.

### Q56. joint_inversion_epic — `joint_inversion_epic` is Unattended: needs-slicing, so no shift star…
- task: draft/feature/autoarray/joint_inversion_epic.md
- kind: ruling
- gate: unattended
- ask: `joint_inversion_epic` is Unattended: needs-slicing, so no shift starts it.
- options: (a) make it ready (slice or size it) · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-12-12-pm
- asked: 2026-12-12T17:53Z
- worker: readiness pass
- answered: 2026-12-17T20:08Z by Jammy2211 (chat)
- answer: (b) keep for an attended session: joint_inversion_epic is the epic ledger; its phases come in through the epic.

### Q57. joint_inversion_epic — `joint_inversion_epic` is Autonomy: human-required, so a shift worker…
- task: draft/feature/autoarray/joint_inversion_epic.md
- kind: ruling
- gate: human-required
- ask: `joint_inversion_epic` is Autonomy: human-required, so a shift worker would park at ship.
- options: (a) lower it to supervised · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-12-12-pm
- asked: 2026-12-12T17:53Z
- worker: readiness pass
- answered: 2026-12-17T20:08Z by Jammy2211 (chat)
- answer: (b) keep for an attended session: joint_inversion_epic is the epic ledger; its phases come in through the epic.

### Q62. stars_gnfw_lens_model_in_the_mass — `stars_gnfw_lens_model_in_the_mass` cannot start: repo autolens_works…
- task: draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass.md
- kind: ruling
- gate: claimed
- ask: `stars_gnfw_lens_model_in_the_mass` cannot start: repo autolens_workspace is claimed by `hst-lensing-scripts` in active.md with no coordination line naming it.
- options: (a) wait for hst-lensing-scripts to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-12-17-pm
- asked: 2026-12-17T21:33Z
- worker: readiness pass
- answered: 2026-12-18T08:22Z by Jammy2211 (chat)
- answer: (a) wait for hst-lensing-scripts to ship.

### Q63. stars_gnfw_lens_model_in_the_mass — `stars_gnfw_lens_model_in_the_mass` is Unattended: needs-slicing, so…
- task: draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass.md
- kind: ruling
- gate: unattended
- ask: `stars_gnfw_lens_model_in_the_mass` is Unattended: needs-slicing, so no shift starts it.
- options: (a) make it ready (slice or size it) · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-12-17-pm
- asked: 2026-12-17T21:33Z
- worker: readiness pass
- answered: 2026-12-18T08:22Z by Jammy2211 (chat)
- answer: (a) make it ready: slice or size it so a shift can start it (the next phase is stars_gnfw_lens_model_in_the_mass_s5_user_facing_migration, which is needs-slicing).

### Q61. maint_artifacts_pyautolens_autolens_point_solver_certified_data_ce — see the question on the issue
- task: active/maint_artifacts_pyautolens_autolens_point_solver_certified_data_ce.md
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/939#issuecomment-7820388835
- kind: question
- ask: see the question on the issue
- shift: 2026-12-17-pm
- asked: 2026-12-17T20:45Z
- worker: 9ee82633
- answered: 2026-12-18T08:32Z by Jammy2211 (issue)
- answer: A: teach the hygiene artifacts detector to skip files a repo declares as package data, with a test (one small PyAutoBrain PR); PyAutoLens is untouched.
- answer-comment: https://github.com/PyAutoLabs/PyAutoLens/issues/939#issuecomment-7834770912

### Q64. ep_moments_uniform_scale_outer_window — EP moments fix works, but the Witness 1e-6 holds only at n_quadrature…
- task: active/ep_moments_uniform_scale_outer_window.md
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1878#issuecomment-7836719609
- kind: question
- ask: EP moments fix works, but the Witness 1e-6 holds only at n_quadrature>=128 (default 64 gives <=3e-4). Amend the Witness, or raise the default?
- options: (a) Amend the Witness to n_quadrature>=128 and ship the branch as is · (b) Raise the LaplaceOptimiser default n_quadrature from 64 to 128 · (c) Other: adaptive outer-rule refinement
- shift: 2026-12-18-am
- asked: 2026-12-18T09:50Z
- worker: 97e92762
- answered: 2026-12-18T11:12Z by Jammy2211 (chat)
- answer: (a) Amend the Witness to: moments match scipy quad to 1e-6 at n_quadrature >= 128, and SUCCESS at the default n_quadrature. Ship the branch as it is; the default stays 64.
- answer-comment: https://github.com/PyAutoLabs/PyAutoFit/issues/1878#issuecomment-7838660955

### Q65. jax_enable_x64_env_ignored_and_fp32_leg_runs_fp64 — JAX_ENABLE_X64 fp32 bug no longer reproduces (Nerves#223 fixed it; fp…
- task: active/jax_enable_x64_env_ignored_and_fp32_leg_runs_fp64.md
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1879
- kind: question
- ask: JAX_ENABLE_X64 fp32 bug no longer reproduces (Nerves#223 fixed it; fp32 row has x64 False). Close it, or add a PyAutoFit test pinning X64_WARNING's claim?
- options: (a) Close as fixed by Nerves#223; retire the draft · (b) Small PyAutoFit PR: subprocess test pinning the env behaviour X64_WARNING describes (recommended) · (c) (b) plus an autofit_inference README note on pre-#223 fp32 legs
- shift: 2026-12-18-am
- asked: 2026-12-18T10:11Z
- worker: 7422be3f
- answered: 2026-12-18T11:13Z by Jammy2211 (chat)
- answer: (b) One small PyAutoFit PR adding a subprocess test that pins the behaviour X64_WARNING describes: JAX_ENABLE_X64=0 gives x64 off after import autofit; unset gives x64 on.
- answer-comment: https://github.com/PyAutoLabs/PyAutoFit/issues/1879#issuecomment-7838675542

### Q66. plot_a_north_arrow_on_every_data — `plot_a_north_arrow_on_every_data` cannot start: repo PyAutoGalaxy is…
- task: draft/feature/autoarray/plot_a_north_arrow_on_every_data.md
- kind: ruling
- gate: claimed
- ask: `plot_a_north_arrow_on_every_data` cannot start: repo PyAutoGalaxy is claimed by `lp-sersic-elliptical-effective-radius` in active.md with no coordination line naming it.
- options: (a) wait for lp-sersic-elliptical-effective-radius to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-12-18-am
- asked: 2026-12-18T10:44Z
- worker: readiness pass
- answered: 2026-12-18T11:17Z by Jammy2211 (chat)
- answer: (b) keep for an attended session: plot_a_north_arrow_on_every_data is the epic ledger; its phases come in through the epic (sliced 2026-12-18 into 3 children; phase 1 is PyAutoArray#752).

### Q67. plot_a_north_arrow_on_every_data — `plot_a_north_arrow_on_every_data` is Unattended: needs-slicing, so n…
- task: draft/feature/autoarray/plot_a_north_arrow_on_every_data.md
- kind: ruling
- gate: unattended
- ask: `plot_a_north_arrow_on_every_data` is Unattended: needs-slicing, so no shift starts it.
- options: (a) make it ready (slice or size it) · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-12-18-am
- asked: 2026-12-18T10:44Z
- worker: readiness pass
- answered: 2026-12-18T11:17Z by Jammy2211 (chat)
- answer: (b) keep for an attended session: plot_a_north_arrow_on_every_data is the epic ledger; its phases come in through the epic (sliced 2026-12-18 into 3 children; phase 1 is PyAutoArray#752).

### Q68. adaptive_rectangular_meshes_repeat_the_adapt_ima_s3_rectangular_vs_delaunay_comparison_table — Rectangular vs Delaunay table (slice 3): the slice-2 rectangular arms…
- task: draft/research/autoarray/adaptive_rectangular_meshes_repeat_the_adapt_ima_s3_rectangular_vs_delaunay_comparison_table.md
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/725#issuecomment-7843623690
- kind: question
- ask: Rectangular vs Delaunay table (slice 3): the slice-2 rectangular arms have not run on RAL, so there are no fits to compare. How to proceed?
- options: (a) Wait for slice-2 RAL runs, then re-queue; retarget prompt to Science/development/adapt_snr_cap (recommended) · (b) Build compare.py now; page lists every lens as rectangular-missing until runs are pulled · (c) Drop slice 3; judge rectangular fits by eye on the slice-1 coverage page
- shift: 2026-12-18-pm
- asked: 2026-12-18T14:39Z
- worker: c6d035d0
- answered: 2026-12-19T09:41Z by Jammy2211 (chat)
- answer: (a) Wait for the slice-2 rectangular runs on RAL, then re-queue slice 3; retarget the prompt to Science/development/adapt_snr_cap.
- answer-comment: https://github.com/PyAutoLabs/PyAutoArray/issues/725#issuecomment-7864809232

### Q69. adaptive_mesh_degenerate_pixel_pair — Mesh-pair bug doesn't reproduce on the current Euclid tile fit (0 pai…
- task: active/adaptive_mesh_degenerate_pixel_pair.md
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/759
- kind: question
- ask: Mesh-pair bug doesn't reproduce on the current Euclid tile fit (0 pairs <5%); its 133x spike is an isolated central small-cell pixel. How to proceed?
- options: (a) Retire the draft: the pair premise is obsolete · (b) (b, recommended) Re-scope to research the central spike: core coarsening / AdaptSplit floor / mass-model arms on RAL · (c) Do the pair fix anyway (covers 2 of 24 spikes) with the synthetic delta-spike unit test · (d) Clip adapt-image saturation where the adapt image is built, and document it
- shift: 2026-12-21-pm
- asked: 2026-12-21T15:51Z
- worker: 7969a873
- answered: 2026-12-21T19:02Z by Jammy2211 (issue)
- answer: b: re-scope to research the central spike (core coarsening / AdaptSplit floor / mass-model arms on RAL)
- answer-comment: https://github.com/PyAutoLabs/PyAutoArray/issues/759#issuecomment-7923064924

### Q70. start_here_multistart_compile_time — start_here 48-start compile no longer slow (10/10 CI runs 64-106 s; l…
- task: active/start_here_multistart_compile_time.md
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/757
- kind: question
- ask: start_here 48-start compile no longer slow (10/10 CI runs 64-106 s; local compile ~50 s). Retire, or tidy the 3600 s timeout override?
- options: (a) retire the draft, nothing to do · (b) (b, recommended) workspace PR dropping BUILD_SCRIPT_TIMEOUT 3600 from the imaging/start_here release-profile override · (c) (b) plus an explicit batch_size in start_here.py as a regression guard
- shift: 2026-12-21-pm
- asked: 2026-12-21T15:55Z
- worker: 877f7249
- answered: 2026-12-21T19:02Z by Jammy2211 (issue)
- answer: b: workspace PR dropping BUILD_SCRIPT_TIMEOUT 3600 from the imaging/start_here release-profile override
- answer-comment: https://github.com/PyAutoLabs/autolens_workspace/issues/757#issuecomment-7923081169

### Q71. browser_native_pyodide_jupyterlite_howtolens_alo — `browser_native_pyodide_jupyterlite_howtolens_alo` cannot start: repo…
- task: draft/research/howtolens/browser_native_pyodide_jupyterlite_howtolens_alo.md
- kind: ruling
- gate: claimed
- ask: `browser_native_pyodide_jupyterlite_howtolens_alo` cannot start: repo PyAutoLens is claimed by `combined-effective-einstein-radius` in active.md with no coordination line naming it.
- options: (a) wait for combined-effective-einstein-radius to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-12-21-pm
- asked: 2026-12-21T17:30Z
- worker: readiness pass
- answered: 2026-12-21T19:03Z by Jammy2211 (chat)
- answer: a: wait for combined-effective-einstein-radius to ship

### Q72. maint_tokens_pyautomind_skills_create_issue_skill_md_skill_200 — Shift workers cannot commit PyAutoMind code, so the finished create_i…
- task: active/maint_tokens_pyautomind_skills_create_issue_skill_md_skill_200.md
- issue: https://github.com/PyAutoLabs/PyAutoMind/issues/659#issuecomment-7989862407
- kind: question
- ask: Shift workers cannot commit PyAutoMind code, so the finished create_issue SKILL.md trim (219 to 198 lines) has no PR. How should it ship?
- options: (a) Non-shift --auto session applies the posted patch, reviews it and opens a PR (recommended) · (b) Let workers commit to PyAutoMind feature branches (a separate Brain hook task), then rerun in a shift · (c) Drop it and accept the file over budget
- shift: 2026-12-23-am
- asked: 2026-12-23T10:57Z
- worker: 76364662
- answered: 2026-12-23T12:33Z by Jammy2211 (chat)
- answer: Option 1: a non-shift session applies the posted patch, reviews it and opens a PR.
- answer-comment: https://github.com/PyAutoLabs/PyAutoMind/issues/659#issuecomment-7992718687

## Dropped       <!-- entries add: - dropped: <date> by <login> — <why> (task shelved) -->

### Q2. markdown_regeneration_sigma_min — The human answered "do 1" (real regeneration off the laptop) at 18:32…
- task: draft/docs/autolens_workspace/markdown_regeneration_sigma_min.md
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/669
- kind: question
- ask: The human answered "do 1" (real regeneration off the laptop) at 18:32Z, but neither machine for option 1 can be used unattended, so the human has to choose (a) laptop GPU with them there or (b) RAL w…
- shift: 2026-11-14-pm3
- asked: 2026-11-14T20:23Z
- worker: a8222e1a
- dropped: 2026-11-16 by Jammy2211 — Lets retire this markdown feature (the human on autolens_workspace#669, 2026-11-16 09:13) (task shelved)

### Q58. results_library_p6_project_results_website — `results_library_p6_project_results_website` cannot start: repo PyAut…
- task: draft/feature/autofit/results_library_p6_project_results_website.md
- kind: ruling
- gate: claimed
- ask: `results_library_p6_project_results_website` cannot start: repo PyAutoFit is claimed by `cluster-shared-family-tracing` in active.md with no coordination line naming it.
- options: (a) wait for cluster-shared-family-tracing to ship · (b) record a coordination line · (c) drop it from the queue
- shift: 2026-12-12-pm
- asked: 2026-12-12T17:53Z
- worker: readiness pass
- dropped: 2026-12-17 by Jammy2211 — already shipped: results-library phase 6 slices 6a-6e are complete (6e on 2026-12-10) (task shelved)

### Q59. results_library_p6_project_results_website — `results_library_p6_project_results_website` is Unattended: needs-sli…
- task: draft/feature/autofit/results_library_p6_project_results_website.md
- kind: ruling
- gate: unattended
- ask: `results_library_p6_project_results_website` is Unattended: needs-slicing, so no shift starts it.
- options: (a) make it ready (slice or size it) · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-12-12-pm
- asked: 2026-12-12T17:53Z
- worker: readiness pass
- dropped: 2026-12-17 by Jammy2211 — already shipped: results-library phase 6 slices 6a-6e are complete (6e on 2026-12-10) (task shelved)

### Q60. results_library_p6_project_results_website — `results_library_p6_project_results_website` is Autonomy: human-requi…
- task: draft/feature/autofit/results_library_p6_project_results_website.md
- kind: ruling
- gate: human-required
- ask: `results_library_p6_project_results_website` is Autonomy: human-required, so a shift worker would park at ship.
- options: (a) lower it to supervised · (b) keep it for an attended session · (c) drop it from the queue
- shift: 2026-12-12-pm
- asked: 2026-12-12T17:53Z
- worker: readiness pass
- dropped: 2026-12-17 by Jammy2211 — already shipped: results-library phase 6 slices 6a-6e are complete (6e on 2026-12-10) (task shelved)
