- completed: 2027-01-02
- workspace-pr: https://github.com/PyAutoLabs/autogalaxy_workspace/pull/304

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

The example is in autogalaxy_workspace.

## Original prompt

# Copy the interferometer primary beam example to autogalaxy_workspace

Type: docs
Target: autogalaxy_workspace
Repos:
- autogalaxy_workspace
Difficulty: small
Autonomy: safe
Priority: medium
Parent: complete/2026/12/interferometer-primary-beam-example.md
Status: formalised
Consequence: glance
Witness: the example runs end to end under the workspace smoke harness and shows a dataset with a Gaussian primary beam fitted with and without the beam.
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-12-31

autolens_workspace#778 added `scripts/interferometer/features/advanced/primary_beam/start_here.py`. Write the same example for autogalaxy_workspace, with its README, notebook, index entry and smoke test. The cloud shift which wrote the first could not reach that repository.

While there, check whether its results guides pick a sample with the `max(-10, …)` row which made `galaxies_fits.py` fail at random in autolens_workspace.

Source: split out of `interferometer-primary-beam-example` at close-out, 2026-12-31.
