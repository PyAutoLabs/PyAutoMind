- completed: 2027-01-02
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/1008
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/1008

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

The fault described below is fixed, with tests.

## Original prompt

# positions_likelihood_from measures the central image's distance from the shear if it is listed first

Type: bug
Target: autolens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Witness: positions_likelihood_from(mass_centre_radial_distance_min=0.1) removes the same positions whether the shear or the mass profile is listed first; the test fails on the present code.
Review-minutes: 4
Unattended: ready
Lane: any
Filed: 2027-01-01

`autolens/analysis/result.py:507` takes the centre of the first mass profile of the tracer as the mass centre. `ExternalShear` is a mass profile with the centre (0, 0), so a model which lists the shear first uses that.

**Reproduced** 2027-01-01: an `Isothermal` at (0.5, 0.0), positions (0.52, 0), (1.5, 0) and (-0.5, 0), `mass_centre_radial_distance_min=0.1`.

| Order in the galaxy | Positions kept |
|---|---|
| mass, shear | (1.5, 0), (-0.5, 0) |
| shear, mass | all three, the central image too |

It matters for a lens which is not at the origin. No script of autolens_workspace or autolens_workspace_test uses the input.

**Fix.** Leave out the profiles which have no centre of their own (`ExternalShear`, `MassSheet`, other sheets), or ask for the distance from every remaining centre. Groups have more than one lens galaxy, so decide which centre counts there.
