## insight-results-project-groups
- issue: https://github.com/PyAutoLabs/PyAutoInsight/issues/46
- completed: 2026-12-10
- library-pr: https://github.com/PyAutoLabs/PyAutoInsight/pull/47

- Inference Results board: one collapsible `project-group` section per project (PyAutoLens, PyAutoFit), each with its own section-scoped filters; the global Project filter is removed.
- Removed the per-instance integrity / freshness / qualification / receipt status line from the board and `dashboard.md`; warnings are kept.
- Wall time shown in hours to 2 dp, with the exact seconds on hover.
- Scope grew during review: inline slowdown bars on wall-time cells — ratio to the fastest comparable row, log scale 1x to 10x (capped), coloured green <2x, yellow 2-10x, red >=10x from the theme status tokens.
- Merged by human /prm 2026-12-10 (merge commit 88f0195a, head 8c67cca). Not a published library: no pending release.

## Original prompt

# Insight board: per-project result sections, drop status noise, wall time in hours

Type: feature
Target: pyautoinsight
Repos:
- PyAutoInsight
Difficulty: small
Priority: medium
Status: formalised
Issued: 2026-12-10
Consequence: judge
Witness: the Inference Results tab renders one collapsible `project-group` section per project (PyAutoLens, PyAutoFit) with section-scoped filters; the per-instance "integrity … freshness … accepted by producer" paragraph is gone from dashboard.html and dashboard.md; the Wall time column reads in hours to 2 decimals; ruff, pytest and `pyauto-insight check --offline` pass

## Request (verbatim, human, 2026-12-10)

Inference Results tab should still have separate drop down per project (PyAutoLens, PyAutofit), like PyAutoPulse. Remove this text, which is just noise, PyAutoLens (autolens_inference): integrity local checkout ... (dirty) · freshness policy unspecified · evidence time unknown · 18/883 accepted by producer · [Project dashboard](...) · [Ingest receipt](...) same for autofit txt. For PyAutoInsight can the title Wall time be in hours (with a decimal point) as thats more intuitive.

## Approved plan (in chat, 2026-12-10)

1. Inference Results tab: one collapsible section per project, reusing PyAutoPulse's `project-group` pattern; each section has its own selectors, tally, caption, table, empty state and coverage note; drop the "Project" filter; results JS scoped per section; detail pages and `#evidence` keep working.
2. Remove the per-instance status paragraph from the board HTML and the matching Integrity/Freshness/Qualification lines from dashboard.md; keep marker comments and actionable warnings; state.json and badge.json unchanged.
3. Wall time in hours (seconds/3600, 2 decimals, exact seconds in the cell title) on every results table and dashboard.md; s/eval stays seconds; comparison logic unchanged.
