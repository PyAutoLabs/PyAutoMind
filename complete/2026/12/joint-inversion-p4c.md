- issue: https://github.com/PyAutoLabs/autolens_inference/issues/91
- completed: 2026-12-22
- workspace-pr: https://github.com/PyAutoLabs/autolens_inference/pull/92
- summary: the `multi_dataset/delaunay_joint` validation chain: the five SLaM stages of `multi_dataset/delaunay`, each one `AnalysisImagingJoint` over four Euclid exposures with one shared source and fixed shifts and rolls.
- scope: code only. NOT done: runs of record and the PyAutoInsight entry. They need a tagged release with joint fits, then the human's RAL go (`draft/feature/autolens_inference/joint_inversion_p4c_runs_of_record.md`).
- pilots (laptop, test mode, not committed): all five stages complete on numba sparse and JAX dense, with linear and with fixed lens light. Test mode shows the chain runs, not that it recovers the lens.
- parity: at the simulated lens, numba sparse, JAX dense and NumPy dense give log evidence -167866.089913. At the random test-mode draws (about -1e8) the two routes differ by about 1e-5 relative.
- CI: the first run was red because the exports were generated before the commit they stamp; regenerating them after it fixed it.

## Original prompt

# Joint inversion phase 4c: validation chain for the same-wavelength joint likelihood

Type: feature
Target: autolens_inference
Repos:
- autolens_inference
Difficulty: large
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: the five-stage `multi_dataset/delaunay_joint/euclid` chain runs end to end under `PYAUTO_TEST_MODE=1` on numba_cpu sparse and jax_cpu dense, and writes a valid `stages.json`
Unattended: no
Lane: any
Epic: joint-inversion
Filed: 2026-12-22
Issued: 2026-12-22
Issue: https://github.com/PyAutoLabs/autolens_inference/issues/91

Phase 4c of `draft/feature/autoarray/joint_inversion_epic.md`, design D12. The 4a Eyes review passed on 2026-12-22. Phase 4b is autolens_profiling#569.

Add the likelihood `multi_dataset/delaunay_joint` to `autolens_inference`, on the four Euclid exposures of the 4b cell.

## Plan

- New family `scripts/misc/slam/_multi_dataset_joint.py`: `source_lp[1]`, `source_pix[1]`, `source_pix[2]`, `light[1]`, `mass_total[1]`, as `_multi_dataset.py`, each stage one `al.AnalysisImagingJoint` in place of a `FactorGraphModel`.
- One lens, one source and one regularization for all exposures. Every `DatasetModel` is fixed at its true shift and roll, as in 4b. (The existing family frees the second dataset's offset and gives each dataset its own regularization.)
- The result is one `ResultImagingJoint`, not a list with one result per dataset. Adapt images come from its `adapt_images_list`; the reference exposure's give the mesh. This is the wiring to prove first: nominally it is phase 7's.
- Leaf `scripts/multi_dataset/delaunay_joint/validation/euclid_slam.py`. The wall gate reads the instrument from the leaf's name.
- Simulator: the exposures of `autolens_profiling/scripts/misc/simulators/multi_dataset_joint.py`, same numbers.
- Register the cell: `inference_catalogue.py`, `export_inference_summary.py`, the smoke list in `lint.yml`, and the family tests.
- Setups: `jax_gpu_dense_fp64` (A100) and `numba_cpu_sparse_fp64` (RAL CPU), two seeds.
- PyAutoInsight: an entry for the cell once a validation record exists.

## Gates

- Laptop: test-mode runs only. No real chain: the two-dataset HST chain took 4 to 5 h on an A100 and 27 to 35 h on RAL CPU.
- RAL runs need a tagged release which contains joint fits (PyAutoLens#962 too), then the human's go for the packet.
- autolens_inference#90 edits `lint.yml` and regenerates `README.md` and `dashboard/`, which this also changes. Start after it merges, or on the human's override.
