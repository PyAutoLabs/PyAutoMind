# PyAutoInsight: one Pulse-style inference results table (phase 1)

- issue: https://github.com/PyAutoLabs/PyAutoInsight/issues/44 (closed)
- pr: https://github.com/PyAutoLabs/PyAutoInsight/pull/45 (merged 2026-12-09, merge commit 986212d)

## What shipped
- One filterable results table across instances, one row group per comparison problem: Nautilus baseline plus the fastest accepted non-Nautilus variant, seed-median aggregation, bold optimal row.
- Per-problem detail pages with per-seed breakdown; fit figures via commit-pinned raw URL when a record declares one.
- SLaM stage and pipeline-parent records hidden from the board (kept in snapshots); no record JSON inlined: dashboard.html 11.28 MB -> 215 KB, dashboard.md 8.05 MB -> 15 KB.
- Likelihood evals fall back to diagnostics.values.likelihood_evals.
- campaigns.yaml cleanup; new active campaign multi-galaxy-hard-samplers (autolens_inference#78, links #79, #76).
- Tests: 221 passed; Chromium browser checks passed; Heart dev-ship gate (scoped) pass.

## Follow-up
- Phase 2 (fixed single-stage comparison problems per lens setup, fit PNG export, sampler runs on RAL) re-filed as `draft/feature/autolens_inference/fixed_stage_comparison_problems_phase2.md`.

## Original prompt

# PyAutoInsight: one Pulse-style inference results table (phase 1)

Type: maintenance
Target: PyAutoInsight
Repos:
- PyAutoInsight
Difficulty: medium
Autonomy: supervised
Priority: medium
Status: draft
Filed: 2026-12-09
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/PyAutoInsight/issues/44
Consequence: glance
Witness: pytest + ruff + `bin/pyauto-insight check --offline`; preview of the rendered board in Science/scratch/insight_results_table/
Lane: any

Follow-up (deferred, phase 2): autolens_inference fixed-stage comparison problems, so Nautilus-only lens setups gain a second sampler and enter the table.

Plan (human-approved in chat, 2026-12-09; verbatim):

Plan (PyAutoInsight, organs/PyAutoInsight; facts from a survey, verify line numbers):
(1) campaigns.yaml cleanup (dated closing notes; confirm issue states with `gh ... --jq`, no jq binary): gaussian-x3-search-benchmark "running" → complete (#4,#8,#10,#12,#14,#17 closed); tasks gaussian_x3_search_wave1, gaussian_x3_search_wave2 → complete; hst-imaging-mass-samplers campaign and hst_mass_samplers_wave1 (#27 closed) → superseded by the validation campaign; hst_mass_base_light_modes → superseded; drop_1e3_prior_centring blocked → ready (PyAutoGalaxy#634 merged 10-07); point-source-admission: update next to mention multi_start_adam rows now exist (leave status); graphical-ep, analytic-gaussian, ep-toy-gaussian, slope-hierarchy-scale, ic50-scale and the ep/graphical/gradient tasks → status parked (keep, no deletion). Add a new active campaign for autolens_inference multi_galaxy_hard Nautilus vs af.NSS (autolens_inference PR #78, Dec 7; open issues #73 #76 #79 — check titles and link the relevant ones).
(2) Replace "Inference Results" (campaigns.py ~256 heading + board.py ~389 per-instance _detail blocks; lens v2 setup_browser.render ~282, fit v3 _shard_html ~291) with ONE Pulse-style filterable table across instances: one ROW GROUP per comparison problem (problem = model + dataset + instrument identity; for fit gaussian_x3@2: per dataset × backend; lens: per setup but only where ≥2 samplers share the same model+dataset hash — today multi_galaxy_hard/mge/hst and point_source/simple; Nautilus-only lens setups are omitted until phase 2, with a one-line "N setups have Nautilus only; awaiting fixed-stage problems (phase 2)" coverage disclosure like Pulse's). Rows within a problem: the Nautilus baseline row, plus the fastest non-Nautilus sampler that reached an accepted answer (fit: scientific acceptance against reference; lens: no convergence assessed, so accepted := truth_delta_sigma < 3 where available, else "unknown" and not eligible for "best"). Aggregate across seeds (median wall time, median evals; show seed count) — mirror whatever Pulse does for repeats. Columns: Problem filters (dataset/model/instrument as filters, folded if constant) · Sampler · Hardware · Likelihood evals · Wall time · s/eval · Accuracy (log evidence or truth offset σ) · Accepted · Open. Bold the fastest accepted row per problem (tr[data-class="optimal"] style). Lens: use pipeline-parent/last stage? NO — lens SLaM stage rows are hidden (see 4); for multi_galaxy_hard/point_source use the records that are the actual single-stage sampler runs (check what those setups contain; they may not be SLaM).
(3) Detail page per problem (?view=... like Pulse): all samplers run on the problem side by side (same columns, per-seed breakdown), plus a fit PNG if the record carries a figure path (likely absent for lens today — show nothing, no placeholder noise). Remove the "Baseline runs and prepared problems" block and raw JSON dumps.
(4) Hide SLaM-stage records (records with a stage and the pipeline-parent rows of SLaM pipelines) from the board; they stay in snapshots/the producer feed (history kept). Stop inlining full record JSON/posteriors into dashboard.html (setup_browser.py ~133, ~227); embed only the fields the table/detail need. Report the before/after dashboard.html size.
(5) Fix likelihood-eval field: read work.likelihood_evaluations, falling back to diagnostics.likelihood_evals (diagnostics.values.likelihood_evals — check actual path) when work is null (setup_browser.py ~121, ~192).
Update REFERENCE.md/README sections describing the board, and tests. Remove dead code from the old per-instance pages if fully replaced.

Reference implementation to mirror: organs/PyAutoPulse pulse/setup_browser.py `_render_lifecycle` (~400), FILTERS (~54), constant_columns folding, detail_page (~688), fit-PNG embedding via pinned raw URL (PyAutoPulse PR #102 branch feature/pulse-dashboard-review-cleanup: <img> pattern and bold-optimal CSS tr[data-class="optimal"]).
