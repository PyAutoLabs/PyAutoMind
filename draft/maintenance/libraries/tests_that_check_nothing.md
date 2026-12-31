# Tests which run code and check nothing: give them their assertion

Type: maintenance
Target: libraries
Repos:
- PyAutoFit
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
- PyAutoNerves
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Witness: Each test listed here fails when the behaviour in its name is broken by hand, and the AST scan of tests without a check lists only tests named as 'does not raise' or with a helper.
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2, in a triage of 68 tests which check nothing.

Such a test hid a sign error in PyAutoCTI (`draft/bug/autocti/delta_ellipticity_sign_and_factor_four.md`). A scan of the five libraries found 68; 38 are fine, 26 weak, 4 hid something.

**Write the expected value from first principles, never from the present output.** A worker did so for the first group and each one passes.

- PyAutoGalaxy: `test_power_law.py:35`, `test_sersic_gradient.py:103` (a comparison without `assert`) and `:222` (Keeton integrals); `test_light_and_mass_profiles.py:261-518`, ten tests which compare `lmp` with itself, should compare with `mp`; `test_transform_rotate_back.py:37` compares a value with itself; `test_galaxy.py:703`, where `sub_size=2` is ignored and 4 used.
- PyAutoLens: `test_regressions.py:64` (four images), `test_tracer.py:840`.
- PyAutoNerves: `test_fitsable.py:67` cannot fail; a leak made on purpose passes.
- PyAutoFit: `test_parallel.py:17`, `test_mle_plotters.py:45`, `test_scrape_name.py:230` and `243`, `test_concise.py:99`, `test_freeze.py:78`, `test_take_attributes.py:255`; `inttest.py` is not collected, and 14 tests are switched off by the name `_test_*`.
- PyAutoArray: `test_matern_adapt_kernel.py:9` computes a matrix of NaN, because its signals exceed 1; with signals up to 1 it matches an independent formula.
- autolens_workspace_test: `scripts/misc/jax_assertions/critical_curves_zero_contour_jit_grad.py:79` lets a 2% error in the critical-curve term pass.

**For the human.**
- `lmp.Chameleon()` and `ChameleonSph()` give negative light and mass with their defaults, `core_radius_0=0.01` and `core_radius_1=0.005` (measured: -1.9e-06 at 1 arcsec). The worker read that the value was kept on purpose. Is it?
- The commented-out value at `test_mapper_util.py:443` is a sum, while the code divides by a count, as its docstring says. Which is meant? Only tests call it.

A lint in Heart which lists tests without a check would keep this from coming back.
