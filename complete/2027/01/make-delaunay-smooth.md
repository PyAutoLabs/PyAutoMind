- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/806
- completed: 2027-01-01
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/811
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/606
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/811
- summary: the jumps of a Delaunay likelihood can be removed, but RTU stays the better mesh for gradient searches. `DelaunayNN` has a third option, off by default, `pixel_signals="image"`: `AdaptSplit` reads the adapt image where each mesh pixel was placed in the image plane, so its signal does not change with the lens model.
- follow-up: `draft/research/autolens_profiling/delaunay_smooth_a100_times_nautilus_and_more_lenses.md` has what this task did not do: A100 times, the Nautilus evidence, several lens galaxies and SLACS J1430+4105.
- heart-red-override: development only, live human 2026-12-28 and 2026-12-31; the merge was asked for separately ("Prm", 2026-12-31, and "Yes do the recommended steps", 2027-01-01). RED reasons: body of PyAutoArray#811.

**Result.** Sampling score as a share of RTU's, settings of the pipelines (`HilbertSNR`, 1250 points), two to four chains each; the pass mark of 70% was set before the runs:

| | Lens 1 | Lens 2 | Lens 3 | COSMOS-Web ring (real) |
|---|---:|---:|---:|---:|
| Default | 44% | | | 49% |
| `distance` + `edge` | 60% | 79% | 60% | 52% |
| `distance` + `edge` + `pixel_signals="image"` | 75% | 71% | 70% | 87% |

- Lenses 2 and 3 have no margin, and on lens 2 there is no gain. Without `distance` + `edge` the option made sampling worse (26%).
- One jump of 0.3 to 0.7 is left on two of three lines of lens 1, from the outer edge. A ring of fixed outer points removes it, as trial code only.
- **Use:** RTU by default. For a Delaunay source, fit a multi-Gaussian source first, start from its best model, then use the three options.
- **What failed:** holding the triangles fixed, turning or stretching the split crosses, `KNearestNeighbor` (the lens model depends on the number of neighbours), Matern + `edge` (36 to 50% of RTU).

**Traps.**
- The first runs used `Hilbert` with 400 points and 2 x 2 rays, which is not what the pipelines use. Ask which settings count before the first run.
- One chain is not a score: RTU's second chain on lens 3 took the option from 78% to 70% of it.
- A short chain from a poor start looked like a bad lens model (2.4 sd); a better start removed it.

Scripts and results: `scripts/misc/hazards/delaunay_smooth` in `autolens_profiling`.

## Original prompt

# Make the likelihood of a Delaunay mesh smooth

Type: research
Target: PyAutoArray
Repos:
- PyAutoArray
- autolens_profiling
Themes:
- pixelization
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a results note gives, for every variant tried on at least three lenses, the largest jump left, the L-BFGS and trajectory results against RTU and the cost of a likelihood, and names one variant to use or says that none is worth it.
Review-minutes: 25
Unattended: needs-slicing
Lane: any
Filed: 2026-12-28
Issued: 2026-12-28

The human, 2026-12-28, in chat: "give me a follow up prompt to more extensively investigate how to make Delaunay smooth".

**Question.** Can a Delaunay source have a likelihood with no jumps, so that gradient searches work on it as they do on RTU, without a worse source or a much slower likelihood? If so, which variant, and should it be a default?

## What is known

One simulated Euclid-like lens, 430 mesh points, `AdaptSplit` with smooth ray counts. Full record: `complete/2026/12/delaunaynn-smooth-options.md`. Library: PyAutoLabs/PyAutoArray#805, merged.

| | L-BFGS starts at the best fit | Trajectory acceptance, middle step | Largest jump |
|---|---:|---:|---:|
| `Delaunay` | 1 of 12 | none useful | 2.2 |
| `DelaunayNN` | 1 of 12 | 0.50 | 2.8 |
| `DelaunayNN`, `voronoi` + `edge` | 5 of 12 | not run | 2.8, rare |
| `DelaunayNN`, `distance` + `edge` | 8 of 12 | 0.74 | 0.02 |
| RTU with `Adapt` | 11 of 12 | 0.97 | below 1e-6 where the old count jumped by 2.8 |

Where the jumps come from:

1. **Interpolation** (`Delaunay` only). Linear interpolation in triangles jumps when two triangles swap their shared edge. The natural-neighbour weights of `DelaunayNN` do not. This is built into the triangles, so plain `Delaunay` cannot be repaired without replacing its weights or holding its triangles fixed.
2. **Areas of the split cross** (both). A third of the area of the touching triangles jumps at a swap. `split_areas` replaces it.
3. **The outer edge** (both). Outside points take the nearest vertex. `outside_hull="edge"` repairs that, on `DelaunayNN` only.
4. **A pixel joining or leaving the outer edge** (both). Not repaired: 0.02 with `edge`, and up to 2.8 with `voronoi`, which switches its formula there.
5. **The last ray leaving a pixel** (any mesh). Repaired by the fade in #805.

Do not repeat these. Do not judge a variant by its best log posterior: `distance` scored 34 higher mostly because it is another regularization.

## Before anything else

- Work from `main` of PyAutoArray, which has #805.
- Scripts and results: `scripts/misc/hazards/delaunay_smooth/` on the branch `claude/optimistic-lamport-a2t7zf` of `autolens_profiling` (no PR). Start with its `README.md`. `dcheck.py` must reproduce the stored scores.
- Write the variants, the rules and the predictions here before the runs that decide.

## Phase 1: smooth, or smaller crosses?

`distance` puts its crosses about 30 % closer in than the default. That alone may be why it did better than `voronoi`. Run both with `areas_factor` changed so that their median cross has the same size, at the default size and at the smaller one. Same 12 starts and 32 draws. This decides which of the next ideas matters.

## Phase 2: remove the outer edge

Try in this order and stop at the first which leaves no jump above 1e-4 along six lines through two models:

1. **A ring of fixed outer points.** Put the zeroed edge points in the source plane, on a circle or ellipse which moves smoothly with the traced points and always contains them. The outer edge is then always the ring, no pixel can join it and no ray is outside it, so causes 3 and 4 both go. Check what a far ring does to pixels next to it, and that the ring stays zeroed.
2. **Voronoi cells cut off at the outer edge.** Their area does not switch formula when a pixel reaches the edge.

## Phase 3: other ways to the same end

Each is a short trial with the jump scan first, and the search tests only if the scan is clean.

- **No split cross at all.** `DelaunayNN` with a Matern kernel regularization (`MaternAdaptKernel`) uses only distances between pixels, so cause 2 is gone with code that exists today. Do this one first.
- **Smoothness from the interpolation itself**: a penalty on the gradient of the natural-neighbour source, integrated over the source plane.
- **Triangles held fixed.** Choose the triangles at one model, hold them while a search runs, then update them. Exact gradients for plain `Delaunay` between updates. Say when a held triangle folds over, and what the evidence then means.
- **Cheaper smooth weights** (Laplace weights, from the lengths of Voronoi edges over distances) if natural neighbours turn out to be the slow part. `KNNBarycentric` exists: scan it as it is, for comparison.

Also list the places where the likelihood has a kink and no jump (the largest-pixel normalisation of the signals, the positive-only solver, the border relocator, a ray passing through a mesh point). Say whether any of them limits the trajectories once the jumps are gone. This would explain the gap to RTU.

## Phase 4: is it worth using?

Take at most two variants, and compare them with `DelaunayNN` as it is and with RTU:

- **Lenses:** the simulated one, a second simulated one with a different source and noise, one at HST resolution, one with several lens galaxies (jumps there have a median of 19: `draft/research/autolens_profiling/several_galaxy_delaunay_jumps_and_samplers.md`), and at least one real lens.
- **Rule for the optimiser:** at least 4 more of 12 starts within 1 of the best of their own variant than with the default.
- **Rule for the trajectories:** mean acceptance higher by at least 0.05 at any step size, with a 95 % interval which excludes 0.
- **Same science:** Nautilus, two seeds, old and new. Lens parameters within 1 sigma. Report the shift of the evidence, which will not be zero.
- **Cost:** a whole likelihood and its gradient, at 400 and 1,500 mesh points, on a CPU and on the A100. The options in #805 add about 40 % to the mesh step alone on one CPU core.
- **A real gradient sampler** (NUTS), as effective samples per second against RTU. Trajectories were only a stand-in.

Phases 1 to 3 fit in a cloud session: one run with gradients takes about 3.5 GB, so at most three at once on 16 GB. The real lens, the A100 and the Nautilus fits at size need the laptop or RAL.

## Stop early if

- No variant leaves jumps under 1e-4 on two lenses. Then say what is left and recommend RTU.
- The best variant is smooth but its trajectories stay well below RTU, and no kink explains it.

## Rules

- New behaviour is an option which is off by default, and must not change the identifier of fits which do not use it. #805 shows how.
- Changing a default is the human's decision, after a real lens.
- Draft PRs only. If Heart is RED, ask before any library change.

---

# Record

Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/806

**Checks before the start, 2026-12-28.** #805 is merged. `dcheck.py` gives 1901.157, 1905.262 and 1935.118 on today's `main`, against 1901.167, 1905.241 and 1935.115 stored.

## Phase 1: rules, written before its runs

Median size of the crosses, over 3 best models and the 12 starts, as a fraction of the default's: `voronoi` 1.03, `distance` 0.70, each within 0.02 (standard deviation). So two of the four arms exist, and two are new:

| | Default size | Smaller size |
|---|---|---|
| `voronoi` + `edge` | exists (`areas_factor` 0.5) | **new**, `areas_factor` 0.338 |
| `distance` + `edge` | **new**, `areas_factor` 0.714 | exists (`areas_factor` 0.5) |

The existing optimiser runs were made before the fade of #805, which changed their best scores by 0.02 or less. Trajectories of `voronoi` at the default size were never run and are new too.

- *Optimiser.* Count the starts of 12 which end within 1 of the best of their own arm. The size matters if the two small arms together beat the two default-size arms by at least 7 of 24. The formula matters if the two `distance` arms together beat the two `voronoi` arms by at least 7 of 24. Less than 7 is unclear.
- *Trajectories.* Mean acceptance of 32 draws at the middle step (0.2). An effect counts if it is at least 0.05 and its 95 % bootstrap interval over the draws excludes 0.
- *Prediction.* The formula matters more than the size, because `voronoi` keeps jumps of up to 2.8 at the outer edge, whatever the size.

**Changed after 3 of 32 trajectory draws of `voronoi`, before any other.** The step of the trajectories came from the curvature at the best model of each arm, by finite differences. The best model of `voronoi` is next to a model where a pixel reaches the outer edge, where its gradient is very steep, and the curvature came out with an eigenvalue of -24,562. The draws started up to 923 below the best. That tests the curvature and not the likelihood, so all new arms use one curvature, that of the stored `distance` arm, around their own best model. The three draws are thrown away. The stored arm of the default used its own curvature, which was sound.

## Phases 2 and 3: rules, written before their scans

**Scan.** 301 points along each of six lines, three through the best model of the default and three through that of `distance` + `edge`. A step which the cubic through its neighbours does not have, above 3e-5, is halved down to 1e-10 of the unit cube. What is left is the jump. A kink leaves nothing.

