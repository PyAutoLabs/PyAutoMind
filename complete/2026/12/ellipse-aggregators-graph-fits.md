- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/936
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/936

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** The ellipse aggregators load graph fits.

## Original prompt

# Ellipse aggregators look wrong for graph fits

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- aggregator
- graphical
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: the ellipse aggregators load one result per dataset from a graph fit of two ellipse datasets, from its output folder and from a database.
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-12-29

`autogalaxy/aggregator/ellipse/ellipses.py` (line 58) uses `fit.instance.ellipses`. For a graph fit the instance is that of the whole graph. This was read in the code, not run: reproduce it first, and close this if it cannot happen.

Source: cloud Growth shift of 2026-12-29.
