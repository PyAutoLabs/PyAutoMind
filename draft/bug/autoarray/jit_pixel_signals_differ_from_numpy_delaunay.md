# jax.jit gives different evidences from NumPy on Delaunay fits at low coefficients

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: on the phase1_map.py points the jitted and NumPy log evidences agree to 1e-6, or the cause is documented and shown harmless.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-22
Source: PyAutoLabs/PyAutoArray#769 (scripts: Science/scratch/adapt_evidence_failures/)

## What

At small regularization coefficients the jitted log evidence of some interferometer Delaunay fits differs from NumPy by up to 4.8 (104 of 3,680 map points by more than 1, all with a coefficient below 0.01, plus 4 below 0.1). It is on `main` too. The difference enters through the pixel signals used by the `Adapt` weights. A guess, not confirmed: image pixels which land exactly on mesh points.
