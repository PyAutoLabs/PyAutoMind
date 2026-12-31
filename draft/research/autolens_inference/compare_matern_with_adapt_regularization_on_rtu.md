# Compare Matern with Adapt regularization on RTU meshes on a GPU

Type: research
Target: autolens_inference
Repos:
- autolens_inference
- PyAutoArray
Themes:
- pixelization
- hpc-gpu
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-31
Consequence: judge
Witness: A results note in autolens_inference with, per lens and for both regularizations on the same data, the log evidence, lens parameters with errors, source error where the truth is known, wall time and sampler settings, ending in a recommendation (change the default / offer as an option / keep Adapt) that a human decides.
Review-minutes: 30
Unattended: never
Lane: gpu

## Original request (human, 2026-12-31)

> yes file both tasks and save the test scripts

This is the first of the two tasks: run Matern against `Adapt` through the real pipeline on a GPU, over more lenses. It decides whether to change the default.

## Question

Should `MaternAdaptKernel` (`nu=0.5`, `scale` free, `smooth_counts=True`) replace `Adapt` as the regularization used with `RectangularRTUAdaptImage`? No library code is needed to run it.

## Evidence so far (CPU, gradient-based optimiser, mass centre fixed, lens light already subtracted)

Three simulated lenses, `Adapt` then Matern:

| | Lens 1 | Lens 2 | Lens 3 |
|---|---|---|---|
| Source error, 20 x 20 | 0.068, 0.057 | 0.104, 0.072 | 0.042, 0.037 |
| Source error, 28 x 28, 4 x 4 rays | 0.067, 0.057 | 0.090, 0.062 | 0.040, 0.033 |
| Best log posterior, 20 x 20 | 1923, 1950 | 895, 920 | 9752, 9824 |
| Starts reaching the best peak, of 12 | 10, 12 | 9, 12 | 12, 12 |

- **Bias (lens 2, 28 x 28, 12 noise realisations):** mean offsets from the truth 0.05-0.14 sd with Matern, 0.22-0.37 with `Adapt`; same scatter; source error lower in 12 of 12.
- **SLACS J1430+4105:** best log posterior +121 (20 x 20). Hidden 5 x 5 blocks of pixels predicted better in 3 of 3 folds. Lens parameters move by at most 0.12 sd. Starts equal, 11 of 12.
- **COSMOS-Web ring (noise map times 0.6, see the noise-map task):** +8 (20 x 20) and +13 (28 x 28). Hidden blocks better in 13 of 18 folds, but the total over the folds is worse, because of three folds which hide at least 80 % of the bright source light. It therefore fails the rule set beforehand. Starts equal, 10 of 12.
- **Cost on a CPU:** gradients about the same, likelihood values alone 1.2-1.6 times slower, HMC steps about 20 % smaller (68 % interval 0.71-1.00 times `Adapt`'s).

## Not tested, so to do here

1. The standard SLaM source pipeline with its own searches, free mass centre and lens light, on a GPU.
2. Nested sampling, where the slower likelihood value counts: wall time and number of evaluations.
3. More lenses, real and simulated, chosen before looking at any result.
4. A prior for `scale`. The trial used log-uniform over 0.038-3.8 on a lattice about 2 wide; fitted values ran from 0.2 to 1.6.

## Rules to fix before running

State the pass rule first. Suggested: higher evidence on most lenses, source error no worse on any simulated lens, lens parameters within 1 sd, no more failed searches, and wall time at most 1.3 times `Adapt`'s.

## Scripts

`draft/research/autolens_inference/matern_against_adapt_on_rtu_assets/` holds the trial scripts, starting points, prepared real-lens inputs and the full record (`NOTES.md`). To run them, set `REPOS` and `WORKSPACE` (see `env.sh`), source `run.sh` in an empty folder and call e.g. `run starts matern0.5@4 0` (Matern 0.5 on lens 4); `batches.txt` lists every run made. The files in `lib/` come from the `delaunay_smooth` scripts on the autolens_profiling branch `claude/tender-mayer-0qwj5w`.

## Related

`draft/research/autolens_inference/kernel_regularization_distances_adaptive_rectangular.md` asks whether kernel distances should use the stretched lattice, which is what this trial used. Settle the choice of default with both results in hand.

<!-- formalised by the Intake (Conception) Agent on 2026-12-31 from file:/tmp/claude-0/s/788681857458/scratchpad/t1.md -->
