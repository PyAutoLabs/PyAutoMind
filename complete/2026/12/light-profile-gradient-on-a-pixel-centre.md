# The JAX gradient of a light profile is finite on a pixel centre

Shipped 2026-12-31, merged on the human's `/prm`. From the cloud shift 2026-12-30-pm; reviewed independently until no blockers remained. PyAutoLabs/PyAutoGalaxy#938. No issue.

- **Fix.** Under JAX the first derivative at the centre is now what a central finite difference gives, for Gaussian, Moffat, EFF, Chameleon, Sersic and their variants. Moffat could not be traced by JAX at all; it now can.
- **Unchanged.** NumPy images are bit-identical, JAX images within 5e-16. The second derivative on a pixel centre stays NaN, because a finite number would be wrong.

**Not fixed:** `ShapeletPolar` still has a NaN gradient at its centre; `SersicCore` and `ExponentialCore` images are infinite at the exact centre, in NumPy too; `ShapeletExponential` cannot be differentiated with JAX.

**Not checked:** GPUs, the JAX scripts of `autogalaxy_workspace_test`.

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/938

## Original prompt

# The gradient of a light profile is NaN if its centre is exactly on a pixel centre

Type: bug
Target: autogalaxy
Repos:
- PyAutoGalaxy
Themes:
- mge
- jax
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `jax.grad` of the image of `lp_linear.Gaussian` with its centre on a pixel centre, without sub-pixels, is finite and matches a central finite difference; images are unchanged to rounding error; a test covers the Gaussian and the other light profiles that use the same radius.
Review-minutes: 6
Unattended: ready
Lane: any
Filed: 2026-12-29

A light `Gaussian` whose centre is exactly on a pixel centre, on a grid without sub-pixels, has a finite image but a NaN gradient with respect to its centre. Reproduced on `main` (PyAutoGalaxy `8f7b57e3`):

| Centre | Gradient of the summed squared image, (y, x) |
|---|---|
| (0.1, -0.2), a pixel centre | (nan, nan) |
| (0.1000001, -0.2) | (-0.024, 1.221) |

```python
mask = aa.Mask2D.circular(shape_native=(25, 25), pixel_scales=0.1, radius=1.0)
grid = aa.Grid2D.from_mask(mask, over_sample_size=1)

def total(centre):
    gaussian = ag.lp_linear.Gaussian(centre=(centre[0], centre[1]), ell_comps=(0.15, 0.05), sigma=0.3)
    return jnp.sum(gaussian.image_2d_from(grid=grid, xp=jnp).array ** 2)

jax.grad(total)(jnp.array([0.1, -0.2]))
```

`LightProfileLinearObjFuncList.operated_mapping_matrix_override` does the same, so a linear fit is affected too.

**Likely cause, read and not tested:** the radius is a square root of a sum of squares (`elliptical_radii_grid_from` in `geometry_profiles.py`), and the derivative of a square root is infinite at 0.

**Who meets it:** a gradient search that starts at the prior median. The usual median is (0.0, 0.0), which is a pixel centre on a grid with an odd number of pixels per side. With sub-pixels it happens only if the centre is exactly on a sub-pixel centre. Other light profiles were not tried. The same fault in mass profiles was fixed earlier (`test_centre_behaviour.py`).

Source: cloud Adaptation shift, 2026-12-29 (PyAutoLabs/autolens_profiling#603).
