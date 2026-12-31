# Developer profiling data: uv files are mirrored since the v sign change, and seven pins are out of date

Type: maintenance
Target: autolens_workspace_developer
Repos:
- autolens_workspace_developer
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Witness: All jax_profiling scripts named here meet their pins at rtol 1e-4 on data in the MeasurementSet convention, and a dirty image of each dataset peaks where its tracer.json puts the source.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2.

**No unexplained numerics change.** With the April library (27 August for `misc`) and each pin's own inputs, all seven pins reproduce to 1e-11. NumPy, eager JAX and jit agree on main to 3e-11.

**The data is the fault to fix first.** PyAutoArray#736 (11 December) made `uv_wavelengths` follow the MeasurementSet convention. The committed `sma` and `hannah` datasets under `jax_profiling/dataset/interferometer/` were simulated before it, so the scripts now fit north-south mirrored data. Negating `v` brings both MGE scripts back to their pins. `alma_high_res` is as old and was not run. `jit/interferometer/delaunay.py` still passes, because its `sma` pin was measured on mirrored data.

| Script | Cause of the move |
|---|---|
| `gradient/imaging/mge.py` | -889.6: its own light-profile bins went from [4,2,1] to [4,2,2] (`9e0e351`); +2.67: PyAutoArray#803 |
| `jit/interferometer/pixelization.py` | +9.21: PyAutoArray#683 (log det H); +0.05: mirrored data |
| `gradient/interferometer/mge.py` | -0.96: mirrored data; +0.03: PyAutoArray#803 |
| `jit/interferometer/mge.py` | -0.43: mirrored data |
| `misc/pixelization_sparse_cpu.py` | +9.21: as #683 (not bisected); -0.37: light-profile bins |
| `jit/point_source/image_plane.py`, `source_plane.py` | simulator noise 0.2" to 0.005" (`c002f18`); source plane also PyAutoLens#792 |

**Do, in this order.** Convert the datasets (or simulate them again), then measure the pins again with the reason beside each, then add a small smoke test: five `jit` scripts were broken for nine days and nobody saw it.

**For the human.** Which point-source dataset the pins should use: the committed JSON has 4 positions at 0.05", the simulator makes 2.

**Not affected (read, not run).** `sma.fits` in the workspaces only gives baselines to simulators, and SDP.81 is exported as the measurement set stores it.

**Same repository, small.** `searches_minimal/{nautilus,dynesty,lbfgs}_simple.py` do not catch `ModelParameterException`; `source_science/results/{2,3}_*` hold FITS files without `PYROWS`; `cluster_tutorial_timing/time_cluster_scripts.py:145` fails `check_x64_guard.py`.
