# Investigate why Adapt and AdaptSplit give failed or falsely high evidences…

Type: research
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoFit
- PyAutoGalaxy
- PyAutoLens
- autolens_workspace
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Issued: 2026-12-22
Consequence: judge
Witness: a write-up with a table of failures and false evidence peaks for every Adapt-family class over the full default prior, on imaging and interferometer data, NumPy and JAX; the term that goes wrong is isolated by measurement; and one recommended fix is given with its measured effect on failures, run time and the coefficients of past fits.
Review-minutes: 9
Unattended: ready
Lane: any

Investigate why Adapt and AdaptSplit give failed or falsely high evidences at large coefficients, and recommend a fix

Asked for by the human on 2026-12-22: investigate before choosing a fix. No library change is part of this task.

## Why it matters

The default priors allow `inner_coefficient` and `outer_coefficient` up to 1e6 (LogUniform from 1e-6, in PyAutoGalaxy `autogalaxy/config/priors/regularization/adapt*.yaml`). From about 1e4 the evidence becomes unreliable. Some points fail and some come out far **too high**, so a search can settle on a false peak.

## Evidence

**1. Random scan on main, 2026-12-22.** Interferometer data with 190 visibilities, the true lens model, a 156-pixel Delaunay mesh, NumPy, coefficients drawn from 1e2 to 1e6 with inner and outer independent:

| Class | Points | Raised an error | Highest log evidence |
|---|---|---|---|
| `AdaptSplit` | 266 | 98 | **-3003.22** (inner 3.38e4, outer 3.35e3) |
| `AdaptSplitPower` | 314 | 0 | -3153.82 |

With both coefficients below 1e4 the best `AdaptSplit` value was -3153.53, so the top value is about 150 too high. Its chi-squared (360.9) is the same as that of good fits, which points to a determinant or regularization term and not the fit to the data. The two classes are not compared at equal strength: the same coefficient makes a much larger matrix in `AdaptSplit` (see the cause below).

**2. Equal coefficients, same data, NumPy / JAX.** The correct limit is about -3153.7:

| | c=1e3 | 1e4 | 1e5 | 1e6 |
|---|---|---|---|---|
| rectangular, `Adapt` | -3153.7026 / -3153.7028 | LinAlgError / NaN | -3159.86 / -3159.77 | LinAlgError / NaN |
| Delaunay, `Adapt` | -3153.8160 / -3153.8156 | -3153.91 / NaN | LinAlgError / -3159.95 | LinAlgError / NaN |
| Delaunay, `AdaptSplit` | -3153.8162 / -3153.8163 | LinAlgError / -3174.44 | LinAlgError / NaN | LinAlgError / NaN |

**3. Seen in real use, 2026-12-11.** `draft/research/autofit/nautilus_bound_rejection_adaptsplit_interferometer.md` mapped 30 simulated datasets with 3 arms each. In 84 of 90 cases the highest evidence was a narrow false spike with a coefficient of 1e5 or more, a median of about 94,000 above its neighbours. Nautilus then spent hours chasing it.

`Constant` and `ConstantSplit` are fixed: PyAutoArray#682 gave 0 failures in 120 random lenses up to 1e6.

## Likely cause (confirm it first)

`Adapt` and `AdaptSplit` weights are already squared, and the matrix builder squares them again, so the regularization matrix H grows as c^4. At c = 1e4 it is as large as `Constant`'s H at 1e8. The `*Power` classes use c^2 by default. Round-off in H can then exceed the data's constraint on the constant mode in the curvature plus regularization matrix F+H. Which term is wrong has not been isolated.

## What to do

1. Reproduce the scan above, then isolate the wrong term by comparing each evidence term with a high-precision calculation (mpmath) at a few failing and false-peak points.
2. Map failures and false peaks over the full prior for `Adapt`, `AdaptSplit`, `AdaptSplitZeroth`, `MaternAdaptKernel` and their `*Power` versions; rectangular and Delaunay meshes; NumPy and JAX; **imaging as well as interferometer data**, since imaging has not been tested here.
3. Check whether past fits are affected: which coefficients do SLaM fits usually return, and do any sit at 1e4 or above?
4. Compare the options below by measurement and recommend one.

## Options to compare

- **(a) Lower the prior upper limits** of the c^4 classes, for example to 1e3, which is `Constant`'s 1e6 in matrix terms. Small change, but it changes a default and seeded results, and a user's own priors can still reach the bad region.
- **(b) Handle the constant mode of F+H exactly** in the solve and determinant, using H*1 = 0. General, but it touches every inversion.
- **(c) Make the `*Power` classes the default.** They already exist and had no failures in the scan. This is the deferred decision in `draft/feature/autoarray/adapt_linear_default_flip.md`, which lists what it would break, mainly the meaning of stored coefficients. A smaller version is to switch only the SLaM pipelines and workspace examples to them.
- **(d) A guard** that rejects a point when H is too badly conditioned, so false peaks cannot win.

## Rules

- Recommendation only. The human chooses before any library code or default changes.
- If the cause explains the spikes in evidence item 3, say so in that prompt.

## Scan script

Data: `channel_000` of `dataset/interferometer/datacube/sim_simple`, written by autolens_workspace `scripts/interferometer/features/datacube/simulator.py`. Run from the autolens_workspace root.

```python
import time, numpy as np, autolens as al
from pathlib import Path
P = Path("dataset/interferometer/datacube/sim_simple/channel_000")
mask = al.Mask2D.circular(shape_native=(256, 256), pixel_scales=0.1, radius=3.5)
ds = al.Interferometer.from_fits(data_path=P / "data.fits", noise_map_path=P / "noise_map.fits",
    uv_wavelengths_path=P / "uv_wavelengths.fits", real_space_mask=mask, transformer_class=al.TransformerDFT)
true = al.from_json(file_path=P / "tracer.json")
grid = al.image_mesh.Overlay(shape=(14, 14)).image_plane_mesh_grid_from(mask=mask)
signal = al.Array2D(np.random.default_rng(0).uniform(0.05, 1, int((~np.asarray(mask)).sum())), mask=mask)

def fit(reg):
    source = al.Galaxy(redshift=1.0, pixelization=al.Pixelization(
        mesh=al.mesh.Delaunay(pixels=grid.shape[0], zeroed_pixels=0), regularization=reg))
    return al.FitInterferometer(dataset=ds,
        tracer=al.Tracer(galaxies=[true.galaxies[0], source], fields=true.fields),
        adapt_images=al.AdaptImages(galaxy_image_dict={source: signal},
            galaxy_image_plane_mesh_grid_dict={source: grid}),
        settings=al.Settings(use_positive_only_solver=False))

rng = np.random.default_rng(1)  # one generator for both classes, 38 s each
for cls in (al.reg.AdaptSplit, al.reg.AdaptSplitPower):
    start, rows, raised = time.time(), [], 0
    while time.time() - start < 38:
        inner, outer = 10 ** rng.uniform(2, 6, 2)
        scale = rng.uniform(0, 1)
        try:
            f = fit(cls(inner_coefficient=inner, outer_coefficient=outer, signal_scale=scale))
            rows.append((float(f.log_evidence), inner, outer, scale, float(f.chi_squared)))
        except Exception:
            raised += 1
    print(cls.__name__, len(rows) + raised, "raised", raised, sorted(rows, reverse=True)[:6])
```

<!-- formalised by the Intake (Conception) Agent on 2026-12-22 from file:/tmp/claude-0/s/385619322880/scratchpad/intake/adapt2.txt -->
