# The smooth Delaunay options: A100 times, Nautilus and more lenses

Type: research
Target: autolens_profiling
Repos:
- autolens_profiling
- PyAutoArray
Themes:
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the `TIME` lines of `submit_delaunay_smooth_times_a100_fp64` are stored for lenses 1 and 3, and for one simulated lens and the COSMOS-Web ring the Nautilus evidence and lens parameters of the default `DelaunayNN`, of `distance` + `edge` + `pixel_signals="image"` and of RTU are compared over at least 3 seeds each.
Review-minutes: 10
Lane: any
Filed: 2027-01-01

Split out of `make-delaunay-smooth` when it was closed: phases 1 to 3 and most of phase 4 are in its record, `complete/2027/01/make-delaunay-smooth.md` (PyAutoLabs/PyAutoArray#806, #811; scripts PyAutoLabs/autolens_profiling#606). Read its results first. What is left needs RAL or the laptop.

`DelaunayNN(split_areas="distance", outside_hull="edge", pixel_signals="image")` samples at 70 to 87% of RTU's score on four lenses, against 44 to 49% for the default on two. It is off by default. These runs decide whether it is worth more than that, for searches which are not gradient-based too.

## Do

Write the pass and fail rules into this file before each deciding run.

1. **A100 times.** `sbatch hpc/batch_gpu/submit_delaunay_smooth_times_a100_fp64` in `autolens_profiling`, on a `main` of PyAutoArray with #805. 2 hours at most. Keep the lines which start with `TIME`. On a CPU a gradient takes about 1.3 times the default's, and 2.4 to 3.1 times RTU's.
2. **Nautilus.** Evidence and lens parameters with the settings of the pipelines (`HilbertSNR`, 1250 points). No job is written yet. The default jumps and the options mostly do not, so look at whether the evidence and the errors change, and at the number of likelihood calls.
3. **More lenses.** SLACS J1430+4105: its source is too clumpy for the multi-Gaussian fit which gave the other real lens its adapt image, so it needs a pixelized fit first (`real1.py`, about 10,500 pixels). A system with several lens galaxies: see `draft/research/autolens_profiling/several_galaxy_delaunay_jumps_and_samplers.md`, where the jumps are much larger.

## Only if 1 to 3 are good

- **The outer edge.** One jump of 0.3 to 0.7 is left on two of three lines of lens 1, when a mesh pixel crosses the outer edge. A ring of fixed outer points removes it, and took lens 1 from 75 to 94% of RTU, but lens 2 stayed at 71%. It is trial code in `variants.py`.
- **The default.** Changing it is the human's decision.

## Do not repeat

Holding the triangles fixed (they fold over), turning or stretching the split crosses, `KNearestNeighbor` (the lens model depends on the number of neighbours), 400 points from `Hilbert` with 2 x 2 rays (not what the pipelines use).
