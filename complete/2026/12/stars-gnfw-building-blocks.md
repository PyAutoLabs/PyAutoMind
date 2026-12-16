## Shipped

Slice 1 of the stars + gNFW lens model, merged as PyAutoLabs/PyAutoGalaxy#856 (issue PyAutoLabs/PyAutoGalaxy#855).

- `mp.SersicApertureMass`, `lmp.SersicApertureMass`, `mp.gNFWApertureMass(Sph)` and `mp.NFWApertureMass(Sph)`: stellar and dark mass profiles normalised by their projected mass inside a circle of radius `theta_ap`. The elliptical halos were added at the human's request, for another project.
- `profiles/mass/aperture.py`: `ring_mass_and_convergence_from` and `ring_mass_from`, the enclosed mass and ring convergence of any mass object from its deflections. The mass-sheet frame (slice 2) builds on them.
- `gNFWVirialMassConcSph` works under `jax.jit` whichever of its parameters is traced.

PyAutoGalaxy suite 3059 passed, 3 skipped; CI green on both Python versions, the no-JAX leg and the docs.

Left for later: the wrong JAX gradient of `mp.gNFW` at zero ellipticity (its own task), the PyAutoLens API docs for these profiles (slice 2), the concentration split (slice 3), the workspace example (slice 4), the user-facing migration (slice 5).

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/856

## Original prompt

# Building blocks

Type: feature
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Autonomy: supervised
Priority: high
Status: draft
Epic: stars-gnfw-lens-model-in-the-mass
Phase: 1
Witness: unit tests show the 2F1 helper matches `scipy.special.hyp2f1` to 1e-12 for slopes 0 to 2.4 on NumPy and JAX, and each aperture-normalised profile encloses its `mass_ap` inside `theta_ap` to 1e-8.
Lane: any
Filed: 2026-11-25
Issued: 2026-12-16

A shared JAX-safe 2F1 helper for the gNFW enclosed mass, the ring convergence and enclosed mass from deflections, and the Sérsic (usable mass-only) and gNFW profiles normalised by projected mass inside an aperture.

Slice 2 wraps these in a general mass-sheet frame (the epic prompt's "Assessment" section, settled 2026-11-26). Two things follow for this slice: the ring helper returns the projected mass inside the ring as well as the ring convergence (one deflection call on three rings), and the aperture-normalised Sérsic works as a mass-only profile, because the frame holds the stars' mass while the galaxy holds their light.

## Seam

Slice 1 of 4 of `draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass.md` (epic `stars-gnfw-lens-model-in-the-mass`): owns PyAutoGalaxy; first — nothing before it; before slice 2 (The mass-sheet frame). One unattended run; reviewed against its own witness; revertible on its own PR(s).

## Added at plan approval (2026-12-16)

The human asked for an `NFWApertureMassSph` as well.
