- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/887
## Summary
An in-memory interferometer fit with `dataset.apply_sparse_operator(...)` now reloads through `ag.agg` / `al.agg` with its sparse operator rebuilt, so the reloaded fit uses the same sparse inversion as the original instead of silently falling back to the dense path.

## Changed
- PyAutoGalaxy (PyAutoLabs/PyAutoGalaxy#887): `analysis.py` writes a `SPARSEOP=True` header card to `dataset.fits` for in-memory datasets with an operator (new public constant `SPARSE_OPERATOR_HEADER_KEY`); `aggregator/interferometer/interferometer.py` rebuilds the operator on reload when the card is present, raising if the rebuild fails. PyAutoLens's `al.agg` uses the same loader.

## Verification
- Witness held: the reloaded dataset's `sparse_operator` is set and the inversion class matches (`InversionInterferometerSparseNumba`), with real Dynesty searches through `ag.agg` and `al.agg` (worker) and a file round trip with log evidence equal to rel 1e-8 (tests).
- Independent Opus adversary review, 2026-12-18: CLEAN. A control run with the header key renamed failed 2 of the 3 new tests. PyAutoGalaxy aggregator + interferometer: 117 passed; PyAutoLens: 77 passed.
- CI green. Merged by the human's /prm, 2026-12-18.

## Follow-up
- Outputs written before this change still reload without an operator (no card).
- `method`, `eps`, `batch_size` and chunk sizes are not recorded; the rebuild uses defaults (numerical differences only).
- The operator is rebuilt on every reload, even for plotting; it could be made lazy.
- Behaviour change for release notes: a dataset built with `sparse_operator=` passed directly, with unequal real and imaginary noise, now raises on reload instead of silently dropping the operator.
- Unfiled older bug found in the worker's review: combined fits ignore each child's settings on reload. Imaging fits were not checked for the same loss.

## Original prompt

# Aggregator reload of an in-memory sparse-operator interferometer fit silently falls back to the dense path

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- interferometer
- sparse-operator
- aggregator
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: glance
Witness: a fit run with `dataset.apply_sparse_operator(...)` and reloaded through `al.agg` / `ag.agg` rebuilds a dataset whose `sparse_operator` is not `None` (or raises a clear error), and the reloaded fit's inversion class matches the original.
Review-minutes: 3
Unattended: ready
Verified: 2026-12-17 a888d795 (PyAutoGalaxy)
Lane: any

Found 2026-09-30 in the Discussion #13 phase-2 survey. `autogalaxy/aggregator/interferometer/interferometer.py` `_interferometer_from`
rebuilds `aa.Interferometer(data, noise_map, uv, transformer_class)` and never re-attaches a sparse operator, so a reloaded sparse fit runs
`InversionInterferometerMapping`/w-tilde instead — a silent class change (cf. memory: assert the inversion class before blaming hardware).
Fix: persist a `sparse_operator` marker (settings json or `dataset.fits` header) in `save_attributes` and re-apply on reload; the array-free
case shipped in `complete/2026/09/streaming-p2-fit-save-reload.md` (PyAutoGalaxy#639 + PyAutoLens#758).
