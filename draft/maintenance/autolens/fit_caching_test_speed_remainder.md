# Maintenance: finish speeding up `test_fit_caching.py`'s JAX parity test (remainder of PyAutoLens#940)

Type: maintenance
Target: autolens
Repos:
- PyAutoGalaxy
- PyAutoLens
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-18
Consequence: judge
Lane: local-dev
Unattended: needs-slicing
Issue: https://github.com/PyAutoLabs/PyAutoLens/issues/940
Witness: the key is gone from a fresh Heart board read: post-merge CI runs have every row back under 0.8 × its budget (`performance.over_budget`) and Heart flags none slowed
Source-key: slow:unit:PyAutoLens:test_autolens/point/fit/test_fit_caching.py

The first step merged as PyAutoLabs/PyAutoLens#941 (record: `complete/2026/12/fit-caching-test-speed.md`): a 2-step solver cut `test__jax_batched_parity_and_no_memo_crosses_a_trace` from about 54 s to 43 s on the laptop. Heart's per-test budget is 5 s, so the key stays.

What is left, from #941's "Not done" list (details on #940):

1. **PyAutoGalaxy cosmology cache on JAX.** `Cosmology.angular_diameter_distance_kpc_z1z2` caches only on the NumPy path. On JAX it reruns an 8193-point Simpson integral on every call (22 of 59 s in one profile).
2. **One pytree registration route for `Galaxy`.** Make the two routes agree, so the JAX checks can share the pytest process and be split into one test per check, each able to fit the budget. Moving them in-process today breaks `test_solver_spurious_core.py::test__grad_at_the_true_images_of_the_core_fixture_is_finite` with an `UnexpectedTracerError`.

Slice before a shift picks it up: item 1 is a small PyAutoGalaxy task on its own; item 2 is the larger one.
