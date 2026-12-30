- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/935
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/935

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** The aggregators load graph fits with a `HierarchicalFactor`.

## Original prompt

# Aggregators fail on graphs with a HierarchicalFactor

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Themes:
- aggregator
- graphical
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `FitImagingAgg` in both libraries loads one fit per dataset from a graph fit with a `HierarchicalFactor`, scraped and written with a session.
Review-minutes: 5
Unattended: ready
Lane: any

`FitImagingAgg` raises `'ModelInstance' object has no attribute 'galaxies'` for a graph fit with a `HierarchicalFactor`. `instance_list_from` (`autogalaxy/aggregator/agg_util.py`) drops only the last entry, which is the graph, and keeps the entries of the hierarchical factor.

Confirmed on `main` with PyAutoGalaxy and a fit loaded from its output folder. PyAutoLens uses the same function. Check the other aggregators (`TracerAgg`, `GalaxiesAgg`, the interferometer ones) too.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/hier_agg.md -->
