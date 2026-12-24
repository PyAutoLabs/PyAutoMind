- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/978
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/979
- related-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/912, https://github.com/PyAutoLabs/PyAutoHeart/pull/419
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/979
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/912
- summary: `negative_kappa_from` solves the truncation radius for all concentration nodes at once (Newton in the logs) on 40 fixed Gauss-Legendre nodes, in place of one `fsolve` per point of a nested adaptive integral. Signature, mass integral, halo sampling and seeds unchanged; `quad_limit` / `quad_epsrel` now apply only to the mass integral.
- witness: default `LOSSampler(...).galaxies_from()` 17.6 s to 0.4 s (local), same 1354 galaxies; `negative_kappa_from` equal to the previous implementation to 5e-15 relative in six cases of redshift, mass range, scatter and truncation factor.
- also merged from the same session: CI speed. The autolens and autogalaxy suites were made safe under pytest-xdist (PyAutoLens#979, PyAutoGalaxy#912), then `lib-tests.yml` was set to run them on 4 workers and to use sysmon coverage for every package (PyAutoHeart#419). Local, warm caches: autolens 249-307 s, autogalaxy 154 s.
- also in PyAutoHeart#419: `ci_timing` skips elapsed times over 24 h, because GitHub rewrites `updated_at` on runs about 3.5 months after they end.
- not verified at close-out: the parallel workflow on GitHub runners. The merge runs on `main` started on the old workflow.
- not run: independent review and workspace smoke tests.

## Original prompt

# Speed up the LOSSampler negative-kappa integral

Type: refactor
Target: PyAutoLens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: medium
Status: issued
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoLens/issues/978
Consequence: glance
Witness: default `LOSSampler(...).galaxies_from()` under 1 s, `negative_kappa_from` equal to the previous implementation to 1e-8 relative
Review-minutes: 2
Unattended: ready
Lane: any

## Request (verbatim)

Human, 2026-12-24, in chat: "Yes, open the three PRs intake issue to sort line of sight and do it here"

## Why

`negative_kappa_from` in @PyAutoLens/autolens/lens/los.py is a double integral over halo mass and concentration. At every point of the inner integral it calls `scipy.optimize.fsolve` for the truncation radius tau. Measured 2026-12-23 with a profiler: 3 `galaxies_from` calls at the default settings made 202,419 `fsolve` calls and 2.8 million evaluations of `_solve_tau`, 29 of the 30 s of the profiled test, about 3.3 s per plane. Without the profiler a default sampler takes 17.6 s.

## Shape

The root depends only on the concentration and the truncation factor, so solve it for all quadrature nodes at once with a vectorised Newton iteration, and do the inner integral with fixed Gauss-Legendre nodes. Keep the outer mass integral, the signature, and the `quad_limit` / `quad_epsrel` settings.

## Constraints

This is a science quantity: the new value must agree with the old one at its own tolerance, over the range of masses, concentrations, scatters and truncation factors in use, and a test must pin it against an independent calculation. Halo sampling and random seeds are untouched.

<!-- formalised by the Intake (Conception) Agent on 2026-12-24 from file:chat, cloud session 2026-12-24 -->
