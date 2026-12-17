## physical-units-profiles
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/876
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/877
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/879
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/936
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/877
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/879
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/936
- summary: slice 3 of stars-gnfw-lens-model-in-the-mass. Halos set by M200 with the concentration as a separate input `c200` (r200 / scale radius: a number, a prior, `Ludlow16` or `Duffy08`), one class per shape: `NFWM200`, `gNFWM200`, `cNFWM200` and their `Sph` versions, `NFWTruncatedM200Sph`, `KaplinghatCoredNFWM200Sph`, `YangSIDMM200Sph`. `SersicStellarMass` is set by the total stellar mass. `MassSheetFrame.physical_profile_list` gives a fit's profiles in physical units.
- witness: passed. A Sersic built from a stellar mass integrates to it to 1e-8 and a gNFW (and cored NFW) built from M200 encloses it inside r200 to 1e-6, on NumPy and JAX. The 18 combination classes give bit-identical parameters (162 cases).
- gotchas: the argument is `c200` because the halo classes have a method called `concentration`; the deflections memo used constructor arguments only, so a halo set by its mass raised when given JAX values outside `jit` (fixed here); the deflections of a Sersic enclose up to 2% more or less than its exact total mass at index 6, because they come from a CSE fit.
- found: the old cNFWMCR classes enclose more than their `mass_at_200` (https://github.com/PyAutoLabs/PyAutoGalaxy/issues/881, task cnfw-mass-fix).
- not done: a physical mass-to-light ratio (needs a photometric zero point and band); an aperture-mass halo whose scale radius follows a relation.
- next: slice 5, moving everything user-facing to this API, after the release.

## Original prompt

# Physical-units profiles

Type: feature
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Autonomy: supervised
Priority: high
Status: active
Epic: stars-gnfw-lens-model-in-the-mass
Phase: 3
Witness: unit tests show a Sérsic built from a stellar mass returns that total mass to 1e-8 and a gNFW built from M200 encloses M200 inside r200 to 1e-6, on NumPy and JAX.
Lane: any
Filed: 2026-11-25
Issued: 2026-12-17

A Sérsic normalised by physical stellar mass (or M/L) and a gNFW by M200, JAX-traceable, with the conversions also available as derived quantities (detail: the epic prompt's "Physical-units parameterisation" section).

## Added 2026-12-16: split the concentration relation from the halo shape (approved)

Build the gNFW by M200 as the first user of a split, not as another combination class. All 18
combination classes (`*MCR*`, `*VirialMass*`) only convert to the shape's native parameters, mainly
`kappa_s` and `scale_radius`. The conversion factorises: the relation gives c(M, z), the shape gives its
mass integral m(c), and rho_s = rho_crit (Delta / 3) c^3 / m(c), r_s = r_Delta / c.

    af.Model(al.mp.gNFWHaloSph, mass_at_200=..., inner_slope=...,
             concentration=af.Model(al.mcr.Ludlow))          # names are placeholders

Checked with a throwaway prototype (2026-12-16):

- It matches NFW + Ludlow, NFW + Ludlow with scatter, gNFW + Ludlow, `NFWVirialMassConcSph` and
  `gNFWVirialMassConcSph` to about 4e-16 in `kappa_s` and `scale_radius` at 1e8, 1e10 and 1e13 Msun.
- A nested concentration component composes in PyAutoFit today: right free parameters, jit equal to
  NumPy to 3e-9 arcsec, finite gradients.
- Not tested: Duffy, cNFW, truncated and SIDM haloes (extra native parameters).

For the plan:

- Keep every existing combination class: same class path, signature, priors and identifier (saved
  results depend on them). They may share the new conversion internally.
- The new classes subclass the shape, so `isinstance` checks hold.
  `autolens/point/solver/certified/adapters.py` matches exact classes and `lens/substructure_util.py`
  looks classes up by name: both must accept the new classes before slice 5 (so PyAutoLens joins this slice).
- State the concentration definition: `gNFWMCRLudlow` uses r200 / r_s, `gNFWVirialMassConcSph` uses the
  radius where the slope is -2. They differ for inner_slope != 1. The overdensity is explicit too.
- Aperture mass with a relation: both fix the amplitude, so M200 is solved for. The aperture mass rose
  monotonically with M200 for slopes 0.2 to 2.3 (z 0.5 / 1.0, 1.2 arcsec), so at most one solution;
  shallow slopes limit the reachable `mass_ap`. Decide in the plan whether it is in this slice.

## Seam

Slice 3 of 5 of `draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass.md` (epic `stars-gnfw-lens-model-in-the-mass`): owns PyAutoGalaxy, PyAutoLens; after slice 2 (The mass-sheet frame); before slice 4 (Workspace example); needs slice(s) 1 merged first. One unattended run; reviewed against its own witness; revertible on its own PR(s).
