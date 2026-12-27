# Show dPIEMassSigma0 in the cluster mass parameterizations example

Type: docs
Target: autolens_workspace
Repos:
- autolens_workspace
Difficulty: small
Autonomy: safe
Priority: low
Parent: complete/2026/12/dpie-sigma0-parameterization.md
Status: formalised
Consequence: glance
Witness: `scripts/cluster/mass_parameterizations.py` runs and has one example line that builds a `dPIEMassSigma0` from a central dispersion
Review-minutes: 2
Unattended: ready
Lane: any
Filed: 2026-12-27

What remains of the `sigma_0` prompt: PyAutoGalaxy#930 added `dPIEMassSigma0` and `dPIEMassSigma0Sph`, but not the workspace example line.

The section "A convention warning: sigma is sigma_LT, not the central dispersion" of `scripts/cluster/mass_parameterizations.py` tells users to convert by hand. Say there that `dPIEMassSigma0` takes `sigma_0` directly, and add one line that builds it. Check that `al.mp` exposes both classes.

If the workspace is tested against the released PyAutoGalaxy, wait for the release that contains PyAutoGalaxy#930.
