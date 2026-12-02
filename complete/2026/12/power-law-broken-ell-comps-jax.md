`PowerLawBroken.__init__` computed `einstein_radius_elliptical`, `nu` and `kB` with NumPy, so `ell_comps` could not be traced under JAX. Fixed in PyAutoGalaxy#828 (stacked on #822):

- These are now computed xp-aware where they are used, and are still readable as backend-inferring properties.
- NumPy values are bit-identical: 0 differences in 422 comparisons.
- The `test_centre_behaviour` skip is removed.
- With traced parameters, jit matches NumPy to 1e-15. The gradient matches finite differences and is finite at (0, 0).

Validation: PyAutoGalaxy 2714 passed.

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/828

## Original prompt

# PowerLawBroken cannot take traced ell_comps under JAX (axis ratio computed with NumPy in __init__)

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
- jax
Difficulty: small
Autonomy: supervised
Priority: medium
Status: draft
Consequence: judge
Witness: `PowerLawBroken` and `PowerLawBrokenSph` deflections and convergence can be evaluated under `jax.jit` with `ell_comps` (and every other parameter) traced, and `jax.grad` of the summed deflections with respect to `ell_comps` is finite (including at ell_comps = (0, 0)) and agrees with central finite differences to 1e-6 relative at |ell_comps| 0.1, 0.5 and 0.8; `PowerLawBroken` is removed from the skip list in `test_autogalaxy/profiles/mass/test_centre_behaviour.py`; values unchanged bit for bit on NumPy.
Review-minutes: 10
Unattended: never
Related: PyAutoGalaxy#821 / #822 (PowerLawBroken high-ellipticity fix, where this was found)
Filed: 2026-12-02
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/825
Lane: any

## What is wrong

`autogalaxy/profiles/mass/total/power_law_broken.py` `PowerLawBroken.__init__` computes ellipticity-dependent quantities with NumPy at construction: `self.einstein_radius_elliptical = np.sqrt(self.axis_ratio()) * einstein_radius`, and from it `self.nu`, `self.dt` and `self.kB` (lines ~90-107 on main 34ca9ce1). When a model is fitted under `jax.jit`, `ell_comps` arrives as a tracer, and `np.sqrt(self.axis_ratio())` cannot take one. So this profile's ellipticity cannot be a free parameter in a JAX fit, and no ell_comps gradient exists.

This is known and worked around in the tests rather than fixed: `test_autogalaxy/profiles/mass/test_centre_behaviour.py` skips the profile with the reason "computes its axis ratio with NumPy in __init__, so ell_comps cannot be traced".

Also noted in PyAutoGalaxy#822, which fixed the deflection series at high ellipticity but left this alone.

## Fix to consider

- Compute `einstein_radius_elliptical`, `nu` and `kB` lazily from `self.axis_ratio(xp)` inside the methods that use them (`_convergence`, `deflections_yx_2d_from`, `_deflection_factors_from`), or as properties taking `xp`, the way other profiles infer the backend (see `_xp_from` in `dual_pseudo_isothermal_mass.py`, PyAutoGalaxy#774 `convert._nudge_off_origin` for the (0, 0) gradient).
- Keep the NumPy values bit-identical; check the `custom_jvp` added in #822 still composes.

## Rules

No default changes; re-run the mass-profile tests.
