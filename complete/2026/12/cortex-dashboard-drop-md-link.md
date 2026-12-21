The Cortex dashboard no longer shows the "markdown version" button. The shared board theme turned that standalone link into a 44 px icon button, and on the Cortex page it sat in a paragraph of its own between the check-in panel and the project sections, which left an odd gap. The fix deletes the three renderer lines in PyAutoBrain `agents/conductors/cortex/_cortex.py`. The Mind board, the intake dashboard and the shared theme are unchanged.

- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/887
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/888 (merged 2026-12-21, b4f7d22dc, human /prm)

Verification: 141 Cortex and board tests passed locally; PR CI green on Python 3.12 and 3.13. A local render of the Cortex dashboard from PyAutoCortex main showed only the button's line removed. The scoped dev-ship Heart verdict was GREEN, so the Heart RED development override granted in chat on 2026-12-21 at start_dev was not exercised at ship. PyAutoBrain was shared with homeostasis-deltas (#886) under a human conflict override; the file sets were disjoint.

## Original prompt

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
