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
