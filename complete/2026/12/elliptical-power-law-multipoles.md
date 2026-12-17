## elliptical-power-law-multipoles
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/878
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/880
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/937
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/752
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/396
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/880
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/937
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/884
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/754
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/397
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/884
- naming: before the first release the amplitude became `k_m` (was `a_m`), as in the paper, and the weighted solver is called a weighted Fourier series.
- summary: Added `PowerLawMultipoleElliptical`, an m=1, 3 or 4 multipole that follows the elliptical contours of a `PowerLaw`, on NumPy and JAX. The two solvers are ported from `eplmp` by Leon Roman Ecker (MIT).
- decision: the multipole angle is referenced to the sky, not to the major axis as in `eplmp` (human 2026-12-17). The major-axis angle flips the sign of m=1 and m=3 where the position angle jumps from 135 to -45 degrees.
- evidence: a simulated m=3 lens at 135 degrees gave two posterior peaks with the major-axis angle and one, at the true values, with the sky angle (Nautilus, two seeds each).
- not-tested: this version on a GPU, 32-bit precision, axis ratios below 0.3.
- follow-up: the paper's arXiv reference is not in the docs yet.
- follow-up: the m=3 terms of the light multipoles may have the same sign flip; not measured.

## Original prompt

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
