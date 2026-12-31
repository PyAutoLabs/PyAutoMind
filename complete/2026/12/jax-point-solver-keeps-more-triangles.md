# The JAX point solver no longer drops images of a source almost directly behind its lens

Shipped 2026-12-31 on the human's "Yes" to opening the PR and merging it once CI was green: PyAutoLabs/PyAutoLens#1002. No issue or prompt. Found while testing a magnification threshold of 0.5 (`draft/feature/autolens_profiling/point_source_finer_triangle_grid.md`).

- **Cause.** Under JAX the triangle solver kept at most 20 triangles per step and dropped the rest without a warning. Images which almost form a ring need more at the first steps, so a whole image could be lost that NumPy finds.
- **Fix.** The first four steps keep 64, 48, 40 and 32 triangles; later steps still keep 20. `JAX_KEPT_FIRST_STEPS` in `autolens/point/solver/shape_solver.py`.
- **Effect.** Nearly circular lenses whose number of images differs from NumPy: 97 of 1,200 before, 0 after. Of 7,600 ordinary likelihoods, three wrong ones changed and the others are identical to the last bit.
- **Cost.** 12 to 15 % more time per likelihood on one CPU core. Not timed on a GPU.

**Not fixed:** a near-perfect ring can still go over the limit without a warning (source within 0.003 arcsec of the centre: about 1 in 200 nearly circular lenses). Images which the starting grid misses need a finer grid or the certified solver.

- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/1002
