# The certified point solver evaluates only its live cells: 1.6 to 7 times faster on CPU

Shipped 2026-12-30 on the human's "Prm": PyAutoLabs/PyAutoLens#998. Asked for in chat ("Can you try and speed up the cluster certified solver"); no issue or prompt. The merge gate: all four GitHub checks green, no Heart merge freeze set in the cloud session, no release running.

- **What changed.** Each source has 128 or 256 search slots per level, of which a cluster source typically fills 4 to 90. The live cells of all sources are now gathered and evaluated in small chunks. One bound for a group of neighbouring triangles rules out most of the starting lattice. Proofs, slot limits and defaults are the same.
- **It replaces the step of PyAutoLens#997**, merged two hours earlier (`complete/2026/12/certified-solver-skips-empty-slots.md`). The checks of its tests are kept.
- **Solver only, four CPU cores, `main` with #997 against this:** Pandora 7 sources 96 to 38 ms; a MACS-like stand-in 1.55 to 0.30 s with 16 sources and 10.0 to 1.44 s with 88; one galaxy-scale source 5.1 to 2.5 ms.
- **Same answers:** every flag, count and mask is identical on those models and 400 random solves. Images agree to 3e-12 arcsec.

**Not tested:** a GPU, the full cluster likelihood, the real MACS J0416 model. The GPU timing is filed: `draft/research/autolens/certified_solver_live_cells_gpu_timing.md`.

- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/998
