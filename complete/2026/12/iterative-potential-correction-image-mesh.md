- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/996
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/996

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** `IterDpsiSrcInvAnalysis` takes an image mesh for the source, and its checkpoints can be written.

## Original prompt

# A search with iterative potential correction cannot use an image mesh for its source

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- potential-correction
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: a search with `IterDpsiSrcInvAnalysis` runs with a Delaunay source mesh with `AdaptSplit`.
Review-minutes: 4
Unattended: ready
Lane: any
Filed: 2026-12-29

`IterDpsiSrcInvAnalysis` (`autolens/potential_correction/iterative.py`) has no `src_image_mesh` argument, unlike the fit it makes. A search therefore cannot use a source mesh which is built from an image mesh, such as Delaunay.

Source: cloud Growth shift of 2026-12-29.
