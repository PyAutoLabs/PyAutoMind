# Pulse: dashboard review cleanup

- issue: https://github.com/PyAutoLabs/PyAutoPulse/issues/101 (closed)
- pr: https://github.com/PyAutoLabs/PyAutoPulse/pull/102 (merged 2026-12-09, merge commit 016029d)

## What shipped
- campaigns.yaml: completed/superseded campaigns and tasks marked with dated closing notes; parked items and unissued measurement-tools tasks left untouched.
- "Extra Information" knowledge links moved into their own top-level section above Decision History (HTML and markdown), tests and REFERENCE.md updated.
- Optimal rows in the timings table are bold (tr[data-class="optimal"]); non-optimal time cells no longer forced bold.
- Lens detail pages embed the record's fit figure from the commit-pinned raw URL (display only).
- A solver change's canonical rows display the new solver's name.

## Not done
- autolens_profiling item 6 (relabel/reclass) left unchanged: it would break path-identity and designation invariants (see issue #101). autolens_profiling was not claimed.

## Original prompt

# Pulse: dashboard review cleanup (campaign statuses, Extra Information section, optimal rows, fit figures, certified cluster label)

Type: maintenance
Target: PyAutoPulse
Repos:
- @PyAutoPulse
- @autolens_profiling
Themes:
- profiling
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Review-minutes: 15
Unattended: never
Lane: any
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/PyAutoPulse/issues/101

Dashboard-only change plus a metadata relabel in the profiling results repo. No profiling is rerun.
Approved by the human in chat on 2026-12-09.

## Request (verbatim)

PyAutoPulse (organs/PyAutoPulse):
(1) campaigns.yaml cleanup (statuses only; keep evidence notes, add a dated closing note): mark complete: campaigns likelihood-lifecycle, linear-solver, critical-curves, certified-solver (superseded by PyAutoLens#909 / Mind complete/2026/12/certified-point-solver.md), autofit (bootstrap done, #4 closed). Tasks: pointsolver_cpu_speed_campaign_remainder (autolens_profiling#370 closed) → complete; point_solver_profiling_cells → superseded (absorbed by #490/#545); quick_update_plotting_cost → superseded (PyAutoLens#680 closed); interferometer_nnls_memo_scattered_stream_guard and interferometer_streaming_scaling → complete (#613/#368 closed); measurement-tools: numba_breakdown_harness_memo_blind (#496), search_settings_estimation_infrastructure (#82), profile_lens_aggregator_needs_config_dir (#1582), jax_compile_probe_needs_own_cell_builder (#416) → complete/superseded after confirming each issue/PR is closed with `gh ... --jq` (no jq binary); numba_num_threads_pin_and_delaunay_nn_remeasure: blocked → ready (PyAutoArray#677 released in 2026.11.12.1; phase 1 done). Cluster campaign `next`: refresh to state certified solver landed (#545, PyAutoLens#909) and multi-plane solving is the remaining work. If campaign point-source-image-cpu then has no open tasks, mark it complete. Leave parked campaigns/tasks and the three unissued measurement-tools tasks untouched (human decides).
(2) Move the "Extra Information" knowledge links (setup_browser.py ~474-475, _knowledge_html, knowledge_pages) out of the Profiling Timings section into their own top-level section (heading e.g. "Extra Information", with nav entry) placed immediately above Decision History (board.py ~1022, nav ~1005). Same for the markdown output (setup_browser ~958, decisions md). Update tests (tests/test_setup_browser.py ~251-258, tests/browser_setup.cjs ~682) and REFERENCE.md ~369.
(3) Bold optimal rows in the timings table: CSS rule on tr[data-class="optimal"] (font-weight bold); stop forcing <b> on time cells for non-optimal rows (time_cell ~244) so optimal rows stand out.
(4) On each lens detail page (setup_browser.detail_page ~688-828), embed the record's figure with kind=="fit" as <img loading="lazy"> using the pinned raw URL https://raw.githubusercontent.com/{instance github}/{snapshot commit}/{path} (same pattern as ingest.py:45 / setup_browser.py:864), with alt text and max-width:100%. Keep the evidence link. Display only; Pulse must not copy or judge. Add a test.
(5) Remove the node-throughput note text "Projected, not measured. η ... Not modelled: ..." (node_throughput detail ~208-237, shown via _headline ~732): pass no note. Update tests ~219-229, ~314.

autolens_profiling (lens/autolens_profiling):
(6) Cluster image_plane rows: the canonical `default` model_variant rows are the CertifiedPointSolver rows (commit bc7e8ec0 moved triangle rows to a triangle/ subpath). Relabel the certified variant so the dashboard shows "certified" rather than "default" (find where model_variant is set for cluster image_plane cells and in the exported profiling-summary; do it at the producer, consistent with its contract and tests), and set the triangle rows' class from optimal to secondary (recorded recommendation in organs/PyAutoPulse/tasks/cluster_pointsolver_speed.md ~123-296: certified for clusters, triangle remains galaxy-scale default). Do NOT rerun any profiling; edit metadata/export only and regenerate the summary file the way the repo documents. If the relabel would break a contract invariant (e.g. model_variant enum, path identity), stop and report rather than force it.

## Plan

Merge mode: `pyauto-brain merge-mode` -> effective level: supervised; merge mode: human /prm

One PR per repo (PyAutoPulse, autolens_profiling); worker stops at PR open.
