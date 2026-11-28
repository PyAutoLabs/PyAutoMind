# `@PyAutoGalaxy` mass profile centres: deflections are NaN, jump or lose precision…

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: large
Autonomy: supervised
Priority: medium
Status: formalised
Consequence: judge
Witness: a test parametrised over every mass profile class asserts that `deflections_yx_2d_from` is finite at the profile's exact centre and at radii from 1e-12 to 1e-3 arcsec, in NumPy and under JAX
Review-minutes: 25
Unattended: ready
Lane: any
Issued: 2026-11-28

## Original request (verbatim)

"Happy to intake an issue which sorts centres of all mass profiles as needed"

## Why

The certified point-solver research project (`Science/development/point_solver_robust`, 2026-11-28)
bounds the lens map across triangles, so it is sensitive to what each mass profile returns at and
next to its own centre. It had to add a noise term and re-evaluate points with stable formulas
because the library deflections are not reliable there. Reproduced on PyAutoGalaxy `5a2968f7` with
`deflections_yx_2d_from` on a `Grid2DIrregular`:

1. **`dPIEMassB0Sph` and `dPIEMassSph` return NaN at their exact centre.** The deflection divides by
   R squared (`total/dual_pseudo_isothermal_mass.py`, about line 1004), which is 0/0 at R = 0. Seen
   with a core (ra = 0.05) and with ra = 0. A solver lattice vertex or an image grid pixel that lands
   exactly on a member centre gets a NaN deflection; cluster BCGs are often placed at (0, 0).
2. **Cored dPIE deflections cancel to zero next to the centre.** `dPIEMassB0Sph(ra=0.05, rs=5,
   b0=0.3)` returns exactly 0 at r = 1e-12" and 1e-9", where the true value is about 3 r (it returns
   3.0e-6 at r = 1e-6"). With ra = 0 the value at r = 1e-9" is 0.30000002 against 0.3: the same
   subtraction of nearly equal square roots.
3. **`NFWSph` has a jump at r = 1e-6 scale radii.** `dark/nfw.py` lines 390-397 return 0 below that
   radius. For kappa_s = 0.25, rs = 100" the deflection is 0 at r/rs = 0.99e-6 and 7.07e-4" at
   1.01e-6. The comment says the centre value is zero by symmetry, which is true only at r = 0.
4. **`Isothermal` (elliptical) is cored at about 1e-8".** `psi` adds 1e-16 under the square root
   (`total/isothermal.py` line 37). For einstein_radius = 1.6, q about 0.8, the deflection magnitude
   is 0.020 at (1e-10, 1e-10) and 1.24 at (1e-8, 1e-8) against 1.59 further out, and exactly 0 at
   the centre.

The project also found the NFW's `h(x) = ln(x/2) + f(x)` loses relative precision near the centre
(2e-6 at x = 1e-5); that figure is from the project's notes (`results/certified_summary.md`), not
re-measured here.

## What to do

1. Audit every mass profile's deflection (and convergence and potential where they share the code)
   at r = 0 and for r from 1e-12" to 1e-3": NaN, inf, jumps, loss of precision. Cover the families
   above and their elliptical and MCR variants, plus the power-law, cored power-law, gNFW, cNFW and
   truncated NFW families. Report a table before changing anything.
2. Decide one convention for the exact centre and apply it everywhere: finite, and the limit of the
   profile where the limit exists (0 for cored profiles and NFW; for a singular profile a stated
   finite value). No NaN from any profile at its own centre, in NumPy or JAX, values or gradients.
3. Replace cancelling expressions with stable ones (for example sqrt(R^2 + a^2) - a written as
   R^2 / (sqrt(R^2 + a^2) + a)), and replace hard cut-offs that create jumps with a series or a
   continuous form.
4. Add tests per profile: finite at the centre, continuous across any internal switch radius, and
   agreement with a high-precision reference (mpmath) at small radii.

## Rules

- Plan first. Changing a value at the centre can move likelihoods of existing fits by round-off;
  say which workspace or test baselines move and by how much.
- Check the JAX path as well as NumPy: a `where` guard that hides a NaN value can still give NaN
  gradients.
- Out of scope: the point solver itself.

<!-- formalised by the Intake (Conception) Agent on 2026-11-28 from file:/tmp/claude-1000/-home-jammy-Science/92737f1c-41b6-49d7-a10d-19a764e6c977/scratchpad/centre_prompt.md -->
