# Time the faster certified point solver on the A100

Type: research
Target: PyAutoLens
Repos:
- PyAutoLens
Epic: cluster-usability
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a table of time per call on the A100 for Pandora 7 and MACS J0416 8 and 88, for the three versions below, with identical flags and log likelihoods, and the GPU chunk size kept or changed on that evidence.
Review-minutes: 5
Unattended: never
Lane: ral
Filed: 2026-12-30

PyAutoLens#997 and #998 made the certified solver faster on CPU. Both merged on 2026-12-30 without a GPU timing; the human said "well follow up on gpu". Record: `complete/2026/12/certified-solver-live-cells.md`.

Time three versions of PyAutoLens back to back, with the other libraries fixed:

- before both: `80d96a46d`;
- with #997 only: `332c8cb0d`;
- with both: `52277f4e6` (this also holds #996, which changes time delays only in the point code).

Reference from 2026-12-23, per model on an A100: Pandora 2.6 ms (batch 64), MACS J0416 12.6 ms with 8 families (batch 16) and 0.12 s with 88 (`complete/2026/12/certified-solve-speed.md`). Its scripts are in `Science/development/cluster_solver_flags/scripts/speed/` (RAL or laptop, not a cloud session).

If #998 is slower than an earlier version, first change the `"gpu"` entry of `CHUNK` in `autolens/point/solver/certified/search.py`: (least, per source, most), now (64, 16, no limit). It is a guess. Every chunk has a fixed launch cost on a GPU, so larger chunks may be faster. It sets the speed only, never the answer. If no size is fast enough, put the old evaluation of all slots back for GPUs.

Added 2027-01-02, from `active/certified_solver_mass_field_shear.md`: also time the galaxy-scale model the workspace examples now use, certified against triangle, one model and a batch of 20 (the examples' Nautilus batch is 50).

- The cell: `autolens_profiling/scripts/point_source_image/image_plane/likelihood_runtime_solved.py`, with and without `--point-solver certified` (one isothermal lens, solved source centre, no shear). It needs the autolens_profiling change from the same task. Its certified row belongs at `certified/runtime.json`, where the row from the free-centre script is now; move that one to `certified/experiments/plain_runtime/` first, if the tools allow it, as was done for the triangle rows.
- With shear in an `al.MassField`, as in `multi_dataset/features/imaging_and_point_source`, there is no cell yet. It needs PyAutoLens#1009.
- CPU reference, one cloud core, certified against triangle: 3.0 and 2.5 ms for one model with shear, 5.5 and 3.2 ms per model in a batch of 20.