- *A variant passes* if its largest jump on the six lines is below 1e-4. Only variants which pass are scanned on a second and a third simulated lens, and only those which pass on two lenses get the optimiser and trajectory tests, with the rules of phase 4 (at least 4 more of 12 starts than the default's 1; acceptance higher by 0.05 at any step, 95 % interval excluding 0).
- *Ring.* The 30 zeroed edge points sit on an ellipse 1.1 times as large as the smallest one which contains every ray and mesh point. Centre and shape are the mean and covariance of the mesh points, and the largest radius is a power mean, so it moves smoothly. The cross of a ring point gets the spacing of the ring as its size.
- *Penalty on the gradient.* For the linear source on the triangles the integral of |grad s|^2 is a sum over edges of (length of the Voronoi edge / distance) (s_i - s_j)^2. The weight of an edge is zero at the moment it is swapped, so this has no jump and needs no split crosses. Half of it equals the split crosses on an even mesh, so it is close to the present regularization.

| Variant (all with `outside_hull="edge"`) | Prediction |
|---|---|
| ring + `voronoi` | passes |
| ring + `distance` | passes |
| ring + penalty on the gradient | passes, with more kinks than `voronoi` |
| Matern, edge points as they are | fails by about 0.02, from pixels which join the outer edge |
| ring + Matern | passes |
| `KNNBarycentric` as it is | fails |

**Changes to the scan, 2026-12-28, after the first lines.** It first tested only the 12 largest steps of a line, which left ten of 1.2e-4 to 2.7e-4 untested on the first one. Every step above 7e-5 is now tested, and the earlier scans were completed. The halving stops when less than 2e-5 is left, so 2e-5 is the smallest jump it can rule out. Control: on the default it finds a jump of 2.8 on each of its three lines.

**Search tests: arms and predictions, written before they run.** Every ring variant which passes the scan on lenses 1 and 2 gets the same 12 starts and 32 draws on lens 1, in this order: penalty on the gradient, `voronoi`, Matern, `distance`. Trajectories share the one curvature of phase 1. Scale of the Matern kernel fixed at 0.1.

- Rules: those of phase 4. At least 5 of 12 starts within 1 of the best of their own arm; acceptance higher than the default's by 0.05 at any step, 95 % interval excluding 0. RTU did 11 of 12 and 0.77 / 0.97 / 0.997 in the same tests.
- Prediction: 8 to 10 starts for each, as `distance` + `edge` had 8 with jumps of 0.02 only, and the starts it lost ended far from the best, which jumps of that size do not explain. Acceptance at the middle step between 0.74 and 0.97. The penalty on the gradient a little lower than `voronoi`, for its kinks.

## Results so far, 2026-12-28

**Phase 1, optimiser.** Starts of 12 within 1 of the best of their own arm:

| | Default size | Smaller size | Together |
|---|---:|---:|---:|
| `voronoi` + `edge` | 5 | 3 | 8 of 24 |
| `distance` + `edge` | 5 | 8 | 13 of 24 |
| Together | 10 of 24 | 11 of 24 | |

By the rule (a difference of at least 7) neither the size (1) nor the formula (5) has a clear effect. Best log posterior: `voronoi` 1905.2 and 1921.2, `distance` 1933.3 and 1935.1, in the order of the columns.

**Phase 2, scan.** Largest jump on the lines done, where 2e-5 is the smallest the scan can rule out:

| | Lens 1 | Lens 2 |
|---|---:|---:|
| Default | 2.8 (3 lines) | not run |
| Ring + `voronoi` + `edge` | below 2e-5 (6 lines) | below 2e-5 (6 lines) |
| Ring + penalty on the gradient | below 2e-5 (6 lines) | below 2e-5 (6 lines) |
| Ring + `distance` + `edge` | below 2e-5 (6 lines) | below 2e-5 (3 lines so far) |
| Ring + Matern | below 2e-5 (3 lines so far) | not run |

The ring works, so Voronoi cells cut off at the outer edge are not needed.

**Phase 3, triangles held fixed.** Not worth a search test. The posterior is about 0.003 to 0.006 of the prior range wide. After a move of 0.003 a held triangle has folded over in 6 of 8 directions, after 0.001 in at most 1 of 8.

**Phase 1, trajectories, and the answer.** Mean acceptance of 32 draws, one curvature for all:

| Step | `voronoi`, default size | `voronoi`, smaller | `distance`, default size | `distance`, smaller | Smaller minus default size | `distance` minus `voronoi` |
|---|---:|---:|---:|---:|---:|---:|
| 0.4 | 0.03 | 0.13 | 0.08 | 0.14 | +0.08 (-0.01 to 0.17) | +0.03 (-0.04 to 0.10) |
| 0.2 | 0.36 | 0.47 | 0.61 | 0.74 | +0.12 (-0.03 to 0.27) | +0.26 (0.12 to 0.40) |
| 0.1 | 0.75 | 0.72 | 0.92 | 0.87 | -0.04 (-0.16 to 0.07) | +0.16 (0.05 to 0.27) |

At the middle step, which the rule is for, the formula has an effect and the size does not have a clear one. The optimiser counts point the same way but do not pass the rule. So `distance` did better because of its formula, which has no jump of 2.8 at the outer edge, and not because its crosses are smaller. The two formulas also differ in how the size is shared among the pixels, which this test does not separate from the jumps.

**Search tests, optimiser, ring + penalty on the gradient: 4 of 12 starts within 1 of the best (1940.7). It fails the rule (5).** It has no jumps, so they are not the reason. Three of the other eight converged to a local maximum with the wrong lens (scores 1588, -661 and -1032) and five ran out of their 200 evaluations. Added after this result, as a diagnosis and not for the count: those of the five are continued with 400 more evaluations, and the default gets its trajectories again with the common curvature.

## Correction, 2026-12-28: the trajectories with one shared curvature are not a fair comparison

**The answer of phase 1 above is withdrawn.** All arms used the curvature of the `distance` arm. That favours the `distance` arms:

- Ring + `voronoi` has no jumps, but accepts 0.03 at step 0.2, less than `voronoi` with them (0.36). Its energy errors there have a median of +243. That is a step too large for its curvature, and not roughness.
- For the default and ring + `voronoi`, 68 % and 66 % of the draws at step 0.1 end with an energy lower by more than 0.5, because the draws start too far out. The usual acceptance counts each of those as 1, which gives 0.81 and 0.89. Counting an error of either sign, exp(-|dH|), gives 0.22 and 0.28. The other arms have 0.48 to 0.74.
- On the lines scanned, `voronoi` + `edge` jumps by 0.004 at most (first model), and not by 2.8. The 2.8 is from the earlier record.

So whether the formula or the jumps made `distance` better is open again. The optimiser counts do not depend on this.

One job was also killed for lack of memory: the default has 28 draws of 32 with the shared curvature. Four runs with gradients were up at once; now at most three.

**Repeat, rules written before its runs.** Each arm gets its own curvature at its own best model, from gradients half a standard deviation to each side, in two passes, so that single jumps and kinks average out (`metric2.py`). Same 32 draws, steps and length. All arms are rerun, the default included.

- An effect counts if the usual acceptance passes the rule as before (at least 0.05, 95 % interval excluding 0; step 0.2 for phase 1, any step against the default for phase 4), and exp(-|dH|) changes in the same direction at the same step.
- Phase 1 compares the same four arms. If ring + `voronoi` then beats `voronoi` at step 0.2, removing the jumps helps by itself.
- Prediction: ring + `voronoi` between 0.6 and 0.95 at step 0.2. No prediction for phase 1.

This is chosen after seeing results, so it is weaker evidence than a first run.

## Results, 2026-12-28, second part

**Scan, complete lines only** (largest jump; 2e-5 is the smallest the scan can rule out):

| | Lens 1 | Lens 2 | Lens 3 (HST resolution) |
|---|---:|---:|---:|
| Default | 24 (6 lines) | not run | not run |
| `KNNBarycentric` | 10 (3 lines) | not run | not run |
| `voronoi` + `edge` | 0.004 (3 lines) | not run | not run |
| Ring + `voronoi` | below 2e-5 (6 lines) | below 2e-5 (6 lines) | not run |
| Ring + penalty on the gradient | below 2e-5 (6 lines) | below 2e-5 (6 lines) | below 2e-5 (2 lines) |
| Ring + `distance` | below 2e-5 (6 lines) | below 2e-5 (6 lines) | not run |
| Ring + Matern | below 2e-5 (6 lines) | not run | not run |
| Matern + `edge`, no ring | below 2e-5 (6 lines) | not run | not run |

- The prediction for Matern without the ring was wrong: it passes. All it needs is in the library already. So it takes the place of ring + Matern in the search tests, after a scan of lens 2.
- `KNNBarycentric` fails, as predicted.

**Optimiser.** Ring + `voronoi`: 6 of 12 starts within 1 of the best (1905.8). It passes the rule (5). `voronoi` without the ring had 5, so the ring itself adds little here.

**Continued starts of ring + penalty on the gradient** (diagnosis, not counted). With up to 400 more evaluations one of the four tried reaches the best (1917 to 1940.7). The others stop at 1912, 1358 and 914. So most of what is lost is other local maxima, which smoothness does not cure.

**Changed before any draw of the repeat.** The own curvature of the default (-701 and -41 at its best model) and of ring + penalty (-13) is negative in some directions, so their best models are not smooth maxima. `metric2.py` first replaced a negative curvature by 1, which would start draws far outside the posterior. It now takes the size of the curvature without its sign, at least 1.

**Added 2026-12-28, after the human asked about alternatives to Delaunay: `KNearestNeighbor` with Matern, written before its scan.** It interpolates with a Wendland kernel over the 10 nearest mesh points, whose width is `radius_scale` times the distance to the tenth. At the default of 1.5 the tenth still has weight when it is exchanged for another point, so that should jump. At 1.0 its weight is zero there. Prediction: 1.5 fails and 1.0 passes, with the Matern regularization (no split crosses, so no triangles anywhere). Same scan, lens 1, both models for 1.0 and the first for 1.5.

**Ripple, looked at after the scans, 2026-12-28 (not a rule).** Root mean square distance of the 301 points of a line from a polynomial of degree 4, lens 1 and lens 2. A real feature of the likelihood counts too, and the lines are few:

| | Lens 1, first model | Lens 1, second model | Lens 2 |
|---|---:|---:|---:|
| Default | 0.48 to 0.52 | 0.06 to 3.69 | not run |
| Ring + `voronoi` | 0.01 to 0.07 | 0.05 to 1.14 | 0.29 to 1.18 |
| Ring + penalty on the gradient | 0.01 to 0.05 | 0.02 to 0.62 | 0.20 to 0.93 |
| Ring + `distance` | 0.02 to 0.20 | 0.01 to 0.09 | 0.01 to 0.38 |
| Matern + `edge` | 0.02 to 0.15 | 0.04 to 0.07 | 0.01 to 0.04 (2 lines) |

The sharpest direction is the ellipticity against the shear, in every arm.

**Test of the cause, written before its runs.** If the ripple comes from how few rays meet each source pixel, 4 x 4 rays per image pixel in place of 2 x 2 should at least halve the 1.14 of ring + `voronoi` on that line. One line (second model, line 0), ring + `voronoi` and Matern + `edge`.

## Results, 2026-12-29

**Trajectories, each arm with its own curvature.** Acceptance of 32 draws (first two arms; the others are running):

| Step | `voronoi` + `edge` | Ring + `voronoi` | Change (95 % interval) | exp(-\|dH\|), without and with the ring |
|---|---:|---:|---:|---:|
| 0.4 | 0.23 | 0.51 | +0.28 (0.05 to 0.49) | 0.18, 0.42 |
| 0.2 | 0.65 | 0.96 | +0.30 (0.17 to 0.45) | 0.53, 0.82 |
| 0.1 | 0.81 | 0.99 | +0.17 (0.07 to 0.30) | 0.72, 0.95 |

By the rule, removing the outer-edge jumps helps by itself: the formula, the size of the crosses and the regularization are the same in both. Ring + `voronoi` is close to RTU's 0.97 at the middle step and 0.997 at the smallest, and below its 0.77 at the largest. RTU's numbers are from the earlier study with its own recipe for the curvature, so this is not yet a like for like comparison. The prediction (0.6 to 0.95 at step 0.2) was slightly low.

**`KNearestNeighbor` with Matern.** Both predictions held on lens 1. `radius_scale` 1.0: no jump above 2e-5 on six lines. 1.5, the default: jumps of 0.11 to 0.12 on each of three lines. Ripple with 1.0: 0.00 to 0.05. So 1.0 goes on: scan of lens 2 and one model of lens 3, and if lens 2 passes, the 12 starts and 32 draws, with the rules as before. Prediction: 5 to 8 starts, 0.9 or more at step 0.2.

**Matern + `edge`, no ring.** Lens 2 passes too: below 2e-5 on six lines. Its ripple there is 0.01 to 0.17 with all six lines (the table above had two).

**Ring + penalty on the gradient.** Lens 3 passes: below 2e-5 on three lines.

**More rays.** With 4 x 4 rays the ripple of ring + `voronoi` on its worst line falls from 1.14 to 0.48, so by more than half, as the test asked. Matern + `edge`: 0.07 to 0.04. One line each. The scans took 2.4 and 1.9 times as long, on a machine with other runs.

**Trajectories of the other arms, each with its own curvature: the test itself is not good enough.** Acceptance at steps 0.4 / 0.2 / 0.1, then how far below their best model the draws start (median; 3.7 is right for 8 parameters):

| | Acceptance | exp(-\|dH\|) | Start |
|---|---|---|---:|
| Default | 0.28 / 0.61 / 0.61 | 0.12 / 0.18 / 0.09 | 9.1 |
| `voronoi`, default size | 0.23 / 0.65 / 0.81 | 0.18 / 0.53 / 0.72 | 4.3 |
| `voronoi`, smaller | 0.36 / 0.74 / 0.80 | 0.25 / 0.56 / 0.66 | 2.9 |
| `distance`, default size | 0.55 / 0.73 / 0.80 | 0.30 / 0.58 / 0.69 | 4.8 |
| `distance`, smaller | 0.00 / 0.25 / 0.59 | 0.00 / 0.06 / 0.28 | 19.8 |
| Ring + `voronoi` | 0.51 / 0.96 / 0.99 | 0.42 / 0.82 / 0.95 | 3.1 |
| Ring + penalty on the gradient | 0.28 / 0.59 / 0.85 | 0.14 / 0.36 / 0.71 | 5.8 |

- By the letter of the rule both effects of phase 1 now count with the opposite sign: smaller crosses -0.19 (-0.31 to -0.08), `distance` -0.20 (-0.31 to -0.10). With the shared curvature they were +0.12 and +0.26.
- `distance` with smaller crosses went from 0.74 to 0.25 with nothing changed but the recipe for the curvature, and its draws start far too wide. So the test measures the recipe at least as much as the mesh.
- **Phase 1 is not decided by the trajectories, and the optimiser counts were unclear.** Whether smoothness or smaller crosses helped cannot be told from these runs.
- The gain from the ring reported above has the same weakness: ring + `voronoi` is the arm with the best calibrated curvature. It is a lead until the next test.

**Replacement, rules written before its runs: short HMC chains which tune themselves** (`chain.py`). Same code for every arm and for RTU. The metric comes from the draws and their gradients, the step from an acceptance of 0.8. 50 draws of warm-up, 50 kept, 8 leapfrog steps, two chains per arm, one from the best model and one from beside it. On Gaussians whose widths were wrong by up to 10 times it finds the metric, and its step at an acceptance of 0.8 comes out between 0.98 and 1.28 (8 chains).

- *Measure.* The step at an acceptance of 0.8, in units of the tuned metric: the tuned step times (q(0.4) / q(a / 2))^(1/2), with q the normal quantile and a the acceptance of the kept draws. About 1.1 is a perfect Gaussian. Next to it: whether the two chains agree on the lens parameters, within 1 standard deviation.
- *Helps:* both chains at least 1.5 times the larger of the two of the default.
- *As good as RTU:* the mean of the two at least 0.7 times the mean of RTU's.
- *Arms:* RTU, default, `voronoi` + `edge`, ring + `voronoi`, Matern + `edge`, `KNearestNeighbor` 1.0 + Matern. The last three have no jumps.
- *Prediction:* RTU 0.8 to 1.1, the three without jumps 0.5 to 0.9, default below 0.3.
- RTU also gets the 12 optimiser starts again here, for a like for like count.

**Scans.** `KNearestNeighbor` 1.0 + Matern passes lens 2: below 2e-5 on six lines. Matern + `edge` on lens 3: below 2e-5 on two lines so far. `voronoi` + `edge` on lens 1: at most 0.011 on six lines, so the 2.8 of the earlier record did not turn up on them.

**Lens 3, all scans done.** Ring + `voronoi`, ring + `distance`, Matern + `edge` and `KNearestNeighbor` 1.0 + Matern: no jump above 2e-5 on three lines each. With ring + penalty on the gradient, five variants now pass on three lenses.

**Optimiser, 12 starts, lens 1.** Starts within 1 of the arm's own best, with RTU run again in the same code:

| | Starts | Best | Evaluations, median of those starts | Other starts which ran out of evaluations (200) |
|---|---:|---:|---:|---:|
| RTU | 11 | 1922.7 | 70 | 0 of 1 |
| Ring + `voronoi` | 6 | 1905.8 | 170 | 4 of 6 (a fifth ran out of iterations) |
| Matern + `edge` | 6 | 1984.4 | 138 | 6 of 6 |
| `KNearestNeighbor` 1.0 + Matern | 6 | 1968.1 | 116 | 4 of 6 |
| Ring + penalty on the gradient | 4 | 1940.7 | 114 | see above |
| `voronoi` + `edge`, small jumps | 5 | 1905.2 | 95 | not looked at |
| Default | 1 | 1901.2 | 124 | not looked at |

- Three of the variants without jumps pass the rule (5). None comes near RTU, which needs about half the evaluations. The prediction for `KNearestNeighbor` (5 to 8) held.
- They do no better than `voronoi` + `edge` with its small jumps, so getting rid of the last jumps is not what limits the optimiser.
- The best values of different regularizations are not to be compared as a measure of quality.
- Most of the lost starts ran out of evaluations. So they may be slow and not stuck. *Diagnosis, not counted, written before its runs:* go on with up to 400 more evaluations from the lost starts of the two Matern arms which ran out. Prediction, from ring + penalty where 1 of 4 got there: 2 or 3 of 6 for Matern + `edge`, 1 of 4 for `KNearestNeighbor`.

**Self-tuning chains, first ten of twelve** (`chains.py`). Score = step at an acceptance of 0.8 in units of the tuned metric, chain 0 / chain 1:

| | Score | Mean | Two chains agree on the lens within 1 sd |
|---|---:|---:|---|
| RTU | 0.61 / 0.63 | 0.62 | yes, 0.2 at most |
| `KNearestNeighbor` 1.0 + Matern | 0.54 / running | | |
| Ring + `voronoi` | 0.30 / 0.26 | 0.28 | yes, 0.1 at most |
| Matern + `edge` | 0.17 / running | | |
| `voronoi` + `edge` | 0.19 / 0.01 | 0.10 | no, up to 2.4 |
| Default | 0.002 / 0.046 | 0.02 | no, up to 5.5 |

- Ring + `voronoi` *helps* by the rule (both at least 0.07), and is not *as good as RTU* (0.43 needed).
- `voronoi` + `edge` does not pass: one of its chains is as bad as the default, although its jumps are 0.011 at most on the scans.
- The predictions for RTU (0.8 to 1.1) and for ring + `voronoi` (0.5 to 0.9) were too high.

**Phase 1 again, with this test. Rules written before the runs.** Two chains each: `voronoi` smaller, `distance` default size, `distance` smaller; and with the ring, so without jumps, `voronoi` smaller and `distance` smaller (from the best model of ring + `voronoi`, taken up by L-BFGS first).

- *Size counts* if both chains of the smaller crosses reach at least 1.5 times the larger of the two at the default size, same formula. *Formula counts* the same way, `distance` against `voronoi` at the same size. With the ring the two comparisons are smaller against default size for `voronoi`, and `distance` against `voronoi` at the smaller size.
- *Smoothness* is ring + `voronoi` against `voronoi` + `edge`: 0.26 and 0.30 against a largest of 0.19, so 1.36 and 1.6 times. By the same rule that falls just short.
- *Prediction:* with the ring neither counts. Without it the two chains of an arm differ too much to tell.
- Ring + penalty on the gradient gets its two chains too. Prediction 0.2 to 0.4.

**Chains, now complete for the six arms.** `KNearestNeighbor` 1.0 + Matern: 0.54 / 0.49, mean 0.51, the two chains agree within 0.2 on the lens. It is *as good as RTU* by the rule (0.43 needed), the only variant which is. Matern + `edge`: 0.17 / 0.25, mean 0.21, agree within 0.2; *helps*, not as good as RTU.

**Continued starts** (diagnosis, not counted). Matern + `edge`: 3 of the 6 get to the best (1984.4), the others stop at -217, 836 and 1264, so 9 of 12 with up to 600 evaluations. `KNearestNeighbor`: 0 of 4, all four stop where they were. So the starts it loses are in other maxima, and are not slow. Predictions were 2 or 3 of 6, which held, and 1 of 4, which did not.

**Next for `KNearestNeighbor` 1.0 + Matern, rules written before the runs.**

- *Sampling on two more lenses.* Two chains each for RTU and `KNearestNeighbor` on lens 2 and lens 3, ring + `voronoi` on lens 2. Holds if its mean score is at least 0.7 of RTU's on both. Prediction: holds on lens 2, not sure on lens 3 (HST resolution, more rays per source pixel).
- *Source* (`quality.py`). Reconstruction at the best model found, in the image plane before the PSF, against the simulated source, over the pixels above 5 % of its peak. *Not worse* if the rms error is at most 1.1 times that of the default `DelaunayNN` on lens 1, and of ring + `voronoi` on lens 2. RTU's number on lens 1 (0.068) was seen while testing the script; no other. Prediction: 1.0 to 1.2 times, so it can go either way.
- *Speed* (`gcheck.py`, idle machine). *Not much slower* if a value and a gradient take at most 1.5 times those of the default `DelaunayNN`. Prediction: faster, as there are no triangles.

**Source on lens 1.** Rms error against the simulated source: `KNearestNeighbor` 1.0 + Matern 0.062, default `DelaunayNN` 0.069, RTU 0.068. So 0.91 times the default: *not worse* on this lens, and the prediction (1.0 to 1.2) was too high. One simulated lens, one noise realisation.

**Phase 1, answered by the self-tuning chains: it is smoothness, not the size of the crosses** (lens 1). Scores, chain 0 / chain 1:

| | Default size | Smaller |
|---|---:|---:|
| `voronoi`, no ring | 0.19 / 0.01 | 0.13 / 0.01 |
| `distance`, no ring | 0.26 / 0.27 | 0.25 / 0.25 |
| `voronoi`, ring | 0.30 / 0.26 | 0.26 / 0.26 |
| `distance`, ring | not run | 0.23 / 0.27 |

- *Size does not count*, for either formula, without the ring or with it.
- *Formula*, no ring: `distance` counts at the smaller size (1.9 times), and falls just short at the default size (1.37 and 1.44 times, 1.5 needed). With the ring it does not count (0.23 and 0.27 against 0.26).
- So the gain of `distance` over `voronoi` disappears once the ring takes away the jumps at the outer edge. This fits jumps as the cause. The two chains of `voronoi` without the ring differ by 20 times, while every arm with the ring gives 0.23 to 0.30.
- Predictions held: neither counts with the ring. Without it only `voronoi` was as scattered as I expected.
- Ring + penalty on the gradient: 0.28 / 0.24, as predicted. All Delaunay arms without jumps end at 0.21 to 0.28 on average. So there is a ceiling for Delaunay at under half of RTU which is not made by jumps.

**Lens 2.** RTU 0.63 / 0.48, mean 0.56. `KNearestNeighbor` 1.0 + Matern 0.42 / 0.37, mean 0.39. Ring + `voronoi` 0.24, second chain running. `KNearestNeighbor` *holds by the letter* (0.389 needed, 0.393 found), which is too close to call. RTU's two chains also disagree on the lens there, by 3.7 sd in one ellipticity component, and both had an acceptance of 0.97 or more, from which the step at 0.8 is a long extrapolation. *Decided now, before the runs:* two more chains for both arms on lens 2, and the mean of all four counts, whatever it says.

**Lens 2, final.** Four chains each: RTU 0.63 / 0.48 / 0.53 / 0.51, mean 0.54. `KNearestNeighbor` 1.0 + Matern 0.42 / 0.37 / 0.38 / 0.38, mean 0.39, which is 0.72 of RTU, so it *holds* (0.70 needed), narrowly. Ring + `voronoi` 0.24 / 0.27, mean 0.25, 0.47 of RTU. One ellipticity component differs between the chains of every arm (by 2.1 sd for RTU, 1.3 for `KNearestNeighbor`, 3.6 for ring + `voronoi`), so 50 draws are few for this lens.

**Lens 3, so far.** `KNearestNeighbor` 1.0 + Matern 0.64 / 0.67, mean 0.65, the two chains agree within 0.1 on the lens. RTU 0.87, one chain. The other one was killed for lack of memory, with three chains of this larger lens at once, and is run again after the timings. 0.65 is 0.75 of the one RTU chain.

**Source on lenses 2 and 3.** Rms error against the simulated source. Lens 2: `KNearestNeighbor` 1.0 + Matern 0.066, ring + `voronoi` 0.095, RTU 0.104, so *not worse* (0.70 times ring + `voronoi`). Lens 3: 0.047 against 0.042 for RTU, and its chi squared is 6476 for 6092 pixels, against 6069 for RTU. So on the sharper image it seems to blur the source a little. The rule named no comparison for lens 3. *Added before its runs:* the default `DelaunayNN` and Matern + `edge` on lens 3, from the model of the list taken up by L-BFGS. The first is the comparison (1.1 times), the second tells the mesh from the regularization.

**To check.** In `gcheck.py` the gradient of `KNearestNeighbor` 1.0 + Matern differed from central differences by 5e-3 (relative) on lens 1 and 7e-4 on lens 3, where the others are at 1e-4 or less apart from RTU on lens 3 (4e-4). Rounding, a kink, or a wrong gradient: `fdcheck.py` looks at several steps and places.

**Speed** (`time1.py`, CPU of the cloud container, 4 cores, nothing else running, median of 7, seconds for a value / a value and gradient):

| | Lens 1 (1528 pixels) | Lens 3 (6092 pixels) |
|---|---:|---:|
| RTU | 0.20 / 0.55 | 1.76 / 5.17 |
| Default `DelaunayNN` | 0.47 / 2.23 | 1.46 / 5.78 |
| `KNearestNeighbor` 1.0 + Matern | 0.20 / 0.66 | 0.74 / 2.18 |
| Ring + `voronoi` | 0.53 / 1.73 | 1.47 / 7.39 |
| Matern + `edge` | 0.46 / 1.54 | 1.67 / 7.24 |

`KNearestNeighbor` is *not much slower*: it takes 0.3 to 0.5 times as long as the default. The numbers of a GPU can be different, which is for phase 4.

**The gradient of `KNearestNeighbor` is right** (`fdcheck.py`, four models on lens 1 and four on lens 3, a random direction each). Its difference from central differences falls with the step, from up to 15 at 1e-4 to 0.02 to 0.31 at 1e-6 (on gradients of 42 to 3446), and grows again at 1e-7, where rounding takes over. A wrong gradient would keep the same difference. The fall is as expected from curvature and from small kinks where the tenth neighbour is exchanged.

**Which term is rough** (`terms.py`, line 0 through the second model of lens 1, 101 points; root mean square from a polynomial of degree 4). Total / chi squared / regularization term / the two determinants together: default 3.69 / 1.65 / 2.10 / 0.39; ring + `voronoi` 1.13 / 0.36 / 1.15 / 0.37; Matern + `edge` 0.07 / 0.19 / 0.19 / 0.35; `KNearestNeighbor` 1.0 + Matern 0.05 / 0.04 / 0.02 / 0.01; RTU 0.02 / 0.01 / 0.01 / 0.001. So the split crosses are the largest part of what is left on Delaunay. One line.

**Knobs of `KNearestNeighbor`, asked by the human, rules written before the runs.** In the human's experience it gave worse lens models, which depended on the number of neighbours, where Delaunay has no such setting. All results above are at one setting (10 neighbours, `radius_scale` 1.0, Matern `scale` 0.1). On lens 1 its posterior is 2.5 and 2.1 sd from the truth in `ell_comps_1` and `gamma_1`, more than the other arms (at most 2.1), which could be this.

- *Runs* (`knobs.py`): the best model again with 6, 8, 15 and 20 neighbours, `radius_scale` 1.5, and Matern `scale` 0.05 and 0.2, on lenses 1, 2 and 3.
- *A setting matters* if a lens parameter moves by more than 1 posterior sd, or the source error by more than 10 %, between 6 and 20 neighbours. If it does on any lens, `KNearestNeighbor` is not recommended without a rule for the number of neighbours.
- *Prediction:* the source error depends on it on lens 3, and the lens parameters by 0.5 to 1.5 sd.

**The human asked: can `AdaptSplit` itself be made smoother, and should its crosses turn with the source plane or the triangles?** Total ripple on the same line (line 0 through the second model of lens 1), with the ring: `voronoi` 1.14, `distance` 0.09, against 0.07 for Matern + `edge` and 0.05 for `KNearestNeighbor`. So the formula of the size makes the difference there, and `AdaptSplit` with `distance` is as smooth as Matern. Turning every cross by 45 degrees leaves it at 0.09. A cross which is stretched along its own mesh, without triangles (`"cross":"local"`), is being tried. One line, so a lead.

**Knobs, lens 1.** Source error with 6, 8, 15 and 20 neighbours: 0.066, 0.063, 0.061, 0.058 (10: 0.062). From 6 to 20 it changes by 12 %, so by the rule *the number of neighbours matters*. The lens parameters move by 0.9 sd at most between 6 and 20. `ell_comps_1` is 2.2 to 3.0 sd from the truth at every setting, so that offset does not come from the number of neighbours.

**Crosses, complete.** Ring + `distance` with crosses stretched along the local mesh: ripple 0.44, so 5 times rougher than without. Ring + `voronoi`: turned by 45 degrees 1.01, stretched 6.4. So the crosses should stay as they are.

**Knobs, lens 2.** From 6 to 20 neighbours `ell_comps_0` moves by 1.9 posterior sd and `gamma_2` by 1.7, in steps of the same direction, and the source error by 9 %. So *the number of neighbours matters*, on the lens parameters here and on the source on lens 1: `KNearestNeighbor` is not recommended without a rule for it. The length of the Matern kernel matters more for the source on lens 2: 0.095, 0.066 and 0.061 at 0.05, 0.1 and 0.2 (lens 1: 0.064, 0.062, 0.063). The chi squared rises with every setting which smooths more.

**Lens 3, final.** RTU 1.02 / 0.87, mean 0.94. `KNearestNeighbor` 1.0 + Matern 0.64 / 0.67, mean 0.65, which is 0.69 of RTU: *does not hold* (0.70 needed), narrowly. The chains agree on the lens within 0.3 for both. RTU's first chain had an acceptance of 0.96, so its score is a long extrapolation. Over the three lenses it is at 0.83, 0.72 and 0.69 of RTU.

**Lens 3, source and knobs.** Rms error against the simulated source: Matern + `edge` 0.034, ring + `distance` 0.039, default `DelaunayNN` 0.040, RTU 0.042, `KNearestNeighbor` 1.0 + Matern 0.047. The last is 1.19 times the default, so its source is *worse* there by the rule (1.1). The same Matern on `DelaunayNN` gives the best source, so the loss comes from the nearest-neighbour interpolation. It is not the number of neighbours: 6 to 20 give 0.048 and move the lens by less than 0.3 sd, as do two other lengths of the kernel (0.3 sd at most between them).

## Result of phases 1 to 3, 2026-12-29

**Recommendation: RTU for gradient searches. No variant of the Delaunay mesh is worth changing the library for, and no default should change.** Everything here is on simulated lenses.

| Variant | Largest jump, lens 1 / 2 / 3 | L-BFGS starts of 12, lens 1 | Chain score as a share of RTU, lens 1 / 2 / 3 | Source error, lens 1 / 2 / 3 | Value and gradient, lens 1 / 3 |
|---|---|---:|---|---|---|
| RTU | not scanned here | 11 | 1 | 0.068 / 0.104 / 0.042 | 0.55 / 5.2 s |
| Default `DelaunayNN` | 24 / - / - | 1 | 0.04 / - / - | 0.069 / - / 0.040 | 2.2 / 5.8 s |
| `voronoi` + `edge` | 0.011 / - / - | 5 | 0.16 / - / - | - | - |
| `distance` + `edge` | 0.02 (earlier study) / - / - | 8 | 0.40 / - / - | - | - |
| Ring + `voronoi` | below 2e-5 on all | 6 | 0.45 / 0.47 / - | 0.074 / 0.095 / - | 1.7 / 7.4 s |
| Ring + `distance` | below 2e-5 on all | not run | 0.40 / - / - | - / - / 0.039 | - |
| Ring + penalty on the gradient | below 2e-5 on all | 4 | 0.42 / - / - | - | - |
| Matern + `edge` | below 2e-5 on all | 6 | 0.34 / - / - | 0.063 / - / 0.034 | 1.5 / 7.2 s |
| `KNearestNeighbor` 1.0 + Matern | below 2e-5 on all | 6 | 0.83 / 0.72 / 0.69 | 0.062 / 0.066 / 0.047 | 0.66 / 2.2 s |

A dash was not run. The jumps of lens 3 are from three lines, the others from six.

- **Phase 1:** smoothness, not the size of the crosses.
- **Phase 2:** the ring of outer points takes away the last jumps, so Voronoi cells cut off at the edge were not tried.
- **Phase 3:** Matern and the penalty on the gradient have no jumps with the edge repaired. Triangles held fixed fold over within about one posterior width. `KNNBarycentric` jumps by 10. Laplace weights were not tried: they would make it faster, and speed is not what fails.
- **The first reason to stop did not apply** (jumps are gone on three lenses). **The second mostly does:** every Delaunay variant without jumps samples at under half of RTU.
- **Kinks.** RTU shares the normalisation by the largest pixel, the positive-only solver and the border relocator, so these cannot explain the gap to it. `KNearestNeighbor` with the same mesh points and the same Matern scores 2.5 times Matern + `edge` on lens 1. So the natural-neighbour interpolation is the main suspect. Whether by its kink where a ray passes a mesh point or by its strong curvature is *not settled*. A C1 natural-neighbour interpolant would tell, and is new code.
- **`KNearestNeighbor` is not recommended**, although it samples best after RTU: its lens model depends on the number of neighbours (1.9 sd on lens 2), its source is blurred on lens 3, and it is under the mark there.
- **To stay with Delaunay and `AdaptSplit`:** `DelaunayNN(split_areas="distance", outside_hull="edge")`, which is in the library since #805. It has jumps of up to 0.02, and yet the most starts of any Delaunay variant, and the same chain scores as with the ring (0.25 and 0.25). So the ring is not worth adding for it. Matern + `edge` had the smallest source error of the Delaunay meshes where it was measured, but has a length to choose.

**Phase 4** is not needed to choose a mesh for gradient searches. It is worth running only to decide whether `distance` + `edge` should become the default for other searches: a real lens, Nautilus evidence and parameters, and the A100, on the laptop or RAL.

## Phase 4 and more on Delaunay, 2026-12-29

The human, after the result above: "Do phase 4 and keep investigating delaunay isnkey". No computer can be attached to this session, so the A100 part cannot run here. The rest is tried in the cloud, with two real lenses which are in `autolens_workspace`: `slacs1430+4105` (HST) and `cosmos_web_ring` (JWST). Still no library change and no merge.

**Two variants go on, both in the library today:** `DelaunayNN` with `distance` + `edge` and `AdaptSplit`, and with `edge` and Matern (`scale` 0.1). Against the default and RTU.

**Rules, written before the runs.**

- *Optimiser*, lens 2: at least 4 more of 12 starts within 1 of the best of their own arm than the default.
- *Chains*, lenses 2 and 3: two each. Mean score as a share of RTU, which is known there (0.54 and 0.94).
- *Real lens:* the lens light is fitted and taken off first, with the same result for every arm. Then the same 12 starts and chains. There is no truth, so the arms are compared with each other.
- *Nautilus*, two seeds: the lens parameters within 1 sigma of the default.
- *Prediction:* `distance` + `edge` 6 to 9 starts and 0.3 to 0.5 of RTU, Matern + `edge` 5 to 8 and 0.3 to 0.5, default 0 to 3 starts.

**What holds Delaunay back: more rays.** With 4 x 4 rays per pixel in place of 2 x 2 the ripple of two variants fell by about half. This needs no new code. Chains of both variants and of RTU with 4 x 4, lens 1, two each. *It helps* if both chains reach at least 1.5 times the larger of the two at 2 x 2 (0.25 for both). Prediction: 0.3 to 0.45 for both, and RTU changes little.

**Changed before any draw of the test with more rays.** A gradient with 4 x 4 rays takes about 12 s and up to 9 GB, so a full chain would take three hours. Those chains now start from the best model at 2 x 2 rays, with the metric and the step of the chain at 2 x 2 rays with the same number, and tune only the step: 20 draws of warm-up, 30 kept. Same measure and rule. The first attempt was lost, when I started two more fits beside it and the memory ran out.

**Real lenses, step 1** (`real1.py`). COSMOS-Web ring: lens light, isothermal mass with shear and a multi-Gaussian source reach a chi squared of 1346 for 2010 pixels, the same from 11 of 12 starts within 8 of each other. It is used first. SLACS J1430+4105: 44312 for 10545 pixels, as its source is far from smooth, so its adapt image needs a pixelized fit, which has five times the pixels and may be too slow here.

**The image mesh was not the recommended one, found when the human asked.** Every Delaunay and nearest-neighbour run above uses `Hilbert(pixels=400, weight_power=1.0, weight_floor=0.0)` on the simulated source image without noise, plus 30 edge points, as the study of #805 did. The workspace recommends `HilbertSNR(pixels=1000)` on the S/N map, and the soft S/N map for the regularization. On lens 1, at 400 points, `HilbertSNR` puts 78 points where the source is below 5 % of its peak, and the old mesh 38, for 1107 of the 1528 pixels. So the Delaunay results above are for a mesh with few points in the background, and the comparison with RTU may be unfair to Delaunay.

*Test, rules written before its runs* (`IMAGE_MESH=snr`): chains of `distance` + `edge` and Matern + `edge` with `HilbertSNR`, 400 points, lens 1, two each. It helps if both chains reach 1.5 times the larger at the old mesh (0.25 for both). Prediction: some gain, 0.25 to 0.4. Whatever comes out, phase 4 uses `HilbertSNR`, as that is what people fit with, and its runs for the default do too. The jobs of phase 4 which are queued with the old mesh wait.

**1250 points, asked by the human** ("Dedo try 1250 points too that should be the default it is in pipelines"). `hilbert_pixels_from_pixel_scale` gives 1000 above 0.06" per pixel, 1250 between 0.04" and 0.06", and more for finer images. The pipelines also use more rays than I did: 4 x 4 where the source has an S/N above 3 and 2 x 2 elsewhere, and 28 x 28 pixels for RTU in the workspace. Everything above has 2 x 2 rays throughout, for every mesh, and 20 x 20 for RTU.

*So one set of runs is as in the pipelines* (`POINTS=1250 IMAGE_MESH=snr RAYS=adapt`; RTU with `POINTS=784 RAYS=adapt`): chains of `distance` + `edge`, Matern + `edge` and RTU on lens 1, two each. Judged against this RTU: *as good* at 0.7 of its mean, and *better than before* if the share of RTU rises from 0.40 (`distance`) and 0.34 (Matern). Prediction: 0.4 to 0.7 for both. The time of a gradient is reported next to it.

**First chains, 2026-12-29 afternoon** (`distance` + `edge`, lens 1, one chain each so far, against 0.25 / 0.25 before): with 4 x 4 rays everywhere 0.43, and with `HilbertSNR` at 400 points and 2 x 2 rays 0.40. Both are above the 0.375 which counts as help, if the second chains agree. RTU at 2 x 2 rays has 0.62.

**Real lens, step 2** (`real2.py`), COSMOS-Web ring: RTU with the mass centre free gives the same log posterior (5447.7) from three starts, and a chi squared of 712 for 2010 pixels. That is far below the number of pixels, so its noise map is probably too large or correlated between pixels. It is the same for every arm.

**`HilbertSNR` at 400 points and 2 x 2 rays, lens 1, complete.** `distance` + `edge` 0.40 / 0.35 (mean 0.37, 60 % of RTU's 0.62), Matern + `edge` 0.36 / 0.34 (mean 0.35, 56 %). Against 0.25 / 0.25 and 0.17 / 0.25 with the old mesh. By the rule (both chains at 0.375 or more) neither counts as help: `distance` passes with one chain of two, Matern with none. All four are above every chain of their arm at the old mesh, so there is probably a gain of about 1.5 times, smaller than the first chain alone suggested. The prediction was 0.25 to 0.4.

*Bookkeeping:* `sched.py` emptied its own queue when its time ran out at 15:27; the list was rebuilt from the earlier commands and no result was lost. The first chain at 1250 points stood at 45 of 100 draws after about 70 minutes, with one other job next to it.

**Settings of the pipelines, first chain** (1250 points, `HilbertSNR`, 4 x 4 rays where S/N is above 3): `distance` + `edge` 0.41 on lens 1, against 0.40 / 0.35 at 400 points and 2 x 2 rays, and 0.43 with the old mesh and 4 x 4 rays. So the gains of the mesh and of the rays do not add up, from one chain. RTU with the same rays is not run yet, and the share needs it.

**COSMOS-Web ring.** RTU, chain 0: 0.74. The Delaunay chains failed at the start: `Hilbert` wants a circular mask, and a neighbouring galaxy is masked out here. The points are now placed in the full circle with no signal in the hole (9 of 400 fall in it), and the data which is fitted is the same as for RTU. The default is added as an arm, since the rule compares with it.

**More chains, 2026-12-29 evening.** Matern + `edge` with the settings of the pipelines (1250 points), lens 1, chain 0: 0.24, against 0.36 / 0.34 with `HilbertSNR` at 400 points and 2 x 2 rays. `distance` + `edge` had 0.41. COSMOS-Web ring, RTU: 0.74 / 0.86, mean 0.80, the two chains agree within 0.4 on every parameter, so *as good as RTU* needs 0.56 there. The Delaunay chains on the ring now start and run. RTU with the settings of the pipelines is moved to the front, since the shares at 1250 points wait for it.

**RTU with the settings of the pipelines** (28 x 28, same rays), lens 1, chain 0: 0.58, against 0.61 / 0.63 at 20 x 20 and 2 x 2 rays. So RTU gains nothing from more rays, as predicted. From one chain each, `distance` + `edge` is at 0.405 / 0.581 = 70 % of RTU (0.697, on the limit) and Matern + `edge` at 41 %. The second chains of `distance` and RTU decide, and go first.

**COSMOS-Web ring at 400 points and 2 x 2 rays, not complete:** `distance` + `edge` 0.28 after 45 of 50 draws, Matern + `edge` 0.40 after 20, default 0.12 after 20. RTU 0.80, so 0.56 is needed.

*Change of the plan for the ring, before its runs:* the second chains at 400 points are dropped, and the ring is run with the settings of the pipelines instead: RTU 28 x 28 and `distance` + `edge` two chains, Matern + `edge` one. Same rule, 0.7 of the mean of RTU at these settings. Prediction: `distance` 0.35 to 0.5 of RTU, Matern the same, so neither passes.

**Second chains with the settings of the pipelines, lens 1.** RTU 0.58 / 0.76, mean 0.67, so 0.47 is needed. `distance` + `edge` 0.41 / 0.52, the second after 35 of its 50 draws: mean 0.46, 69 % of RTU, again on the limit. The two RTU chains differ by 30 %, much more than the distance to the limit, so two chains cannot decide this.

*Written before their runs:* chains 2 and 3 for both arms. The rule stays (0.7 of the mean of RTU), now with the mean of four chains each, and all four count. If the share is between 0.6 and 0.8, the report says that it is on the limit, not passed or failed. Prediction: 0.6 to 0.8.

**COSMOS-Web ring at 400 points and 2 x 2 rays, complete, one chain each:** `distance` + `edge` 0.27, Matern + `edge` 0.27, default 0.14, RTU 0.80 (two). So 33 %, 34 % and 17 % of RTU; far from the 0.56 needed. The value for Matern after 20 draws (0.40) did not hold.

**Lens 1 at the settings of the pipelines, 2026-12-30 00:55 UTC.** RTU 28x28, four complete chains: 0.581, 0.763, 0.682, 0.494, mean 0.630.
`distance`+`edge` with 1250 points, two complete chains: 0.405, 0.358, mean 0.382, **61% of RTU** so far. The 0.518 noted for its second chain
was after 35 of 50 draws and did not hold: partial scores are not to be quoted again. Chains 2 and 3 are still running (chain 2 was killed for lack
of memory beside chain 3 and goes on from its state; the scheduler now runs one 1250-point job at a time). The rule for four chains is unchanged.

**Results 2026-12-30 03:00 UTC.** Lens 1 at the settings of the pipelines: `distance`+`edge` 0.405, 0.358, 0.340 (three complete chains, mean 0.368, 58% of RTU's 0.630); the fourth runs.
Lens 2 (`HilbertSNR`, 400 points, 2x2 rays; RTU 20x20, 0.537 from four chains): `distance`+`edge` 0.366, 0.434, mean 0.400, **75%, above the 0.7**; Matern+`edge` 0.284, 0.353, mean 0.318, 59%.

**What holds Delaunay back: order of the energy error** (`order.py`, rule before the run). From 12 draws of a finished chain on lens 1, trajectories of length 2.4 in steps of
0.3, 0.15 and 0.075, own metric, same momenta. Per halving the error along the path falls 4 times on a smooth likelihood, and less if it comes from kinks or ripple finer than the step.
Arms: `distance`+`edge` and Matern+`edge` (both `HilbertSNR` 400, 2x2), `KNearestNeighbor`+Matern (old mesh) and RTU (2x2).
- Both falls above 3: the likelihood is smooth at the scale of the steps, its curvature changes too much, and smoother weights would not help. Do not write them.
- A fall below 2.5 for Delaunay with RTU above 3: roughness holds it back, and smoother (C1) natural-neighbour weights are worth writing as trial code.
- Prediction: RTU 3.5 to 4, `KNearestNeighbor` about 3.5, both Delaunay arms 2 to 3.

**Result of the order test (03:26 UTC).** Median error along the path at steps 0.3 / 0.15 / 0.075, and the fall per halving:

| Arm (lens 1) | 0.3 | 0.15 | 0.075 | falls |
|---|---|---|---|---|
| RTU | 0.042 | 0.017 | 0.009 | 2.5, 1.8 |
| `KNearestNeighbor`+Matern | 0.059 | 0.033 | 0.019 | 1.8, 1.7 |
| Matern+`edge` | 0.092 | 0.050 | 0.026 | 1.8, 1.9 |
| `distance`+`edge` | 0.115 | 0.050 | 0.020 | 2.3, 2.5 |

Neither rule applies: I predicted 3.5 to 4 for RTU, and no arm reaches 3. The error of **every** arm falls about 2 times per halving, as from kinks (steps in the gradient), and it is 2 to 3 times larger for Delaunay than for RTU.

**Which kinks: the shared ones or the interpolation?** (`order.py` with `KINK=`, rule before the runs.) For `distance`+`edge` (`HilbertSNR` 400) and RTU, one at a time and all three together:
`max`, the largest-pixel normalisation of the signals becomes a 20-norm; `free`, the solver may go negative; `reloc`, no relocation to the border.
- A switch matters if it at least halves the error at step 0.075. If one does for Delaunay, a smooth form of it is the next variant.
- If all three together leave more than half of the error of Delaunay, its own interpolation or regularization causes the rest, and C1 weights are the next thing to write.
- Prediction: `free` does nothing (the value of a constrained minimum has a continuous slope), `max` and `reloc` take away up to a third each, and more than half of Delaunay's error stays.

**Lens 1 at the settings of the pipelines, verdict (04:20 UTC).** `distance`+`edge`, 1250 points: 0.405, 0.358, 0.340, 0.404, mean 0.377. RTU 28x28: mean 0.630. **59.8%: below the 0.7, and just below the band 0.6 to 0.8 called "on the limit".** It fails there. My prediction (0.6 to 0.8) was slightly too high.

**Shared kinks, first runs (04:40 UTC).** Error at steps 0.3 / 0.15 / 0.075:

| Switched off | `distance`+`edge` | RTU |
|---|---|---|
| nothing | 0.115 / 0.050 / 0.020 | 0.042 / 0.017 / 0.009 |
| `reloc` | 0.116 / 0.050 / 0.020 | 0.054 / 0.014 / 0.008 |
| `free` | running | 0.053 / 0.020 / 0.007 |
| `max` | 0.80 / 0.16 / 0.066, not a fair test | 0.067 / 0.027 / 0.008 |
| all three | 0.96 / 0.24 / 0.062, not a fair test | 0.055 / 0.028 / 0.011 |

No switch halves the error of RTU, and relocation does nothing for Delaunay. The `max` runs of Delaunay are not fair: with the soft S/N map about 42 pixels tie near the largest, so the 20-norm divided its signals by a further 1.20 (RTU 1.05), which moves the posterior away from the draws. Repeated with that constant ratio divided out (`KNORM`).

**Weights without a kink at the mesh points** (`VARIANT='{"power":p}'`, trial code, rule before the runs). The Sibson weights are cones at the mesh points, so the slope jumps when a ray crosses one (0.67 to 2.28 in a test). The weights to the power p > 1, divided by their sum, have no slope there; the price is that a sloping plane is no longer reproduced exactly.
Two chains each on lens 1 with `distance`+`edge`, `HilbertSNR` 400, 2x2 rays (that arm: 0.395, 0.352, mean 0.374; RTU at 2x2: 0.62) for p = 1.5 and 2.
- *The kinks at mesh points matter* if the mean is at least 1.25 times 0.374 (0.47). Then a C1 form that keeps sloping planes exact is worth writing, and source error and jumps are checked first.
- Between 0.34 and 0.47: they are not what holds Delaunay back. Below 0.34: worse.
- Prediction: 0.40 to 0.45, some gain and not enough.

**Shared kinks, complete (05:50 UTC).** `distance`+`edge` at steps 0.3 / 0.15 / 0.075: nothing off 0.115 / 0.050 / 0.020; `free` 0.080 / 0.041 / 0.013; `max` with the ratio divided out 0.094 / 0.036 / 0.013; `reloc` no change.
RTU: `max` with the ratio divided out 0.045 / 0.018 / 0.008. By the rule none of them matters (none halves the error), though for Delaunay the largest-pixel normalisation and the positive-only solver each take away a third at the smallest step. The three together were not repeated with the ratio divided out.

**Weights to a power: worse.** p = 2: 0.233, 0.206, mean 0.219 against 0.374. p = 1.5: 0.283 (first chain; the second runs). By the rule the kinks at the mesh points alone do not hold Delaunay back.
Likely reason: these weights are wrong by an amount proportional to the slope of the source, where the usual ones are exact on a plane, so more ripple appears than the kinks gave.

**Smooth and exact on a plane** (`VARIANT='{"nodal":2}'`, trial code, rule before the runs). Each mesh point carries a slope too, from a least-squares fit over all mesh points with smooth weights (about 6 neighbours count),
and the planes are blended with the natural-neighbour weights to the power 2. Checked: exact on a plane to 5e-13, gradient against differences to 4e-4, full matrix without the sparse operator equal to the sparse one for the usual weights.
First form failed: a scale from the nearest points collapses where mesh points of two images nearly coincide (1e-4 against 0.017), with entries of +-12. With a scale from a fixed effective number of neighbours the entries are -0.06 to 1.15.
With Matern, as that has no split crosses, so only the interpolation of the image changes. Two chains on lens 1, `HilbertSNR` 400, 2x2 (Matern+`edge` there: 0.357, 0.335, mean 0.346; `KNearestNeighbor`+Matern 0.515).
- *The interpolation holds Delaunay back* if the mean is at least 0.43 (1.25 times). It is then worth going on with only if its source error is within 10 % of that of Matern+`edge`.
- Below that: neither kinks nor exactness of the interpolation is the reason. Stop work on the weights.
- Prediction: 0.40 to 0.50, and a likelihood at its best model within 20 of Matern+`edge`.

**Interpolation trials closed (06:20 UTC).** `nodal` with Matern: 0.075, 0.202, mean 0.139 against 0.346, and a likelihood about 180 below that of Matern+`edge` at its own best, where I predicted within 20. p = 1.5: 0.283, 0.261, mean 0.272 against 0.374.
By the rule the work on the weights stops. This shows that these smoother weights do not help, not that no interpolation could: `nodal` also fits much worse, so it is a poor interpolant as well as a smooth one.
What has helped so far is averaging (more rays per pixel, or ten neighbours); what made it worse is weights which follow the mesh points more closely.

**Lens parameters from the complete chains** (`lenspar.py`; difference from RTU in units of the combined sd, the largest of the five parameters of mass and shear):

| Lens | `distance`+`edge` | Matern+`edge` | default |
|---|---|---|---|
| 1, settings of the pipelines (4 chains, 1 chain) | 0.2 | 0.2 | - |
| 2, 400 points (2, 2) | 0.3 | 0.3 | - |
| 4, COSMOS-Web ring, 400 points (1 each) | 1.3 | 1.0 | 2.4 |

On lens 1 the sd of `distance`+`edge` is 0.75 to 0.9 of RTU's (0.7 for gamma_2). On the ring the default is 2.4 sd away in the Einstein radius and 2.2 in `ell_comps_0`; one chain each, so to be repeated at the settings of the pipelines.

**The full matrix is faster here than the sparse operator (06:45 UTC).** Same likelihood to 7 decimals (three models on the ring, one on lens 1). JAX on this CPU, `distance`+`edge`, 1250 points and the rays of the pipelines, lens 1 (1528 pixels):
gradient 3.3 s against 8.8 s, peak memory 2.9 GB against 7.1. On the ring (2010 pixels) 3.8 s and 3.4 GB, where the sparse one was killed twice. Both were timed beside another run. It says nothing about larger masks or the A100.
All Delaunay runs left in the queue now use it (`DENSE=1`).

**The ring at the settings of the pipelines.** Added to the plan before any of its Delaunay runs has given a draw: two chains each of Matern+`edge` and of the default, beside those of RTU and `distance`+`edge`. Rule for the scores as before (0.7 of RTU).
Lens parameters: *the default disagrees* if its Einstein radius or an `ell_comps` is more than 2 combined sd from RTU's with both chains together, while the jump-free arms are within 1.5. Prediction: the 2.4 sd shrink to between 1 and 2 with 1250 points, so no clear disagreement.

**The ring at the settings of the pipelines: the starts were poor.** Finished chains: RTU 0.548, `distance`+`edge` 0.426, Matern+`edge` 0.276. But the climb of `distance`+`edge` stopped at 5424.2 and its chain then went to 5428.7, still moving during the kept draws; the default stopped at 5393.8 and its chain rose to 5411. So these two chains were not at their best model, and `distance`+`edge` lies 2.4 to 3.9 sd from RTU in both `ell_comps` and both shears (one chain; Matern+`edge` within 1.1).
Test (`climb.py`), written before any result: L-BFGS of every arm from RTU's best model, from Matern's and from the highest point of the chains. *A local optimum* if the best climb of `distance`+`edge` (or the default) ends within 1.5 sd of RTU's `ell_comps` and shears; *a real preference* if the best climb stays more than 2 sd away and is at least 2 above the best one that ends near RTU. Any arm whose best climb is more than 2 above the start of its chain has its chains run again from there, and the old ones do not count, RTU included. Prediction: a local optimum for both.

**Climbs on the ring: a local optimum, for both.** Posterior reached from each start (distance of `ell_comps_0` from RTU's, in RTU's sd):

| Arm | from RTU's best | from Matern's best | from the high point of `distance`'s chain |
|---|---|---|---|
| RTU | 5433.0 (its own climb) | 5433.0 (+0.1) | 5433.0 (+0.1) |
| Matern+`edge` | 5463.6 (+0.5) | 5463.7 (its own) | 5436.1 (-4.4) |
| `distance`+`edge` | 5420.1 (-4.0, stopped by the limit) | **5447.6** (+0.5, limit) | 5429.6 (-5.1) |
| default | **5445.9** (+0.4) | 5445.8 (+0.3) | 5426.8 (-4.3) |

The best climb of every arm lies within 1.3 sd of RTU in all five lens parameters. There is a second, lower peak near `ell_comps_0` 4 to 5 sd away, 16 to 28 below the best, where all three Delaunay arms get stuck and RTU does not. So the disagreement of `distance`+`edge` was a poor start. By the rule its chains and the default's run again from the best climb; RTU's and Matern's stand.
RTU on the ring: 0.548, 0.589, mean 0.568. Lens 1, Matern+`edge` second chain 0.398, mean 0.318 = 50% of RTU: fails.
The 2.4 sd of the default at 400 points may have the same cause: two climbs at 400 points added.
Added, rule first: four random starts each on the ring at these settings (`dopt.py`), counted as good within 1 of the best posterior known for that arm. *As good as RTU* = at most one start fewer. Prediction: RTU 3 or 4, the Delaunay arms 0 to 2.

**Optimiser on lens 2, all 12 random starts** (`HilbertSNR`, 400 points, 2 x 2 rays; good = within 1 of the best): RTU 10, `distance`+`edge` 5, Matern+`edge` 5, default 3. None is as good as RTU; removing the jumps gives 5 against 3.

**Ring at the settings of the pipelines, chains from the best climbs.** RTU 0.548/0.589 (mean 0.568); default 0.266/0.296 (0.281, 49%); Matern+`edge` 0.276/0.279 (0.277, 49%); `distance`+`edge` 0.261 (46%), second chain running. All fail 0.7, and on this lens removing the jumps gives nothing over the default. Lens parameters: all three within 0.9 sd of RTU, so *the default disagrees* is not met.
At 400 points the default climbs to 5438.4 from another start; its chain had started at 5420.2. So the 2.4 sd reported there was a poor start and is withdrawn.

**RTU without the sparse operator** on the ring, 28 x 28: gradient 2.5 s against 13.6 s, value identical (5442.357789). CPU, 2010 pixels.

**The queue was stopped by a time limit at 12:06** (only starts without a result were lost). From here all runs are at 1250 points (RTU 28 x 28), adaptive rays and `HilbertSNR`. Dropped, because these settings replace them: the SUB=4 chains and the 400-point chains of lens 3.
Rules, before any of these results:
- Jumps (lens 1, two models x three lines; ring, three lines): *no jumps* = largest below 1e-4. Prediction: Matern+`edge` yes; `distance`+`edge` no, about 0.01 as at 400 points; default far above 1.
- Source error on lens 1: *not worse* = within 10% of the default. Prediction: all within 10%.
- Random starts on the ring: rule above (at most one fewer than RTU).
- Chains on lenses 2 and 3 (RTU, `distance`+`edge`, Matern+`edge`), and the default on lens 1: 0.7 of RTU. Prediction: 40 to 65% everywhere, so the 75% of lens 2 does not hold up.

**Results at 1250 points (batch to 14:03).**
- *Random starts on the ring* (within 1 of the best known): RTU 3 of 4, `distance`+`edge` 1, Matern+`edge` 1, default 1. None as good as RTU, as predicted. The good start (1) is the same for all; Matern's start 3 ended in the false peak (5444.2, `ell_comps_0` -0.52).
- *Chains on the ring*: `distance`+`edge` 0.261/0.335, mean 0.298 = 52% of RTU. Fails, like Matern+`edge` (49%) and the default (49%).
- *Source error on lens 1*: Matern+`edge` 0.0580, `distance`+`edge` 0.0652, RTU 0.0653, default 0.0681. *Not worse*: met by all; Matern is 15% better than the default.
- *Jumps of `distance`+`edge` on lens 1* (six lines, largest per line): 0.11, 2e-5, 2e-5, 0.038, 0.038, 2e-5. Three lines have one jump each, so *no jumps* is not met, and it is up to ten times larger than predicted (0.01). Matern and the default are running.

**Jumps at 1250 points, more arms** (largest per line). Matern+`edge` on lens 1: 0.069, 2e-5, 2e-5, 0.021, 2e-5, 2e-5, so *no jumps* is not met and my prediction was wrong; ring: 2e-5 on the one line done. `distance`+`edge` on the ring: 2e-5 on all three. Default on lens 1, one line: 0.17 (58 above 1e-4 of the 60 tested), prediction "far above 1" wrong on this line.
*Cause* (`spot.py`): both arms jump at the same places, so it is the mesh. At t=-0.009137 of model 1, line 0, source pixel 1235 crosses the edge between two of the fixed edge points and becomes part of the hull. Rays outside the hull are put on the nearest hull edge: before, between two pixels held at zero; after, with weight up to 0.9 on pixel 1235. With 1250 points more of them lie near the edge than with 400.
Test, before the result: the ring at 1.1 keeps every source pixel inside. Prediction: these lines then have no jump above 1e-4, for Matern and for `distance`. Also three more lines of the default, to see whether 0.17 is typical.

**Jumps at 1250 points, results (30 December).** Largest jump per line, limit 1e-4:
- Ring 1.1 + Matern: 2e-5 on both lines which had a jump: *none*, as predicted. Ring 1.1 + `distance`: 2e-5 on model 1 line 0, but 0.038 is left on
  model 1 line 1, so the prediction fails for `distance`.
- COSMOS-Web ring: Matern + `edge` 2e-5 on all three lines, the default 0.040 on line 0.
- Default on lens 1: 0.26 (model 0 line 0), 0.17 (model 1 line 0), 0.069 (model 1 line 1), with 11 to 58 jumps above 1e-4 per line. So the settings of the
  pipelines do make the default much smoother than the 2.8 to 24 of the 400-point tests, on every line repeated so far.

**Second cause of leftover jumps** (`spotreg.py`, `spotreg2.py`; model 1 line 1). The interpolation does not change there. The signal of source pixel 489, in a bright
part of the source, goes from 0.52 to 0 as the last ray leaves it, its regularization weight goes from 263 to 1232 and its entry in the matrix from 1.9e5 to 4.1e6.
`smooth_counts` does fade the signal of such a pixel, but the signal is then raised to `signal_scale`, which is 0.09 in the best model of lens 1: S^0.09
falls off a cliff at S = 0. The kernel regularization does not show it: a pixel which no ray sees has no effect on the evidence of a Gaussian
process, whatever its weight.

**Trial: `signal: image`** (in `variants.py`). The signal of a mesh point is the adapt image at its own place in the image plane, so it does not depend on the lens
model. It correlates at 0.975 with the usual signal at the best model of lens 1. Rules, written before the runs, all at the settings of the pipelines with ring 1.1 +
`distance` + `edge`:
- Jumps: *none* (below 1e-4) on model 1 lines 0 and 1 and model 0 line 0. Predicted: none on all three.
- Sampling on lens 1: *as good as RTU* if the mean score of two chains is at least 0.7 of RTU's 0.630, which is 0.441. *Better than without it* if the mean is
  above 0.377 by more than the spread of the four chains there (0.340 to 0.405), so above 0.41. Predicted: 0.35 to 0.41, no clear gain, because removing jumps
  has not improved sampling so far. If it passes either rule, two more chains, and lens 2.

**Default on lens 1 at the settings of the pipelines**: scores 0.332 and 0.227, mean 0.280 = 44% of RTU, inside the predicted 40 to 65%. `distance` + `edge` has 60%,
Matern + `edge` 50%.

**Trial `signal: image`, jumps**: ring 1.1 + `distance` + `edge` + fixed signals has no jump above 2e-5 on model 1 lines 0 and 1 and model 0 line 0: *none*, as predicted. Both
climbs, from the best points of `distance` + `edge` and of the default, reach the same peak, 1944.9 (`distance` + `edge`: 1942.0). Its two sampling runs are still to come:
the first try stopped at once because my script did not know this arm.

**Lens 2 at the settings of the pipelines so far**: RTU 0.741 and 0.715, mean 0.728. `distance` + `edge` 0.704 in its first of two runs.

**Trial `signal: image`, sampling on lens 1**: 0.750 and 0.513, mean 0.631 = 100% of RTU's 0.630. It passes both rules, and my prediction (0.35 to 0.41) was wrong. The two chains agree to
0.2 sd. `distance` + `edge` without the two changes: 0.340 to 0.405.

**Lens 2 at the settings of the pipelines**: `distance` + `edge` 0.704 and 0.452, mean 0.578 = 79% of RTU's 0.728: passes. Matern + `edge` 0.240 in its first run.

**Next runs, rules written before them.** Called *fixed* here: ring 1.1 + `distance` + `edge` + `signal: image`.
1. *Fixed*, lens 1, two more chains. As good as RTU if the mean of all four is at least 0.441. Predicted: 0.5 to 0.7.
2. Which change matters: `distance` + `edge` + `signal: image` without the ring, lens 1, two chains. The ring is not needed if the mean is at least 0.441. Predicted: not needed,
   because the ring alone did nothing at 400 points (0.250 against 0.249).
3. *Fixed* on lens 2 and on the COSMOS-Web ring, two chains each. As good as RTU: at least 0.510 on lens 2 and 0.398 on the COSMOS-Web ring. Predicted: passes on lens 2; not sure on the
   COSMOS-Web ring, where 0.35 to 0.5.
4. Source error of *fixed* on lens 1. *Not worse*: at most 10% above the default's 0.0681. Predicted: met, near the 0.0652 of `distance` + `edge`.
5. If it passes on lens 1 and on one more lens: random optimiser starts on lens 2 (12) and the COSMOS-Web ring (4), against RTU's 10 of 12 and 3 of 4.

**Results to 23:29 UTC, 30 December**, against the rules above. *Fixed* is ring 1.1 + `distance` + `edge` + `signal: image`.
- Rule 1, *fixed* on lens 1: third chain 0.538. The three finished: 0.750, 0.513, 0.538, mean 0.600 = 95% of RTU. The fourth is still to run.
- Rule 2, without the ring: first chain 0.407, below the 0.441 which the mean of two needs. The second is running. My prediction that the ring is not needed is in doubt.
- Rule 4, source error of *fixed* on lens 1: 0.0666, against 0.0681 for the default, 0.0652 for `distance` + `edge` and 0.0580 for Matern + `edge`: *not worse*, as predicted.
- *Fixed*, best log posteriors: lens 2 902.7 (`distance` + `edge` 903.5), COSMOS-Web ring 5454.9 (`distance` + `edge` 5447.6 in its chains). Both starts reach the same peak on
  each lens. The sampling runs on both have begun but are not finished.
- Lens 3, `distance` + `edge`: first chain 0.568. There is no RTU value to compare it with: RTU on lens 3 ran out of memory five times. It is at the end of the queue, to run alone.

**Results to 01:13 UTC, 31 December**, *fixed* = ring 1.1 + `distance` + `edge` + `signal: image`, pipeline settings:

| Lens | *Fixed*, scores | mean | share of RTU | `distance` + `edge` | rule |
|---|---|---:|---:|---:|---|
| 1 | 0.750, 0.513, 0.538, 0.578 | 0.595 | 94% | 60% | passes (0.441), inside the predicted 0.5 to 0.7 |
| 2 | 0.546, 0.484 | 0.515 | 71% | 79% | only just passes (0.510); no better than without the two changes |
| COSMOS-Web ring | 0.544, 0.499 | 0.522 | 92% | 52% | passes (0.398), a little above the predicted 0.35 to 0.5 |

- Lens parameters agree with RTU's to within 0.4 of the combined sd on all three lenses.
- Rule 2, without the ring, lens 1: 0.407 and 0.539, mean 0.473 = 75% of RTU: passes 0.441, so by the rule the ring is not needed. The margin is small, and *fixed* has 0.595.
- Matern + `edge`, lens 2: 0.240 and 0.291, mean 0.265 = 36% of RTU: fails.
- Lens 3: two of its runs together ran out of memory again. From now on one at a time.

**Next runs, rules written before them.** *Signal only* = `distance` + `edge` + `signal: image`, no ring.
1. *Signal only* on the COSMOS-Web ring, two chains. The ring is not needed there if the mean is at least 0.398. Predicted: 0.40 to 0.55.
2. *Signal only*, jumps on lens 1, the same three lines. Limit 1e-4. Predicted: one jump is left on model 1 line 0, where a source pixel crosses the hull.
3. *Fixed*, random optimiser starts: 4 on the COSMOS-Web ring against RTU's 3 of 4; 12 on lens 2. RTU's 10 of 12 on lens 2 was at the old settings, so RTU is repeated there at the
   settings of the pipelines. *As good as RTU* if it reaches its best score (within 1) from at least 0.7 times as many starts as RTU. Predicted: fails, 1 or 2 of 4 and 5 to 7 of 12, because the wrong
   solutions are probably not caused by the signals.
4. The default (`triangles`, `vertex`) + `signal: image`, lens 1, two chains. As good as RTU at 0.441. Predicted: fails, 0.3 to 0.4, because its jumps stay.

**Results to 03:17 UTC, 31 December.**
- Rule 1, *signal only* on the COSMOS-Web ring: 0.492 and 0.491, mean 0.492 = 87% of RTU: passes 0.398, as predicted. *Fixed* has 0.522 there.
- Rule 2, *signal only*, jumps on lens 1: 0.28 (model 1 line 0), 2e-5 (model 1 line 1), 0.68 (model 0 line 0). One jump per bad line. More left than the one predicted, and larger than the
  0.11 of `distance` + `edge`. So the ring is not needed for sampling, but without it the jump limit of 1e-4 is not met.
- Rule 3, *fixed*, random starts on the COSMOS-Web ring: 1 of 4 (4939, 5454.9, 5364, 4263) against RTU's 3 of 4: fails, as predicted. Lens 2 so far: *fixed* 2 of 6, RTU 8 of 9 at the
  same settings. The failed starts end at quite different lens models, 130 to 1300 below the best in log posterior; five of the seven (both lenses) had used up the 200 calls or stopped in the line search.
- One gradient fit from a random start took RTU 110 to 360 s and *fixed* 330 to 1190 s, with other runs beside them, so rough.

**Next, rules written before the runs.**
1. Hand-over: go up with *fixed* from RTU's best model, on lenses 1, 2 and the COSMOS-Web ring. RTU's successful random starts all end at that model, so if this reaches the best score of
   *fixed* (within 1), a search which starts with RTU and ends with Delaunay succeeds as often as RTU. Predicted: reaches it on all three, in fewer than 80 calls.
2. *Signal only*, source error on lens 1: *not worse* if at most 0.0749 (10% above the default's 0.0681). Predicted: near 0.066.
3. *Signal only*, lens 2, two chains: as good as RTU at 0.510. Predicted: 0.45 to 0.6, not sure.

**Results to 05:11 UTC, 31 December.**
- Hand-over from RTU's best model to *fixed*: lens 1 1944.9 in 56 calls, lens 2 902.8 in 68, COSMOS-Web ring 5454.5 in 49 (its best is 5454.9). Reaches the best score of *fixed* on
  all three in fewer than 80 calls: passes, as predicted.
- *Fixed*, random starts, lens 2: 5 of 12. RTU at the same settings: 11 of 12. Fails (8 needed), as predicted.
- *Signal only*, source error on lens 1: 0.0669: *not worse* (limit 0.0749), as predicted.
- *Signal only*, lens 2: 0.491 and 0.549, mean 0.520 = 71% of RTU: only just passes 0.510. So it passes on all three lenses: 75%, 71% and 87%.
- The default + `signal: image`, lens 1: 0.101 and 0.206 so far, with 10 and 30 of 50 draws kept. Not finished, but far below the 0.441 it needs. If it stays so, `distance` + `edge` is needed as well.

**Next.** Lens 3 (HST resolution), one run at a time: RTU, two chains, alone on the machine; *signal only* and `distance` + `edge`, two chains each. *As good as RTU* at 0.7 of RTU's mean.
Predicted: *signal only* passes. The Matern runs on lens 3 are dropped, because Matern + `edge` failed on the other three lenses. CPU times of all arms on lenses 1 and 4 with nothing else running:
*not much slower* if a gradient takes at most 1.5 times the default's. Predicted: met, close to 1.

**CPU times, nothing else running** (31 December, 1250 points, pipeline settings, no sparse operator; median of 7, seconds, value / gradient):

| | Lens 1 | COSMOS-Web ring |
|---|---:|---:|
| RTU | 0.31 / 0.77 | 0.51 / 1.23 |
| Default | 0.88 / 1.86 | 1.05 / 2.19 |
| `distance` + `edge` | 0.94 / 2.14 | 1.15 / 3.14 |
| *Signal only* | 0.96 / 2.40 | 1.21 / 2.91 |
| *Fixed* | 0.92 / 2.38 | 1.23 / 2.88 |

A gradient of *signal only* takes 1.29 and 1.33 times the default's: *not much slower* (limit 1.5), but not close to 1 as predicted. It takes 3.1 and 2.4 times RTU's.
Lens 3: RTU runs when it is alone on the machine; 35 of 50 draws kept at 06:54 UTC, not finished.

**Results to 08:48 UTC, 31 December.**
- Lens 3, first of two chains each: RTU 0.896, *signal only* 0.758 = 85%, `distance` + `edge` 0.568 = 63%. The second of each is still to run.
- The default + `signal: image`, lens 1: 0.119 and 0.204, mean 0.162 = 26% of RTU: fails, as predicted, and below the default's own 0.280. So fixed signals only help together with `distance` + `edge`.

**Results to 10:41 UTC, 31 December.** Lens 3, *signal only*: 0.758 and 0.645, mean 0.702 = 78% of RTU's first chain, 0.896: passes 0.627, as predicted. Its lens parameters are within 0.4 of
the combined sd of RTU's. `distance` + `edge` is at 45 of 50 draws in its second chain. Left: that chain, RTU's second chain, and the source error on lens 3 of `distance` + `edge`, *signal only* and RTU
(*not worse*: *signal only* at most 10% above `distance` + `edge`; predicted: met).

**Asked by the human, 31 December**: "we often use source lp 1 with mge source and mge lens light for inituialziationn would doing that to delaunay" work? The hand-over from RTU
did. Test, rules written before it: an MGE source (plus MGE lens light on the COSMOS-Web ring, `real1.py`) with the same mass model, from 12 random starts; then Delaunay by L-BFGS from the mass of
the best MGE fit, the regularization at the middle of its priors, and the MGE's lensed source as adapt image, as a pipeline has it. For *signal only* and for the default, on lenses 1, 2 and the
COSMOS-Web ring. *Works* if it ends within 1 of what a climb from the best known model reaches with the same adapt image. Predicted: works for *signal only* on all three, in at most 100 calls; for the
default on two of three, because of its jumps. MGE from random starts: at least 8 of 12 reach its best score on lenses 1 and 2.
Also: source error on lens 3: *signal only* 0.0384, `distance` + `edge` 0.0372: *not worse* (3% above), as predicted.

**Starting Delaunay from an MGE fit, results (31 December)** (`mge.py`, `mgeclimb.py`). MGE source, random starts at its best score: 12 of 12 on lens 1 and on lens 2, each in seconds; COSMOS-Web ring
11 of 12 close together (`real1.py`, stopped at 250 calls). Delaunay by L-BFGS from the MGE's mass, log posterior reached and calls, against a climb from the best known model with the same (MGE) adapt image:

| | Lens 1 | Lens 2 | COSMOS-Web ring |
|---|---|---|---|
| *Signal only* | 1935.5 in 177 calls, 1935.3 | 886.7 in 130, 886.7 | 5438.3 in 61, 5438.4 |
| Default | 1921.3 in 88, 1921.1 | 875.2 in 97, 874.1 | 5438.2 in 131, 5438.0 |

*Works* for both on all three lenses: better than predicted for the default, but *signal only* took more than the predicted 100 calls on two of three. The MGE's mass was up to 0.05 off in an ellipticity component,
and Delaunay corrected it. It has to start at the MGE's best model: from random draws over a prior Delaunay gets stuck (5 of 12, 1 of 4), and the priors passed on after a fit are wide
(0.25 relative on `einstein_radius`, 0.2 on `ell_comps`). Not tested: an MGE start for sampling, several lens galaxies.
The scores are not comparable with earlier ones, which had a better adapt image.
RTU on lens 3 was stopped for this at 15 of 50 draws of its second chain, and goes on from there.

**Lens 3 finished (31 December, 13:23 UTC).** RTU 0.896 and 1.098, mean 0.997. So *signal only*, 0.702, is at 70.4% of RTU, not the 78% above, which rested on RTU's first chain alone: only just passes 0.698.
`distance` + `edge` 0.568 and 0.631, mean 0.600 = 60%. Source error: RTU 0.0402, *signal only* 0.0384, `distance` + `edge` 0.0372. Lens parameters within 0.3 of the combined sd of RTU's.

**Phase 4 as far as it goes here.** *Signal only* against RTU: 75%, 71%, 70%, 87% on lenses 1, 2, 3 and the COSMOS-Web ring: passes on all four, on lenses 2 and 3 with no margin. The queue is empty.
Left: A100 times and Nautilus evidence (RAL), several lens galaxies, SLACS J1430+4105, and the human's decision on a draft PR for the option in PyAutoArray.

**Draft PR (31 December)**: https://github.com/PyAutoLabs/PyAutoArray/pull/811. The trial `signal: image` is now `DelaunayNN(pixel_signals="image")`, off by default, with the same likelihood to 1e-9.
Correction: *signal only* agrees with RTU's lens parameters to within 0.4 of the combined sd on the simulated lenses, but 0.7 on the COSMOS-Web ring.
