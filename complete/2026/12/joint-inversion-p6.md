Phase 6 of the joint inversion epic: multi-wavelength joint fits with colour regularization.

- PRs (merged 2026-12-22): https://github.com/PyAutoLabs/PyAutoGalaxy/pull/904, https://github.com/PyAutoLabs/PyAutoLens/pull/968, https://github.com/PyAutoLabs/autolens_workspace_test/pull/404.
- `model.cross_regularization = af.Collection(source=af.Model(al.reg.ColourDifference, flux_scale_list=[1.0, prior]))`; checked before the fit, static in the solve plan, rebuilt by the aggregator.
- New figure `source_colour.png` (Eyes review passed by the human 2026-12-22).
- `multi_dataset/joint/colour.py` in the smoke tests: JAX = NumPy to 2e-15, zero coupling = independent bands to 2e-16; log evidence 6480 for the true flux scales against 6191 for equal ones.
- Left to phase 8a: `source_rgb.png`.
- For a mesh whose vertices are a square lattice, image pixels lie on triangle edges and NumPy and JAX may assign them to different triangles (5% in the evidence of a 69-pixel test). Move the vertices off the lattice in parity tests.

## Original prompt

# Joint inversion phase 6: multi-wavelength wiring of the colour regularization

Type: feature
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
- autolens_workspace_test
Themes:
- multi-band
- pixelization
Difficulty: large
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: a two-band joint fit with a ColourDifference of zero coefficient and a zeroth-order regularization has the same figure of merit as the same fit without it to 1e-8 relative; the coupled fit's figure of merit agrees between NumPy and JAX to 1e-6 relative; a large coefficient gives sources in the ratio of the flux scales
Unattended: no
Lane: any
Epic: joint-inversion
Phase: 6
Filed: 2026-12-22
Issued: 2026-12-22
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/903

Phase 6 of `draft/feature/autoarray/joint_inversion_epic.md`; design D3, D4, D8 and D11 on PyAutoArray#733. Needs PyAutoArray#774 (phase 5), so its PRs merge after it: PyAutoArray, PyAutoGalaxy, PyAutoLens, then autolens_workspace_test.

The human asked for phases 5 and 6 in auto mode ("do two phases in auto", 2026-12-22): built to open PRs, merge stays human.

## Plan

- **Model:** `model.cross_regularization = af.Collection(source=af.Model(aa.reg.ColourDifference, coefficient=..., flux_scale_list=[1.0, prior, ...]))`. An entry couples the pixelization of the galaxy it is named after, or the only pixelized galaxy whatever its name. Flux scales are in the order the bands first appear in `band_list`.
- **Checks before the fit:** at least two bands; the galaxy has a pixelization in every band; the number of flux scales equals the number of bands; `cross_regularization` holds only cross regularizations.
- **Static plan:** `joint_solve_plan_from` adds one `aa.JointCoupling` per entry. The coefficients and flux scales come from the instance at every evaluation, so they never change the route.
- **Fit:** `FitImagingJoint(cross_regularization_list=...)` in both libraries, passed to `aa.JointInversion`; the aggregator rebuilds it from the instance.
- **Config:** default prior of the coefficient in `config/priors/regularization/colour_difference.yaml`.
- **Figure:** `source_colour.png` for a fit of several bands: every band's source on the shared mesh, above its ratio to the reference band. No RGB image yet: it needs the reconstructions interpolated to a common pixel grid, and is left to phase 8a.
- **autolens_workspace_test:** a parity script `scripts/multi_dataset/joint/colour.py` in the smoke list.
