# PyAutoLens today: what happens when a model predicts too many or too few images

Audited 2026-12-31 against PyAutoLens `origin/main` c87ca7e3f (exported with `git archive`; the local checkout differs from it only in `potential_correction`). "RAN" marks a number I produced; "READ" marks something I only read. Scripts are `t1.py` to `t13.py` in `/tmp/claude-0/s/718257186192/scratchpad/r4` (temporary; the short ones are quoted below). Sibling libraries came from `scratchpad/sib`.

Notation: N = observed images, n = finite model images, σ = position noise, d = distance to the nearest image of the other set, σ̄ = mean of the noise map, floor = `no_image_residual` = 1e4".

Test lens for every table unless stated: isothermal, Einstein radius 1.2", `ell_comps=(0,0.2)`, `gamma_1=0.05`, source (0.03", 0.06"). It has 4 images with μ = −7.9, 6.3, 9.3, −3.7. The mock solver was used to add or remove images, so only the pairing is tested.

## 1. What does each fit type do in cases (a) to (f)?

### Takeaway
Only the image-plane position fits react to the image count, and they disagree by orders of magnitude on an extra image. The default (`PairAllSolved`) charges about 0.9 in lnL for any extra image, bright or faint; `PairRepeat` charges ½(d/σ̄)², which is hundreds to tens of thousands; Hungarian charges nothing. All of them charge ½(d/σ)² for a missing image. Source-plane, flux and time-delay fits never look at model images at all.

### Cited Findings

**Change in log likelihood relative to a perfect 4/4 match (RAN, `t1.py`; source-plane rows `t12.py`; flux and delay rows `t4.py`).** Two numbers are σ = 0.05" / σ = 0.005".

