# DelaunayNN, Matern and interferometer fits still recompile on every visualization

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- jax-compile
- visualization
Difficulty: medium
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: a second eager fit_for_visualization compiles 0 programs for DelaunayNN, Matern, interferometer and sparse-operator fits; jitted likelihoods are bit-identical.
Review-minutes: 8
Unattended: ready
Lane: any
Blocked-by: PyAutoArray#785, PyAutoArray#772, PyAutoArray#776
Filed: 2026-12-24

PyAutoArray#785 stopped quick updates from recompiling on rectangular and Delaunay sources, with a `lazy_jit` decorator. What is left has the same cause, loop bodies defined inside functions:

- **DelaunayNN:** the Sibson `lax.map` in `sibson.py`, 1 program and about 2 s per call. It reads module-level tuning flags, which must first become static arguments.
- **Matern kernels:** the Bessel loops in `bessel.py`, 3 programs and about 0.6 s per call. The `matern_*` files are held by PyAutoArray#772 and #776.
- **Interferometer and sparse-operator fits:** their `lax.scan` and `fori_loop` bodies look the same, but were not measured. Measure them first.

`test_eager_jax_compiles.py`, added by PyAutoArray#785, counts compiles and can be extended.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
