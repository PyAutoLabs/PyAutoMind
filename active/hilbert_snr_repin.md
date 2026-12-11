---
type: bug
target: autogalaxy
issue: https://github.com/PyAutoLabs/autogalaxy_workspace_test/issues/144
---

# Repin hilbert_snr after the HilbertSNR defaults change

The Workspace Smoke imaging jobs for autogalaxy_test and autolens_test fail in `scripts/imaging/jax_likelihood/hilbert_snr.py`, because PyAutoArray#734 changed the `HilbertSNR` defaults (peak 0.05→0.15, peak_power 8→4). Update the pins to the new defaults' values: autogalaxy_workspace_test -547.27856589 → -544.75845279, autolens_workspace_test -443.73145939 → -338.58130961. Confirmed on a fresh dataset: the old defaults reproduce the old pins exactly, and the new pins pass the NumPy, vmap and jit checks. Requested by the human in-session 2026-12-11; plan approved.
