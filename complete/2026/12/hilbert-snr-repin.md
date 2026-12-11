# Repin hilbert_snr after the HilbertSNR defaults change

- Issue: https://github.com/PyAutoLabs/autogalaxy_workspace_test/issues/144
- PRs:
  - https://github.com/PyAutoLabs/autogalaxy_workspace_test/pull/145 (merged 2026-12-11, `f8e74f7a4`)
  - https://github.com/PyAutoLabs/autolens_workspace_test/pull/386 (merged 2026-12-11, `f486aa4ef`)

## What and why
Workspace Smoke run 48855316744 failed on `scripts/imaging/jax_likelihood/hilbert_snr.py` in autogalaxy_test and autolens_test. PyAutoArray#734 (#732) changed the `HilbertSNR` defaults (peak 0.05→0.15, peak_power 8→4), so the pinned figures of merit moved. The pins now follow the new defaults: -544.75845279 (autogalaxy) and -338.58130961 (autolens).

## Verification
- On a freshly simulated `jax_test` dataset, the old defaults reproduce the old pins exactly, and the new pins pass the NumPy, vmap and jit checks.
- No other library change is involved, and no other workspace script pins a value that depends on HilbertSNR's defaults.
- PR smoke CI passed on Python 3.12 and 3.13.

## Note
A stale local `dataset/imaging/jax_test` (simulated 2026-08-29) gives about -2008 instead. Delete it to resimulate before comparing pinned likelihoods locally.

## Original prompt

---
type: bug
target: autogalaxy
issue: https://github.com/PyAutoLabs/autogalaxy_workspace_test/issues/144
---

# Repin hilbert_snr after the HilbertSNR defaults change

The Workspace Smoke imaging jobs for autogalaxy_test and autolens_test fail in `scripts/imaging/jax_likelihood/hilbert_snr.py`, because PyAutoArray#734 changed the `HilbertSNR` defaults (peak 0.05→0.15, peak_power 8→4). Update the pins to the new defaults' values: autogalaxy_workspace_test -547.27856589 → -544.75845279, autolens_workspace_test -443.73145939 → -338.58130961. Confirmed on a fresh dataset: the old defaults reproduce the old pins exactly, and the new pins pass the NumPy, vmap and jit checks. Requested by the human in-session 2026-12-11; plan approved.
