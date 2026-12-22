# Show speed and gradient results for every likelihood on Pulse

Merged [PyAutoPulse #116](https://github.com/PyAutoLabs/PyAutoPulse/pull/116) at 7fe96213 on 2026-12-22, closing [#114](https://github.com/PyAutoLabs/PyAutoPulse/issues/114). Phase 3 of the adaptation-pulse-insight epic.

The Pulse dashboard gained "Every likelihood at a glance" and "Gradients", built from the 77 gradient records already held. Reasons come from the hand-written `gradient_notes.yaml`, each linked to a source. By row: 22 not smooth, 6 match, 5 wrong at the tested point, 4 not settled, 1 flat steps, 1 where CPU and GPU differ, 1 not measured. Run with `--auto`; the independent review found 9 problems, all resolved, and CI passed.

Notes:
- The human's 2026-11-02 Delaunay ruling covers only likelihoods and instruments measured by then. Rectangular pixels and many-galaxies (hard) Delaunay have no ruling.
- PyAutoGalaxy#862 landed after all 77 records and has not been checked against them.
- `FIXES` in `pulse/gradients.py` was checked for the Lens records only: tie it to each project before another one publishes gradients.
- No error-against-step-size chart: the snapshot holds no sweep values.

## Original prompt

# Show gradients on Pulse from the existing records

Type: feature
Target: pyautopulse
Repos:
- PyAutoPulse
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: medium
Epic: adaptation-pulse-insight
Phase: 3
Issued: 2026-12-22
Witness: all 40 likelihood and instrument rows show cost, result and reason, from the optimal set-up or labelled; the page works at 1280 and 390 pixels wide

Phase 3 of [Adaptation](../draft/feature/pyautobrain/adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

A first-class Gradients section and an at-a-glance table, using the 77 gradient records already in the Lens catalogue. No new measurement.

Human rulings, 2026-12-22, on the preview:
- One row per likelihood and instrument, shared with runtime.
- **CPU speed is the existing Est. 12 CPU value** (one-core numba time divided by 6). JAX CPU set-ups already use 8 cores and are not divided. Each value says numba or JAX.
- Show the optimal set-up. Label any other as secondary or experimental. 46 of 77 records are optimal: 34 of 40 on GPU, 12 of 37 on CPU, because numba has no gradients.
- Accepted roughness reads "Not smooth", in amber, with the reason, not "failed". This is a display choice: Delaunay roughness was accepted earlier, rectangular has no ruling.

Also:
- A failed finite-difference check does not always mean a wrong gradient; say so on the page. Reasons come from recorded mechanisms, never inferred by Pulse.
- The cluster image-plane record is for the older triangle solver. Show the current certified solver as not measured.
- Say that each gradient was checked at one point, and that 73 records predate later fixes.
- New module modelled on `pulse/script_timings.py`, plus the Markdown twin, navigation and browser tests. `dashboard.html` is already 7.8 MB, so add no per-record hidden pages.
- The approved preview is `pulse_sections_preview.html` in `Science/scratch/adaptation_epic_2026-12-22/` (laptop only).

**Order:** after phase 2.
