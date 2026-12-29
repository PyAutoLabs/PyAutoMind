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
