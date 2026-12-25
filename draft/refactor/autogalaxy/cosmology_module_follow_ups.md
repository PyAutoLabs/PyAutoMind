# Remove the dPIE `H0` / `Om0` arguments and finish the cosmology follow-ups

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
- autolens_workspace
- autogalaxy_workspace
- autolens_profiling
- autolens_visualization
- autolens_inference
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: planned
Consequence: judge
Witness: `dPIEMassSph(H0=70.0)` raises a `TypeError`; `grep -rn "H0=67.66"` finds no dPIE pin in the listed repos; each workspace's `minimum_library_version` is a release which has `ag.cosmo.Planck18`.
Review-minutes: 15
Unattended: never
Lane: any

What remains of `complete/2026/12/one-cosmology-module.md`. Release 2026.12.25.1 does not have those changes, so the next release is the first which does.

## After the next release

1. Raise `minimum_library_version` in the workspaces and HowTo repos. Their scripts now use `Planck18` and give dPIEs no `H0` / `Om0`, which an older library does not support.
2. Check that the `markdown/` pages were rendered again, because they are generated at release.

## One release later

3. Remove `H0` / `Om0` from the dPIE profiles. These still input them, with a warning:
   - `autolens_profiling`: the simple and Pandora fixtures, `_datasets.py`, `_datasets_72939f36.py`, `galaxy_group.py` and `simulators/cluster.py`.
   - `autolens_visualization`: `scripts/cluster_pandora/visualization.py`.
   - `autolens_inference`: `slam/_cluster.py`, `slam/_group.py`, `simulators/cluster.py` and `simulators/pandora_cluster/`.

## At any time

4. Run the MACS J0416 fixture tests of `autolens_profiling` and the `autolens_visualization` gallery where the Lenstool files can be downloaded. Neither was run after `FlatLambdaCDM(m_nu=0.0)` was stated there.
5. A profile takes its own `redshift_object` and `redshift_source`, which are not checked against its `Galaxy` and `Tracer`.
6. `PointSolver` fits have no gradient with respect to a free cosmology.
7. `gNFWVirialMassgNFWConcSph` and `NFWMCRScatterLudlow` have no prior config, so `af.Model` of them needs every prior set by hand.
