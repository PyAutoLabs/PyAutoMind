# Model figures: annotate relations on tuple components

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- visualization
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: glance
Witness: `presentation.py` expands a tuple whose components differ in `provenance.kind` into per-component pills — `centre_0 = bulge.centre.centre_0 + 0.1` as a relation pill and `centre_1` free, `2D` context kept — pinned by a test in `test_autofit/model_figure/test_presentation.py` on the catalogue's tuple construct; the lens-side caveat removal follows once released.
Review-minutes: 3
Verified: 2026-12-18 c777c191 (PyAutoFit)
Lane: any
Epic: model-figures
Filed: 2026-09-11

Follow-up to phase 2 (`complete/2026/09/model-figures-renderer.md`), found in phase 3
(PyAutoLens#736). A relation on **one component of a tuple parameter** —
`mass.centre.centre_0 = bulge.centre.centre_0 + 0.1` in the lens cookbook's Model Customization
stage — is carried by the spec (`ParamRow.components[0].provenance.kind == "relation"` with the
expression) but `autofit/model_figure/presentation.py` draws the tuple as an ordinary free `centre`
pill: the tuple is only expanded into per-component pills when the components differ in
*sampling/sharing*, not in provenance. Scalar relations show their expression correctly.

## Ask
- In `presentation.py`, treat a differing `provenance.kind` among tuple components as a mixed state
  too, expanding into `centre_0 = bulge.centre.centre_0 + 0.1` (cream relation pill) and `centre_1`
  (free), each with the `2D` context preserved (e.g. a `centre` group label or the pill names).
- Test in `test_autofit/model_figure/test_presentation.py` with the catalogue's tuple construct; add
  the lens cookbook's case to `test_autolens/model_figure` once released.
- Remove the "not yet annotated" caveat from the PyAutoLens `model_cookbook.md` page and the
  autolens_workspace cookbook prose when it lands.

## Update 2026-11-07: re-scope to the all-relation tuple

The looks-shipped guard flagged this draft, so it was checked against PyAutoFit main 0a557d7fa (static reading, nothing run). The case described above, a relation on **one** component, already expands: `_tuple_is_uniform` (`presentation.py:674-688`) compares `_state(component)`, which returns `"relation"`, so a relation component next to a free one gives two pills. The only loss is that the expanded pills drop the `2D` context.

The lens cookbook actually sets **both** components as relations (PyAutoLens `docs/general/images/model_cookbook/make_figures.py:184-185`: `centre_0 = bulge.centre.centre_0 + 0.1`, `centre_1 = bulge.centre.centre_1 + 0.1`). Then every component is in the same state, so `_pills` (`presentation.py:735-746`) merges them into one pill using the tuple **row's** state. That row keeps the default provenance and gets `_tuple_sampling` = `"free"` (`graph_spec.py`), so the figure shows a plain free `centre` pill with no expression. Expressions are not part of the uniformity check either.

So the Ask becomes: an all-relation tuple (and, generally, a tuple with any relation component) is drawn as relation pills carrying each component's expression, with the `2D` context kept. The witness test should cover both the one-component and the all-relation construct.
