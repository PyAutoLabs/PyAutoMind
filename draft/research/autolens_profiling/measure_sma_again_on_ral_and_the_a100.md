# Measure the committed sma results again, now that the dataset has a signal

Type: research
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- interferometer
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: every current sma runtime row, parity witness and gradient record is from the dataset with noise 2.6, and the notes that quote an old one say so.
Review-minutes: 6
Unattended: needs-access
Lane: ral
Filed: 2026-12-28

Split out of `complete/2026/12/sma-dataset-contains-no-signal.md` (PyAutoLabs/autolens_profiling#602). That changed the noise of `sma` from 1000 to 2.6 per visibility and measured the pinned CPU values again. Everything committed from RAL and the A100 still has the old noise, which hid the source completely:

- 29 parity witnesses, 32 runtime rows, 54 breakdowns and 8 `gradient.json` files under `results/interferometer/*/sma` and `results/datacube/*/sma`. Some may be superseded already: measure only the current ones.
- **Delaunay timings do change:** the numba likelihood is 60% to 75% slower on one CPU core, because the positive-only solve does more work. The rectangular numba likelihood and Gaussian light on JAX are unchanged there. The A100 was not measured.

Delaunay gradients: read `complete/2027/01/make-delaunay-smooth.md` first.
