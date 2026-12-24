## einstein-radius-spurious-loops
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/920 (merged a61936285d)
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/980 (merged 5aa345ea51)
- approved: cloud Growth run of 12 bugs, launched by the human 2026-12-24; merged on the human's message "merge the green PRs in the right order"
- review: by the orchestrating session, not a separate review agent; CI green. Before merging, the 15 PRs of the run were merged together and all four library suites run: PyAutoArray, PyAutoGalaxy (3791) and PyAutoLens (1657) passed with no failure; PyAutoFit had only the 18 failures main has in that container. The merged mains equal the tested trees.
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/920
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/980
- summary: The Einstein radius of a lens with several tangential critical curves is that of the largest curve, not the sum (the human confirmed the rule on 2026-12-24). Most spurious multi-plane loops are dropped. Single-curve lenses are unchanged; **group, cluster and satellite values get smaller**, including stored effective_einstein_radius latents. Release note needed. PyAutoLens#980 only updates a test count. Follow-ups filed: einstein_radius_wrong_when_mask_cuts_critical_curve, einstein_radius_jit_reads_low_and_nan_gradient.

## Original prompt

# einstein_radius_from adds up every critical curve, including spurious loops in multi-plane lenses

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: medium
Status: formalised
Consequence: judge
Witness: for a lens with a main deflector and a small deflector in a later plane, `einstein_radius_from` agrees with the radius of the main tangential critical curve under a documented rule, and every curve returned has a determinant near zero; single-plane single-lens values are unchanged.
Lane: local-dev
Filed: 2026-12-16

## Request (verbatim, 2026-12-16)

> intake a mind prompt to do this properly in the future, Weak lensing has no guard. [...] same for 2.

Item 2, as put to the human: "Multi-plane Einstein radii change. In the reviewer's tests, the main curve's radius fell by 0.2-0.5%, but `einstein_radius_from` rose by about 1%. It adds up every closed loop, including tiny spurious ones near mass in later planes. Main already has that weakness, and this makes it slightly more visible."

## Problem

Two separate faults in `autogalaxy/operate/lens_calc.py`:

1. **The radii are added.** `einstein_radius_from` returns the sum of the radii in `einstein_radius_list_from`. Its docstring says both that several curves raise an error and that the sum is returned. A sum of radii is not the radius of the enclosed area, so a tiny extra loop adds its full radius. The Einstein-mass functions, the zero-contour versions and the `effective_einstein_radius` latent should be checked for the same thing.
2. **Some loops are not critical curves.** Multi-plane deflections have a rotation omega. Where omega exceeds the shear, the eigenvalues of the Jacobian are complex, and their real part 1 - kappa is used. Its zero contour is not a critical curve: the determinant there was 0.1 to 1. This gives small loops near mass in later planes. Returning the modulus instead was tried and gave more loops (up to 16 extra).

Evidence from a prototype of the general eigenvalue formula, with two deflector planes: the main curve's radius is 1.5320 arcsec, and `einstein_radius_from` gives 1.5684. Before that formula they were 1.5348 and 1.5502, so the fault is older than it.

## To decide in the plan

- The rule for several curves: the largest, the one enclosing the lens centre, or the radius of the total area. Merging clusters and group lenses really do have several curves.
- How to drop loops where the eigenvalues are complex, for example by checking the determinant along each contour, in the marching-squares and zero-contour paths.
- What happens to stored latents and published numbers which used the sum.

## Related

- `draft/bug/autogalaxy/area_magnification_critical_curve_fragments.md` is about small fragments in area magnification. It has a similar cause but a different function.
- Starts after the PyAutoGalaxy PR which puts the general eigenvalue formula in `LensCalc` has merged.
