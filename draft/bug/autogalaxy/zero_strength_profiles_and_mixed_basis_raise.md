# Deflections raise for profiles of zero strength and for a basis of light and mass

Type: bug
Target: autogalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: each call listed below returns deflections, zero for the profiles of zero strength.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2027-01-01

Three calls fail on `main` (each reproduced twice on 2027-01-01):

- `al.mp.Sersic(intensity=0.0)`, `al.mp.SersicGradient(intensity=0.0)` and `al.lmp.Sersic(mass_to_light_ratio=0.0)`: `deflections_yx_2d_from` raises `ValueError: array must not contain infs or NaNs`. `autogalaxy/profiles/mass/abstract/cse.py` divides by the profile, which is zero everywhere.
- `al.mp.KaplinghatCoredNFWSph(kappa_s=0.0)`: the constructor raises `IndexError` in `profiles/mass/dark/kaplinghat.py`, where the table index is computed from a NaN.
- `Basis([al.lp.Gaussian(), al.mp.Isothermal()]).deflections_yx_2d_from(grid)` raises `AttributeError`. `autogalaxy/profiles/basis.py` sums over `profile_list`, not `mass_profile_list`; a comment at the deflections says that it always has. Look at the convergence and the potential too.

A fit can meet the first two if a prior reaches zero. PyAutoLens fits with such a profile fail on `main` and after PyAutoLens#1008 alike.

Source: cloud shift 2027-01-01-pm, PyAutoGalaxy#943, PyAutoLens#1008 and their reviews.
