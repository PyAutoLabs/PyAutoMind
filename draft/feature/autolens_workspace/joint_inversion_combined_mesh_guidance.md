# Joint inversion: the SLaM guidance uses the combined mesh

Type: feature
Target: autolens_workspace
Repos:
- autolens_workspace
Themes:
- multi-band
- pixelization
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `multi_dataset/features/slam/joint.py` runs end to end in test mode against the released libraries, and its pixelized stages draw their mesh with `adapt_images_list_from(..., combine_bands=True)`
Epic: joint-inversion
Phase: 8d
Filed: 2026-12-23
Blocked-by: autolens_workspace#769

The rest of phase 8d of the joint-inversion epic (`complete/2026/12/joint-inversion-p8d.md`). It also waits for a library release holding PyAutoGalaxy#911 and PyAutoLens#977.

The human decided on 2026-12-23 that the guidance recommends a mesh adapted to the source in every band, with each band's regularization keeping its own image. The library default stays the reference band.

- `multi_dataset/features/slam/joint.py`: replace the by-hand adapt images and mesh with `result.adapt_images_list_from(image_mesh={...}, combine_bands=True)`, and say why: light the reference band barely sees otherwise gets few source pixels.
- `multi_dataset/features/wavelength_dependence/pixelization.py`: point to the option.
- Say that S/N is per pixel, so bands with larger pixels get somewhat more weight, and that residual lens light in any band attracts mesh points.

Evidence: `autolens_workspace_developer/joint_inversion/README.md`.
