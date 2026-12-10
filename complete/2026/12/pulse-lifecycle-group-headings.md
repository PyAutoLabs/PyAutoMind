## pulse-lifecycle-group-headings
- issue: https://github.com/PyAutoLabs/PyAutoPulse/issues/103
- completed: 2026-12-10
- library-pr: https://github.com/PyAutoLabs/PyAutoPulse/pull/104

- Profiling Timings table: rows grouped under one heading per likelihood (dataset type + model). The human asked mid-task to exclude the instrument from the grouping key, and to drop the project/counts subtitle so the heading shows only the likelihood name.
- Dataset type and Model columns moved into the heading; Instrument stays a column.
- Inline slowdown bars on Runtime and Est. 12 CPU: ratio to the fastest value for the same instrument within the group (one reference shared by both columns), log scale 1x to 10x, coloured green <2x, yellow 2-10x, red >=10x.
- Trap fixed: the new bar track class clashed with an existing `.bar` CSS class; renamed to `.time-track`.
- Merged by human /prm 2026-12-10 (merge commit e344bf3c, head ad9472e). Not a published library: no pending release.

## Original prompt

# Pulse board: per-likelihood sub-heading rows in the Profiling Timings table

@PyAutoPulse

Issue: https://github.com/PyAutoLabs/PyAutoPulse/issues/103

Consequence: human-required

## Request (verbatim, 2026-12-10)

"I really like this sub title column thing [on the PyAutoInsight Inference Results table: a heading row per problem like 'Simple cluster, image plane · PyAutoLens · 2 variants of 2 samplers'], can we do the same for the PyAutoPulse board?"

Follow-up from the human (2026-12-10): the Pulse subheadings should NOT go down to instrument level. Group by (dataset type, model) only, e.g. "Group, Delaunay · PyAutoLens · N setups on M hardware classes". Keep Instrument as an ordinary column in the rows.

## Approved plan (human, in chat 2026-12-10)

- In the Profiling Timings lifecycle table (`_render_lifecycle` in pulse/setup_browser.py), group rows by (dataset type, model/variant) into one `<tbody>` per group with a heading row, "<Dataset type>, <Model> · <project> · N setups on M hardware classes" (counts of visible-by-default rows, pluralised).
- Move the Dataset type and Model columns into the heading; Instrument stays a column. Keep folding, Open link, data-* attributes and default-hidden history rows.
- Filtering JS: a group's heading hides when every row in it is hidden; tally and empty state stay correct.
- dashboard.md mirrors the grouping.
- Reference: PyAutoInsight insight/results.py `problem_body()`.
