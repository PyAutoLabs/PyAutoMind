- issue: https://github.com/PyAutoLabs/autolens_profiling/issues/572
- completed: 2026-12-23
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/575
- summary: the `multi_dataset/delaunay_joint_colour/hst_f160w` profiling cell: JAX and numba runtime and breakdown scripts, simulator and catalogue registration.
- scope: code and laptop pilots only. NOT done: rows of record, the GPU and JAX sparse routes, a complete numba runtime row. They need the human's RAL go.
- finding (busy laptop, numba, 2,680 parameters): the coupled joint solve takes 35.9 s against 4.3 s independent; 32.6 s of it is the positive-only reconstruction. The solver is the target of a later speed-up, not the factorization.

## Original prompt

# Joint inversion phase 8b: profile the multi-wavelength likelihood

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- multi-band
- profiling
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: every script of the new cell runs on the laptop and matches the dense NumPy reference; lint.yml's checks pass
Review-minutes: 15
Unattended: ready
Lane: any
Epic: joint-inversion
Phase: 8b
Filed: 2026-12-22
Issued: 2026-12-22

Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/572

Launched by the human with "Start phase 8" (2026-12-22, auto mode to open PRs), after 8a passed its Eyes review. Design note D12.

Phase 8b of the joint-inversion epic: profile the joint likelihood of several wavebands whose source reconstructions are linked by a colour regularization.

## Plan
- New cell `multi_dataset/delaunay_joint_colour/hst_f160w`: HST F814W (0.05", the imaging standard cell of `hst`) and WFC3/IR F160W (0.13", a new instrument entry), one Delaunay mesh, one regularization per band, and a free colour regularization.
- Runtime and breakdown scripts for JAX dense and numba sparse, following `multi_dataset/delaunay_joint` (#568).
- Two run variants: two exposures per band (mixed), and the same bands without the colour regularization. The second gives the cost of the coupling.
- The breakdown measures the coupled solve and determinants themselves. They decide whether a block-tridiagonal solver is worth building.
- Registry, tests and catalogue.

## Not here
Measurements of record need a tagged release with colour regularization (PyAutoArray#774, PyAutoGalaxy#904, PyAutoLens#968) and the human's go for the RAL runs. Pulse designations follow the rows.

Effective level: supervised; merge mode: human /prm.