| Fit | (a) extra bright image, μ=2.1, d=1.43" | (b) extra faint image, abs μ=0.02, d=1.10" | (c) one fewer model image, d=1.84" | (d) no model image | (e) one spurious observed image, d=1.08" | (f) two observed images 0.1" apart, one model image midway |
|---|---|---|---|---|---|---|
| `PairAll`, `PairAllSolved` (default) | −0.893 / −0.893 | −0.893 / −0.893 | −679 / −68,018 | −8e10 / −8e12 (floor) | −234 / −23,476 | −0.10 / −98.8 |
| `PairRepeat(Solved)`, `"magnification_filter"` (its default) | −412 / −41,169 | 0 / 0 | −680 / −68,019 | floor | −235 / −23,478 | −1.0 / −100 |
| `PairRepeat`, `"penalize"` | −412 / −41,169 | −244 / −24,415 | −680 / −68,019 | floor | −235 / −23,478 | −1.0 / −100 |
| `PairRepeat`, `"ignore"` | 0 | 0 | −680 / −68,019 | floor | −235 / −23,478 | −1.0 / −100 |
| `FitPositionsImagePair` (Hungarian) | 0 | 0 | −680 / −68,019 | floor | −235 / −23,478 | −1.0 / −100 |
| `FitPositionsSource` | 0 (never solved) | 0 | 0 | 0 | −148 (σ=0.05") | 0 (each image is traced back) |
| `FitPositionsSourceSolved` | 0 | 0 | 0 | 0 | −146 | 0 |
| `FitFluxes`, `FitFluxesSolved` | 0 | 0 | 0 | 0 | flux residual, using μ at the false position | 0 |
| `FitTimeDelays`, `FitTimeDelaysSolved` | 0 | 0 | 0 | 0 | delay residual; can shift every other residual | 0 |

- Row (e) compares 5 observed positions with 5 perfectly matched ones in the image-plane rows. For the source-plane rows it is the raw change from the 4-image fit (16.61 to −131.75; 7.87 to −138.16), which includes one more normalisation term. RAN `t12.py`.
- (a′) A real image missing from the data (3 observed, 4 predicted): `PairAll` −0.863; `PairRepeat` −680 / −68,019; Hungarian and `"ignore"` 0. RAN `t1.py`.
- An extra image just above the solver threshold (abs μ = 0.12, d = 1.08") costs `PairRepeat` −234 / −23,412. This is as much as a bright one at the same distance. RAN `t1.py`.
- The `Solved` image-plane versions gave the same values as the free-centre ones in all four cases compared. RAN `t12.py`.
- In a solved fit a spurious observed image also pulls the source centre: from (0.030, 0.060) to (0.024, 0.070) here. Re-solving there gave −208.3, against −220.9 with the centre fixed at the truth. RAN `t12.py`.

**Mechanism, by class**
- `PairAll`: lnL = Σ over observed images of ln[(1/n) Σ_j Gaussian]. The count enters only as −N ln n — [pair_all.py:235-270](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_all.py#L235-L270). Each observed image is a max-shifted log-sum-exp over the model images — [pair_all.py:148-187](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_all.py#L148-L187).
- `PairRepeat`: each observed image goes to its nearest model image, repeats allowed — [pair_repeat.py:109-143](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_repeat.py#L109-L143). A model image that is nearest to no observed image is "unmatched" — [pair_repeat.py:145-198](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_repeat.py#L145-L198). It adds (d/σ̄)² to χ² — [pair_repeat.py:200-240](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_repeat.py#L200-L240).
- Hungarian: assigns min(N, n) pairs. An unassigned observed image pays its distance to the nearest model image; an unassigned model image pays nothing — [pair.py:80-114](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair.py#L80-L114).
- Floor: `no_image_residual = 1.0e4` in all three — [pair.py:78](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair.py#L78), [pair_repeat.py:107](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_repeat.py#L107), [pair_all.py:67](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_all.py#L67).
- Source plane: `model_data` is the observed positions traced back — [separations.py:129-150](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/source/separations.py#L129-L150). No solver runs.
- Default class: `FitPositionsImagePairAllSolved` for both `AnalysisPoint` and `FitPointDataset` — [analysis.py:73-86](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/model/analysis.py#L73-L86), [dataset.py:30-40](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/dataset.py#L30-L40).

### Inferences
- For `PairAll`, the cost of an extra image is N ln((n+1)/n), whatever its brightness or position. With N = 4 it would take n of about 49 images to lose 10 in lnL.
- `PairAll` also rewards losing an image: +N ln(n/(n−1)), or +1.15 for 4 to 3. In case (f) at σ = 0.05" this almost cancels the residual (−0.10 net), so an observed pair closer than about 2σ is barely required to be two images.
- Row (a) against (a′) is the whole policy question. `PairRepeat` cannot tell "the model is wrong" from "the data missed an image"; `PairAll` barely notices either.

### Gaps
- No fit type uses a detection limit, an observed flux limit or the noise of the image to decide whether an unobserved model image should have been seen. I found none in the code.

## 2. How do fluxes and time delays behave when positions are not matched one to one?

### Takeaway
They are evaluated at the observed positions, so they are blind to the image count and to where the model images are. A model with 2, 3, 4 or 5 images scores the same.

### Cited Findings
- `FitPointDataset` passes `positions=dataset.positions` to both — [dataset.py:124-153](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/dataset.py#L124-L153). The `FitFluxes` docstring says so, and lists using the model positions as future work that needs care in pairing — [fluxes.py:52-59](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/fluxes.py#L52-L59).
- RAN `t4.py`: flux lnL −0.903 and delay lnL −0.903 (free), −3.334 and −1.371 (solved), identical for 5, 4, 3 and 2 model images. Position lnL went 10.18, 11.07, −668, −963 over the same models.
- The total is a plain sum of the three parts — [dataset.py:185-201](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/dataset.py#L185-L201).
- A spurious observed image does affect them. With a false image at (0.5", 2.0") where the model delay is −111 days, `FitTimeDelays` fell from −0.9 to −98,638 and every residual of a true image became −111 days, because the model's reference image changed. `FitTimeDelaysSolved` spread it out: −20,806, residuals −22.8 ×4 and +91.2. RAN `t4.py`.
- Cause: `FitTimeDelays` subtracts the data minimum and the model minimum separately, so the two references can be different images — [times_delays.py:118-132](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/times_delays.py#L118-L132).
- `FitTimeDelays` also puts all the noise of the reference image on the others. Moving the earliest datum by 1 day (σ = 0.5 day) gives χ² = 12 (residuals −1, 0, −1, −1) against 3 for the solved version. RAN `t4.py`.
- **Fluxes are dropped silently with the default classes.** `AnalysisPoint` defaults to a solved-centre fit, which needs `PointSolved`, together with `FitFluxes`, which needs a `flux` attribute. `FitFluxes` raises `PointExtractionException` ([fluxes.py:103-108](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/fluxes.py#L103-L108)), and `FitPointDataset` turns that into `flux = None` ([dataset.py:137-138](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/dataset.py#L137-L138)). RAN `t9.py`: a dataset with fluxes and `PointSolved` gave `fit.flux is None` and lnL 11.07 with no message; with `fit_flux_cls=al.FitFluxesSolved` the same model scored −499.7.

### Inferences
- A flux-ratio term cannot catch a model that lacks the image whose flux it is fitting. It uses μ at the observed position even when no model image is there.
- Dropping fluxes for a flux-less `Point` is documented behaviour. With the solved default it is easier to do by accident.

### Gaps
- Not tested: datasets where only some images have a flux or a delay. The arrays are one entry per position.

## 3. How do the solver's threshold and the fit's threshold interact, and how big are the jumps?

### Takeaway
Both thresholds are 0.1 by default, so `"magnification_filter"` does nothing on its own: the solver has already dropped every image the policy would exempt. When an image crosses abs μ = 0.1 the lnL jumps by about 0.9 for `PairAll` and by about 180 (σ = 0.05") or 18,000 (σ = 0.005") for `PairRepeat`.

### Cited Findings
- The solver keeps images with abs μ > `magnification_threshold` (0.1) — [shape_solver.py:477-523](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/solver/shape_solver.py#L477-L523), default at [shape_solver.py:69](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/solver/shape_solver.py#L69). The certified solver has the same default — [solver.py:266](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/solver/certified/solver.py#L266).
- The policy exempts abs μ < its own `magnification_threshold` (0.1) — [pair_repeat.py:105-106](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_repeat.py#L105-L106), applied at [pair_repeat.py:163-198](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_repeat.py#L163-L198).

**Crossing the threshold with the real solver** (cored isothermal, core radius moved by ±1e-4" about 0.16664", where the central image has abs μ = 0.1). RAN `t2.py`.

| Fit | σ = 0.05": 4 images, then 5 | σ = 0.005": 4 images, then 5 |
|---|---|---|
| `PairAll` | 7.93, then 7.02 | −284.1, then −287.3 |
| `PairRepeat` | 5.17, then −175.6 | −296.1, then −18,369 |
| Hungarian | 5.17, then 5.15 | −296.1, then −298.4 |
| `FitPositionsSource` | 13.54, then 13.52 | −272.6, then −274.5 |

(The small changes are the smooth effect of the core radius.)

- Lowering only the policy threshold does nothing. With policy 1e-3 and solver 0.1, a central image of abs μ = 0.072 was still free (lnL 6.80, same as default). It was charged only when the solver threshold was lowered too (−175.4). RAN `t2.py`.
- Raising the policy threshold does work: policy 1.0 with solver 0.1 and abs μ = 0.21 gave −1.86 instead of −178.2. RAN `t2.py`.
- JAX padding does not change the value. The triangle solver returns 20 rows under JAX ([array.py:13](https://github.com/PyAutoLabs/PyAutoArray/blob/main/autoarray/structures/triangles/array.py#L13)), the certified solver 40 here. NumPy and JAX agreed to all printed digits for both fits and both solvers. RAN `t10.py`; also `t5.py` for 4/4, 5/4, far-off and no-image models.
- NumPy fits also carry `inf` rows, because fits call `solve(..., remove_infinities=False)` — [abstract.py:152-158](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/abstract.py#L152-L158). `len(fit.model_data)` was 5 when 4 images were found and 3 when 2 were found (RAN `t6.py`, `t10.py`), so row counts are not image counts.
- `residual_threshold` (10 × precision) also removes candidates before the fit sees them — [shape_solver.py:525-571](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/solver/shape_solver.py#L525-L571).
- A coarse starting grid loses real images, which the fit then charges as missing. Recorded: 183 of 1499 random two-galaxy models lost an image with a 0.2" starting grid; 26 of 1043 with 0.05" — [point_source_finer_triangle_grid.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/autolens_profiling/point_source_finer_triangle_grid.md). READ.
- Under JAX the solver keeps at most 20 triangles per later step and drops the rest without warning; near a cusp this once lost a true image — [limitations.py](https://github.com/PyAutoLabs/autolens_workspace/blob/main/scripts/guides/point_solver/limitations.py) (limitation f). READ.

**Crossing a caustic** (source moved ±1e-5" across the fold, 4 images then 2; 4 observed). RAN `t6.py`.

| Fit | σ = 0.05" | σ = 0.005" |
|---|---|---|
| `PairAll` | −40.7, then −576.8 | −5,196, then −59,031 |
| `PairRepeat`, Hungarian | −44.0, then −582.3 | −5,208, then −59,046 |
| `FitPositionsSource` | −7.41, then −7.44 | −2,368, then −2,371 |

- After the jump the image-plane lnL *improved* as the source moved further outside (−576.8, −572.6, −536.0), so its slope there points away from the caustic. The source-plane lnL kept falling (−7.4, −9.1, −26.1). RAN `t6.py`.
- The project has seen the same cliff: a step of 580 where two images of magnification 17,600 merge — [adaptation_point_and_cluster_properties.md](https://github.com/PyAutoLabs/autolens_profiling/blob/main/wiki/research/adaptation_point_and_cluster_properties.md). READ.

### Inferences
- To express a detection limit today, use `PairRepeat` with a policy threshold above the solver's, or raise the solver's threshold. Raising the solver's is risky: a real observed image below it would be reported missing.
- The threshold is on model magnification only, not on flux.

### Gaps
- I did not measure how often a sampler meets these jumps in a real fit.

## 4. What do the gradients do under JAX?

### Takeaway
Forward-mode gradients are finite and match finite differences between image-count changes. They contain no information about gaining or losing an image. With no model image the gradient is zero in forward mode and NaN in reverse mode.

### Cited Findings
- RAN `t5.py`, 4 parameters, σ = 0.05". Forward and reverse agree for `PairRepeat` at 4/4, 5/4 and a far-off source, and for `PairAll` at 5/4. For example `PairAll` 5/4: autodiff 224, −44, −125, −106; finite differences 240, −55, −123, −114 (step 2e-3, solver precision 1e-3").
- **No model image** (grid that excludes them): lnL = −8.0e10 for both fits; forward gradient (0, 0, 0, 0); reverse gradient (NaN, NaN, 0, 0), the NaN being on the two lens parameters. RAN `t5.py`, both classes.
- The implicit rule evaluates the Jacobian of padded rows "at a real solved image"; its contract also says image-count events have no gradient, and that the tangent diverges near critical curves — [implicit_diff.py:18-43](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/solver/implicit_diff.py#L18-L43). READ.
- `AnalysisPoint.gradient_mode = "forward"`, and the docstring suggests `gradient_mode="reverse"` for very large models — [analysis.py:57-66](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/model/analysis.py#L57-L66). READ.
- `PairRepeat` states that its pairing and policy masks are piecewise constant, so only the selected pairing is differentiated — [pair_repeat.py:70-76](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_repeat.py#L70-L76). READ.
- An earlier bug, NaN forward gradients in `PairAll` from padded rows, was fixed in PyAutoLens#768 — [point-image-pair-all-forward-grad-nan.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/10/point-image-pair-all-forward-grad-nan.md). READ.
- The triangle solver makes the lnL a staircase: finite differences at small steps are zero while autodiff is not. Steps were 0.01 to 0.16 for one galaxy-scale cell and 93 to 120 for the cluster — [adaptation_point_and_cluster_properties.md](https://github.com/PyAutoLabs/autolens_profiling/blob/main/wiki/research/adaptation_point_and_cluster_properties.md). READ.
- Hungarian cannot run under JAX: `TracerArrayConversionError` when jitted. RAN `t8.py`. `AnalysisPoint` uses JAX by default, so it needs `use_jax=False`.

### Inferences
- The reverse-mode NaN probably comes from the padded-row rule having no real image to use as its anchor when every row is padding. I did not trace it to a line.
- A gradient search that starts in the no-image region cannot leave it: zero gradient on a flat floor.

### Gaps
- Not run: gradients of the certified solver near a flag.

## 5. Multi-source and cluster fits: is the penalty per source, and can one source dominate?

### Takeaway
The penalty is per source and simply summed, with no cap. One source with no images (floor), one missing image, or one flagged solve decides the whole likelihood.

### Cited Findings
- `FactorGraphModel` adds the factors' log likelihoods — [collection.py:693-729](https://github.com/PyAutoLabs/PyAutoFit/blob/main/autofit/graphical/declarative/collection.py#L693-L729). READ.
- RAN `t8.py`, two sources at z = 1 and 2, σ = 0.05":

| Model | Source 0 | Source 1 | Total |
|---|---|---|---|
| Truth | 11.07 | 11.07 | 22.14 |
| Source 1 moved 0.3" | 11.07 | −851.3 | −840.2 |
| Source 1 traced outside the solver grid | 11.07 | −8.0e10 | −8.0e10 |
| As above and Einstein radius 1.3" | 7.43 | −8.0e10 | −8.0e10, 3.6 lower |

- **A flagged solve is NaN for its source** — [abstract.py:182-199](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/abstract.py#L182-L199). NaN in one factor makes the sum NaN, and `Fitness` maps it to the resample value, −inf — [fitness.py:665-669](https://github.com/PyAutoLabs/PyAutoFit/blob/main/autofit/non_linear/fitness.py#L665-L669). RAN `t11.py` with a stub solver: per-source lnL (11.07, NaN, 11.07) gave a total of −inf.
- **The fallback rescues the row, but re-scores every source**, because the sum cannot say which source was flagged — [collection.py:633-690](https://github.com/PyAutoLabs/PyAutoFit/blob/main/autofit/graphical/declarative/collection.py#L633-L690); hook at [analysis.py:371-393](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/model/analysis.py#L371-L393). RAN `t11.py`: `call_wrap` returned 33.21 with `rescued: 1`. Host-side searches only; searches that run inside a JAX loop resample directly — [certified-solver-local-refinement.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/12/certified-solver-local-refinement.md) (READ).
- Scale of the problem, as recorded: 11 of 88 families were flagged at the published MACS J0416 model, so the whole likelihood was NaN — [cluster-shared-family-tracing.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/12/cluster-shared-family-tracing.md). Local refinement took this to 0 of 88 — [certified-solver-local-refinement.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/12/certified-solver-local-refinement.md). READ.
- **Two different refusals.** `CertifiedSolverRefused` is a `FitException` for bad parameter values, so the model is resampled; `CertifiedSolverUnsupported` is for model composition — [exc.py:96-113](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/exc.py#L96-L113). RAN `t8.py` with a `PowerLaw`: under JAX it raised at once; on NumPy it returned −inf with one warning, which says the error is raised after 1000 failed fits. The class docstring says a fit should stop rather than resample, so the NumPy path only honours that late.
- The triangle solver never flags — [abstract.py:133-158](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/abstract.py#L133-L158).
- Magnification and solve use each source's own plane, so the policy is correct for intermediate planes — [pair_repeat.py:172-189](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_repeat.py#L172-L189), [shape_solver.py:477-523](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/solver/shape_solver.py#L477-L523). READ.
- The shared-trace path (`AnalysisPoint.list_from`) reproduces the per-family `(positions, flag, magnifications)` — [family.py:375-448](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/model/family.py#L375-L448). READ.
- The cluster walkthrough says Hungarian leaves extra model images free, "a known pathology", and calls the choice a per-dataset judgement — [likelihood_function.py:716-731](https://github.com/PyAutoLabs/autolens_workspace/blob/main/scripts/cluster/likelihood_function.py#L716-L731). READ.
- The recommended cluster workflow is to search with `FitPositionsSourceSolved` and validate with the image plane, because the source plane cannot see a wrong image count — [modeling.py:569-580](https://github.com/PyAutoLabs/autolens_workspace/blob/main/scripts/cluster/modeling.py#L569-L580). READ.

### Inferences
- With N = 4 and σ = 0.05", one missing image outweighs tens of well-fitted sources (each about 11 in lnL here). With σ = 0.005" it is 100 times worse.
- At −8e12, double precision still resolves the other sources to about 1e-3. In 32-bit it would not.

### Gaps
- No measurement of how often one source sets the ranking in a real cluster fit.

## 6. `PositionsLH` for extended sources: what does it penalise?

### Takeaway
It penalises observed positions that trace too far apart in the source plane, with a steep linear term. It never solves for model images, so it has no counterpart for extra or missing images. No such term exists elsewhere in the imaging or interferometer analyses I read.

### Cited Findings
- Penalty = 1e8 × (largest source-plane separation − threshold) if positive, else 0 — [positions.py:358-430](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/analysis/positions.py#L358-L430); factor default at [positions.py:167](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/analysis/positions.py#L167).
- It is subtracted from the figure of merit in imaging and interferometer fits — [analysis.py:145-161](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/imaging/model/analysis.py#L145-L161), [analysis.py:220-236](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/interferometer/model/analysis.py#L220-L236). Several `PositionsLH` are summed — [lens.py:178-218](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/analysis/analysis/lens.py#L178-L218).
- A pixelized source without one raises an error — [dataset.py:217-241](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/analysis/analysis/dataset.py#L217-L241).
- Threshold: given by hand, or `factor` × the largest separation of the previous result's own model images, clipped to a minimum and maximum — [result.py:243-327](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/analysis/result.py#L243-L327), [result.py:413-543](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/analysis/result.py#L413-L543). In the workspace `imaging` and `guides` scripts I counted `threshold=0.3` 8 times, `factor=3.0, minimum_threshold=0.2` 4 times and `threshold=0.4` twice.
- RAN `t7.py`, threshold 0.3": Einstein radius 1.0, 1.1, 1.3, 1.5, 2.0" gave penalties 9.0e6, 0, 0, 2.8e7, 1.3e8 while the model had 4 images each time. Almost no mass gave 2.0e8. One spurious position at the true model gave 5.1e7, that is, truth rejected.
- Until August 2026 the penalty was doubled, and only the last of several was used — [positions-lh-penalty-accumulation.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/08/positions-lh-penalty-accumulation.md). Fixed in PyAutoLens#700. READ.

### Inferences
- An extra bright image from a wrong mass model is left to the pixel residuals of the reconstruction. That is reasonable where the image is inside the mask; outside it nothing looks.

### Gaps
- I did not test whether the pixel residuals do penalise a spurious counter-image in practice.

## 7. Bugs and inconsistencies

### Takeaway
Two real defects, one narrow numerical one, one reverse-mode NaN, and several misleading defaults or docstrings. None is in the drafts I searched, except the `residual_map` crash.

### Cited Findings

**B1. `plane_redshift` is dropped when recovering from a single image (real; affects double source planes).** `image_plane_multiple_image_positions(plane_redshift=...)` calls `image_plane_multiple_image_positions_for_single_image_from()` with no argument — [result.py:155-156](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/analysis/result.py#L155-L156) — although the method accepts it — [result.py:171-173](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/analysis/result.py#L171-L173). The positions returned are then for the last plane. RAN `t7.py`, lens at 0.5, sources at 1.0 and 2.0:
```
r.image_plane_multiple_image_positions(plane_redshift=1.0)
  centres requested for [1.0, None] -> 4 images, 0.93" apart when traced to z=1
r.image_plane_multiple_image_positions_for_single_image_from(plane_redshift=1.0)
  -> 2 images, 0.0017" apart at z=1
```
  The threshold built from them is also inflated, so the penalty is both wrong and loose. The workspace double-source-plane pipelines pass `plane_redshift` — [slam.py:362](https://github.com/PyAutoLabs/autolens_workspace/blob/main/scripts/imaging/features/advanced/double_source_plane_lens/slam.py#L362). The October fix of this method does not mention it — [padded-single-image-recovery.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/10/padded-single-image-recovery.md).

**B2. If recovery fails completely, the positions become (1,1) and (1,1)** — [result.py:233-241](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/analysis/result.py#L233-L241). Their separation is always 0, so the penalty is 0 for every model. RAN `t7.py`: 0.0 at Einstein radius 2.0" with threshold 0. Only an INFO line is logged.

**B3. Integer overflow in `PairAll`.** The count is formed as `n ** N` before the log — [pair_all.py:261-267](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_all.py#L261-L267). RAN `t3.py` (NumPy, 64-bit):
```
n=5,  N=27: -6218.42 (exact -6218.42)
n=5,  N=28: -5368.27 (exact -5372.91)   wrong, no warning
n=4,  N=32: +inf     n=2, N=63: nan     n=16, N=16: +inf   -> all resampled
```
  With `JAX_ENABLE_X64=False` it starts at n=5, N=14 (−21.32 instead of −22.53) and n=4, N=16 (inf). RAN `t13.py`. x64 is on by default. Families of 3 or 4 images are safe (Abell 2744 in the workspace has at most 4). Fix: `len(data) * log(n)`.

**B4. Reverse-mode gradient is NaN when there are no model images.** See section 4. Only matters with `gradient_mode="reverse"`.

**B5. The `PairRepeat` penalty uses the mean noise of all images** — [pair_repeat.py:236-240](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_repeat.py#L236-L240). RAN `t9.py`: the same extra image costs χ² 823 with noise (.05, .05, .05, .05) and 24.9 with (.05, .05, .05, 1.0), though the nearest observed image has σ = 0.05" in both.

**B6. Duplicated threshold.** `"magnification_filter"` is the same as `"penalize"` at the defaults (section 3).

**B7. `PairAll.residual_map` and `chi_squared_map` are inherited and meaningless.** RAN `t3.py`: for 5 model and 4 observed images, `ValueError: operands could not be broadcast together with shapes (4,2) (5,2)`; for equal counts `residual_map` returns differences in solver order, not matched pairs. Open draft: [point_source_plot_script_residual_shape_mismatch.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/bug/autolens/point_source_plot_script_residual_shape_mismatch.md).

**B8. Fluxes silently ignored with the default classes** (section 2).

**B9. Normalisation differs between fits.** For a perfect 4/4 match at σ = 0.05" lnL is 11.07 (`PairAll`), 8.31 (`PairRepeat`, Hungarian), 16.61 (`Source`). `PairAll` and `Source` use a 2D Gaussian, `PairRepeat` and Hungarian a 1D one for a 2D distance; `PairAll` also carries −N ln n. RAN `t4.py`, `t8.py`, `t12.py`. Values and evidences must not be compared across classes.

**B10. Docstrings that contradict the code.**
- `PairAll` "takes the minimum" over pairs; it sums a mixture — [abstract.py:12-13](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/abstract.py#L12-L13).
- `log_likelihood_function` says a model with no solution is discarded; it is scored at the floor — [analysis.py:422-424](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/model/analysis.py#L422-L424).
- Fluxes are "normalised so that the brightest image has flux 1.0"; they are abs μ × flux — [fluxes.py:7-9](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/fluxes.py#L7-L9) against [fluxes.py:118-120](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/fluxes.py#L118-L120).

### Inferences
- The draft behind B7 asks why there are "5 model images for 4 observed". Section 3 offers a likely answer: the fifth row is an `inf` row left by the magnification filter. I did not run that workspace script.

### Gaps
- B1 was shown on a stub `Result` with fixed source centres, not on a finished fit.

## 8. What has the project already decided and measured?

### Takeaway
`PairAllSolved` became the default in August 2026 on one experiment: with a true image removed from the data it recovered the truth, while `PairRepeatSolved` mis-ranked it by 1.8e5. The opposite risk, a bright extra image that is truly wrong, was never tested, and the guide says the default barely penalises it.

### Cited Findings
- **July 2026** (PyAutoLens#585, #586): added `unmatched_model_policy`, the floors and `n_unmatched_model_positions`; fixed Hungarian, which had rewarded models with too few images — [point-pairing-policies.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/07/point-pairing-policies.md).
- **August 2026** (PyAutoLens#678, #686): truth-anchored campaign, 23 of 25 cells finished — [point_source_defaults_campaign.md](https://github.com/PyAutoLabs/autolens_profiling/blob/main/wiki/campaigns/point_source_defaults_campaign.md); record [point-source-defaults-campaign.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/08/point-source-defaults-campaign.md).

| Experiment | `PairAllSolved` | `PairRepeatSolved` |
|---|---|---|
| Clean quad: best lnL minus truth lnL | +2.85 (147 s) | +2.88 (163 s) |
| One true image removed from the data | +1.3 | +183,402 (truth lnL −183,389) |
| One spurious observed position | did not finish in 8 h | did not finish in 8 h |

- The spurious-position runs logged f_live = 0.92, N_eff = 12, logZ = −14,238, but that output was not kept; the note calls the mechanism an interpretation — [point_source_defaults_campaign.md](https://github.com/PyAutoLabs/autolens_profiling/blob/main/wiki/campaigns/point_source_defaults_campaign.md).
- Cluster gradient searches missed the truth on every objective: −1,724 (image-plane solved), −14.8 (source solved), −11,062 (source tensor). Nautilus recovered each — same page.
- The guide states that `PairAll` is "magnification-blind", so a bright predicted image on blank sky pays only the mild factor, and points to `PairRepeat` for a harder penalty — [pairing.py](https://github.com/PyAutoLabs/autolens_workspace/blob/main/scripts/guides/point_solver/pairing.py). Its missing-image section calls the `PairRepeat` rules heuristics, because best-match pairing is not a normalised mixture.
- **December 2026**: a local image search (as Lenstool does) was rejected because it never finds unobserved images, which carried about 75% of the image-plane χ² away from a good model — [cluster-shared-family-tracing.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/12/cluster-shared-family-tracing.md), [cluster-lensing.md:55-66](https://github.com/PyAutoLabs/PyAutoMemory/blob/main/wiki/lensing/concepts/cluster-lensing.md#L55-L66). This is from one trial, and the wiki notes its record does not name the model.
- **December 2026**: NaN just before two images merge (within 6e-7) is deliberate — [certified-solver-nan-just-before-images-merge.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/12/certified-solver-nan-just-before-images-merge.md).
- **December 2026**: the manual cluster check now charges unmatched images as the library does — [cluster-likelihood-mismatches.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/complete/2026/12/cluster-likelihood-mismatches.md).

**Open drafts that overlap**

| Draft | Overlap |
|---|---|
| [point_source_plot_script_residual_shape_mismatch.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/bug/autolens/point_source_plot_script_residual_shape_mismatch.md) | `residual_map` with unequal counts (B7) |
| [cluster_point_solver_validation_check.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/autolens_workspace/cluster_point_solver_validation_check.md) | report observed images the best model fails to produce, then re-solve locally |
| [point_solver_root_refinement.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/research/autolens/point_solver_root_refinement.md) | which candidates the solver drops |
| [cluster_point_solver_optimal_setup.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/research/autolens_profiling/cluster_point_solver_optimal_setup.md) | grids that miss real images |
| [point_source_finer_triangle_grid.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/autolens_profiling/point_source_finer_triangle_grid.md) | lost images per solver setting |
| [piecewise_constant_image_plane_point_and_cluster.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/research/autolens_profiling/piecewise_constant_image_plane_point_and_cluster.md) | usable gradients from discrete matching |
| [pointsolver_for_grid_does_not_search_the.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/bug/autolens/pointsolver_for_grid_does_not_search_the.md) | images lost at the grid edge |
| [point_solver_error_bisect_health.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/bug/autolens/point_solver_error_bisect_health.md) | threshold meaning and image counts |
| [cluster_usability.md](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/autolens/cluster_usability.md) | show the unmatched-image penalty separately in figures |

- I found no draft, question or epic about the form of the count penalty itself (text search of `draft/`, `questions.md`, `epics.md`, `queue.md`, `planned.md`, `parked.md`).

### Inferences
- The August evidence shows that an unbounded distance penalty on unobserved images is unsafe. It does not show that about 0.9 in lnL is enough.
- Both `PairRepeat` failures share a cause: the penalty is a distance to an unrelated image divided by the astrometric noise. That distance says nothing about whether the image should have been detected.

### Gaps
- Never run: a truth-anchored test in which a wrong model wins under `PairAll` because its extra bright image is almost free.
- Never finished: the spurious-observed-image arm for either class.
- No test of an outlier-tolerant term. Case (e) is unbounded in every class.
