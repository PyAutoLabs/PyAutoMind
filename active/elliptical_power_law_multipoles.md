# Elliptical power-law multipoles (m=1, 3, 4), NumPy and JAX

Type: feature
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
- autolens_workspace
- autolens_workspace_test
Autonomy: supervised
Priority: high
Status: active
Consequence: judge
Witness: unit tests show the ordinary and weighted solvers agree with a converged 192-harmonic reference to better than 2e-7 over q 0.3-1 and slope 1.2-2.8, and the JAX imaging likelihood matches NumPy.
Lane: any
Filed: 2026-12-17
Issued: 2026-12-17

## Original request (verbatim)

The elliptical multipoles paper (see collaborator folder) goes live tmorrow, can we put the JAX enabled elliptical multipoles code we optimized into the PyAuto source code and get it out there public for release?

Follow-up after the plan was presented: "i have permission to put this live asap so go ahead"

## Scope

Add `PowerLawMultipoleElliptical`: an m=1, 3 or 4 multipole perturbation that follows the
elliptical isodensity contours of a `PowerLaw` with any slope between 1 and 3. The solvers are
ported from `eplmp` by Leon Roman Ecker (MIT); keep the copyright notice and credit.
