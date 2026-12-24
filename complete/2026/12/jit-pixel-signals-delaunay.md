## jit-pixel-signals-delaunay
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/784 (merged c610815239)
- approved: cloud Growth run of 12 bugs, launched by the human 2026-12-24; merged on the human's message "merge the green PRs in the right order"
- review: by the orchestrating session, not a separate review agent; CI green. Before merging, the 15 PRs of the run were merged together and all four library suites run: PyAutoArray, PyAutoGalaxy (3791) and PyAutoLens (1657) passed with no failure; PyAutoFit had only the 18 failures main has in that container. The merged mains equal the tested trees.
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/784
- summary: Jitted Delaunay fits count the same data points per source pixel as NumPy, through a zero-weight tolerance of 1e-9. **JAX evidences change** where mesh points coincide with data points under Adapt-type regularization (up to 177 on main, now about 1e-10). Not checked: the phase1_map.py points of the witness, whose script is on the laptop. The human merged without that run. Follow-ups filed: draft/bug/autoarray/jax_log_det_curvature_reg_inaccurate_at_tiny_coefficients.md and numpy_jax_mapping_ties_on_symmetric_source_grids.md.

## Original prompt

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
