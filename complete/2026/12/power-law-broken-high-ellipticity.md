`PowerLawBroken` deflections were wrong once |ell_comps| went above about 0.3: 1e-5 relative at 0.4, 0.63 at 0.5, and a sign flip by 0.6. The cause was the eq. 26 series 2F1(1, 2-t; 2-t/2; u), truncated at 20 terms; it diverges once q < 1/3. Fixed in PyAutoGalaxy#822:

- Every series now goes through the Pfaff transformation, which converges wherever Re u <= 1/2, as always here.
- `max_terms` is now 200 (it was 20).
- The JAX path is a rolled `fori_loop`, with a `custom_jvp` that sums the derivative in the same loop.

Accuracy is about 6e-14 relative down to q = 0.1 (|ell_comps| 0.818), checked against Keeton-integral references; main was off by 7e11 at 0.8. The 150-term version gave 5e-11 at q = 0.1, so the human chose 200.

Validation: PyAutoGalaxy 2710 passed; smoke 5/5 workspaces passed. CI ran after the 2026-12-02 GitHub Actions outage, once the PR was closed and reopened to re-trigger it.

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/822

## Original prompt

# PowerLawBroken deflections are wrong for |ell_comps| above about 0.4 (truncated hypergeometric series)

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
Difficulty: medium
Autonomy: supervised
Priority: high
Status: draft
Consequence: judge
Witness: `PowerLawBroken.deflections_yx_2d_from` agrees with an independent reference (Keeton 2001 1-D integral of the library's own convergence, or mpmath) to 1e-10 relative over |ell_comps| 0 to 0.9, several position angles, inner/outer slopes spanning their priors, break radii 0.01 to 1, and radii 1e-3 to 1e2 x the break radius, on NumPy and JAX; results at |ell_comps| <= 0.3 unchanged beyond round-off.
Review-minutes: 15
Unattended: never
Related: PyAutoGalaxy#819 (found while searching elliptical profiles for removable singularities)
Filed: 2026-12-02
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/821
Lane: any

## What is wrong

`autogalaxy/profiles/mass/total/power_law_broken.py` evaluates the deflection (O'Riordan et al. form, `z = x + 1j y`) with `hyp2f1_series(t, q, r, z, max_terms=20)`, a truncated series in a variable that approaches 1 as the axis ratio falls. At 20 terms the truncation error grows quickly with ellipticity.

Evidence (PyAutoGalaxy main c7238891, NumPy, class defaults einstein_radius 1, inner_slope 1.5, outer_slope 2.5, break_radius 0.01, `ell_comps=(0, e)`), alpha_y on the minor axis at y = 0.2 / 0.5 / 1.0 against a Keeton 1-D integral of the library's own `convergence_2d_from` (scipy quad, 1e-11 rel; the effective axis ratio from iso-convergence matches (1-e)/(1+e)):

| e | q | relative error |
|---|---|---|
| 0.1 | 0.82 | 3e-14 to 6.5e-13 |
| 0.3 | 0.54 | 1.4e-11 to 3.4e-11 |
| 0.4 | 0.43 | 8e-8 to 2e-7 |
| 0.5 | 0.33 | 2.3e-4 to 5.8e-4 |
| 0.55 | 0.29 | 1.2e-2 to 2.9e-2 |
| 0.6 | 0.25 | 0.6 to 1.6 (alpha_y changes sign: -2.62 at y = 0.2, reference +4.33) |
| 0.7 | 0.18 | alpha_y = -291121 at y = 0.05 |

So any fit whose ellipticity prior reaches |ell_comps| ~ 0.4 gets a biased or nonsensical lens model without warning. Script: rerun with the snippet in the 2026-12-02 PyAutoGalaxy#819 session (Keeton reference: alpha_y = q y int_0^1 kappa(xi(u)) / (1 - (1 - q^2) u)^{3/2} du, xi(u)^2 = u y^2 / (1 - (1 - q^2) u), kappa from `convergence_2d_from` on the major axis).

## Fix to consider

- Check convergence of the series as a function of q (and the radius argument); either raise `max_terms` adaptively, use a convergence-accelerated / transformed hypergeometric (e.g. a linear transformation of 2F1 to 1 - z), or evaluate via the Keeton integral / MGE decomposition beyond a q threshold.
- Under JAX the term count must stay static; pick a bound that meets the Witness down to q ~ 0.05 or switch method below a threshold with a double `where`.
- Search other series-based profiles (`PowerLaw` uses a different form; check `PowerLawMultipole`, `PowerLawIntermediate`) for the same truncation.

## Rules

No default changes; report the largest change over a dense grid; re-run the mass-profile tests.
