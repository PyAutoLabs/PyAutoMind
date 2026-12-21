# Remove the markdown-version button from the Cortex dashboard

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: issued
Issued: 2026-12-21
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/887
Filed: 2026-12-21
Consequence: judge
Review-minutes: 3
Lane: local-dev

## User request (verbatim)

> remove the button which links to the maskdown version of the Cortex dashboard it makes a weird spacing.

## Context

The Cortex renderer (`agents/conductors/cortex/_cortex.py`, about line 995) appends
`<p class="muted mdsrc"><a href=".../dashboard.md">markdown version</a></p>` as a standalone
paragraph. The shared board theme (`board/_theme.py`) turns every "markdown version" link into a
44×44 px icon button. On other boards it moves into a section heading; on the Cortex page it stays
in its own paragraph between the orchestration panel and the project sections, leaving a gap.

Fix: delete those three lines. The Mind board, the intake dashboard and the theme are unchanged.
