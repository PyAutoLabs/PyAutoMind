- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/995
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/995

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** The subtracted image of a galaxy no longer includes the background sky.
- **Note:** Default adapt images change for fits with a sky.

## Original prompt

# Subtracted images of galaxies treat the sky differently in the two libraries

Type: bug
Target: PyAutoLens
Repos:
- PyAutoGalaxy
- PyAutoLens
Themes:
- fit
- adapt-images
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: with a sky background in the dataset model, `subtracted_images_of_galaxies_dict` gives the same maps in both libraries, and adapt images made from a fit without a sky are unchanged.
Review-minutes: 4
Unattended: ready
Lane: any

`al.FitImaging.subtracted_images_of_galaxies_dict` keeps the sky background in the maps. The version in PyAutoGalaxy subtracts it. The signal-to-noise maps, and so the default adapt images, inherit the difference.

**Suggested:** subtract the sky in both, because the maps should show one galaxy only. Adapt images of PyAutoLens fits with a sky then change, so say so on the PR.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/sky_subtracted.md -->
