# Same-class q-clamp and bare-sqrt ellipticity gradient sites (follow-up to PyAutoGalaxy#631)

Type: bug
Target: @PyAutoGalaxy
Filed: 2026-09-27
Lane: any

#631 (PR #634) fixed jax.grad NaN at zero components in convert.py and removed the Isothermal q<=0.99999
clamp (series near q->1). The same classes remain elsewhere:

1. dPIE clamps: `MAX_ELLIP = 0.99999` in `dual_pseudo_isothermal_mass.py:362`, `:668`, `dual_pseudo_isothermal_potential.py:100` (zero radial gradient near the clamp edge).
2. Chameleon clamps: `axis_ratio if axis_ratio < 0.99999 else 0.99999` in `profiles/mass/stellar/chameleon.py:229`, `profiles/light/standard/chameleon.py:53` (Python branch, not JAX-traceable, zero gradient past the clamp).
3. MGE/Gaussian: `xp.where(axis_ratio < 0.9999, axis_ratio, 0.9999)` in `mass/abstract/mge.py:432`, `mass/stellar/gaussian.py:177` (documented Faddeeva-stability clamp, needs its own limit analysis).
4. Bare `sqrt(e0**2 + e1**2)` (NaN grad at ell_comps=0): `nfw.py:99,248,294`, `dual_pseudo_isothermal_mass.py:358,664`, `dual_pseudo_isothermal_potential.py:99`, `geometry_profiles.py:279` (`__model_constraint__`), `nfw_mcr_scatter.py:65` (NumPy only).
5. Pattern: `convert._nudge_off_origin` for the sqrt sites; a series near the limit for each clamp. Prove each with grad-vs-FD and a bit-identity check away from the limit; expect symmetric knife-edge pins to move (see PyAutoLens#754).

## Evidence added 2026-12-16: item 3 gives a wrong gradient, not only a zero one

Found while building `gNFWApertureMass` (PyAutoGalaxy#856), then reproduced on PyAutoGalaxy main 8f85c8fd.
The JAX Jacobian of `mp.gNFW` deflections with respect to `ell_comps` at exactly (0, 0) is finite but wrong:
at (0.3, 1.1) with kappa_s 0.2, scale_radius 10 and inner_slope 1.4, one component is -9373 where central
differences give -1.9 (inner_slope 1.0: -4571 against -0.9). From ell_comps (1e-5, 1e-5) up it agrees with
finite differences; `mp.NFW` shows no such blow-up. Likely cause, not proven: the 0.9999 clamp in
`mass/abstract/mge.py` combined with `_nudge_off_origin`. The default `ell_comps` priors are centred on
(0, 0), so a gradient search started at the prior median hits it.
