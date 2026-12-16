## pytree-sub-model-classification
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1859
- completed: 2026-12-16
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1860
- summary: |
    Merged 0bb8ebc on the human's command in chat. `register_model` kept the first classification of each attribute for the life of the process, so a sub-model in a later model came back from jit as a leaked tracer, or had a silently zero gradient. A sub-model in any registered model is now traced whenever its value is a model instance, whatever the registration order, and `None` is no longer recorded as constant.
    PyAutoFit suite 4608 passed. PyAutoGalaxy 2906 and PyAutoLens 1351 passed against the branch. Three chained Nautilus fits were identical to main. All CI legs green.
- traps: |
    "Dynamic if any model has it dynamic" was tried and rejected: a fixed redshift becomes a traced leaf and sorting galaxies by redshift inside jit fails.
    Not fixed: an attribute that is a fixed number in one model and a prior in another still depends on registration order. Fixed number first gives a wrong gradient with respect to a concrete instance.

## Original prompt

# register_model's first classification wins, so a later sub-model leaks tracers

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: a test registering a model with an optional argument fixed or None, then one with it as a sub-model, fails on main and passes after, in both registration orders, and a fixed redshift stays a static float
Filed: 2026-12-16
Issued: 2026-12-16

## Request (verbatim, 2026-12-16)

Fix a bug in PyAutoFit's JAX pytree registration, `fit/PyAutoFit/autofit/jax/pytrees.py`. Go through the normal start_dev bug route in `~/Code/PyAutoLabs/AGENTS.md`: create a Mind prompt, present a plan and wait for approval before editing.

The bug: `register_model` records whether each attribute of a class is dynamic with `classifier.setdefault(name, is_dynamic)` (around line 114), so the earliest classification wins for the life of the process. If one process first registers a model where an optional attribute is constant or `None`, then a second model of the same class where that attribute is a prior or sub-model (as in chained searches), the attribute stays classified as constant. A jitted function that returns the instance then gives that attribute back holding a leaked tracer.

Likely fix to assess: treat an attribute as dynamic if any registered model has it dynamic. Check what this does to functions already traced under the old classification, and to attributes that must stay static, such as `redshift` (see `lens/PyAutoLens/autolens/jax/registration.py`).

First reproduce it on current `main` with a minimal class that has one optional argument, in both registration orders. Done means: a regression test that fails before the fix and passes after, the PyAutoFit test suite passing, a check that existing chained fits are unaffected, and an open PR left for the human to merge.

## Constraint

Found while building line-of-sight shear fields in PyAutoGalaxy. Do not edit that task's worktree, `PyAutoLabs-wt/effective-los-shear`.

## Reproduction and assessment (2026-12-16, PyAutoFit main 69e104666, jax 0.12.0.1, CPU)

- Constant or None first, sub-model second: the sub-model's values come back as tracers. Sub-model first: correct. A `Collection` sub-model leaks the same way.
- With a real `Galaxy`, a fixed profile then a free one raises `ValueError: Cache keys should be comparable using __eq__`.
- A plain prior does not leak in either order: `_is_jax_value` already makes a traced scalar dynamic.
- Second symptom: `jax.grad` with respect to a concrete instance silently returns a wrong value (0.3 for d(g^2)/dg at g=0.3, expected 0.6), because the attribute is treated as constant. It affects sub-models, and plain priors when None or a fixed number was registered first.
- "Dynamic if any model has it dynamic" fixes the leak but makes a fixed `redshift` a traced leaf once any model frees it, so `sorted(key=redshift)` raises TracerBoolConversionError. It also makes a constant of an unregistered class fail to return from jit. Both already happen today in the dynamic-first order.
- Prototyped rule that passes: record sub-model attributes separately from scalar ones and never un-record them; at flatten time apply that only to values whose class is a registered model instance. Do not record None. Leave scalar priors on first-wins.
- Not fixed by that rule: an attribute that is a fixed number in one model and a prior in another is still classified by registration order.
