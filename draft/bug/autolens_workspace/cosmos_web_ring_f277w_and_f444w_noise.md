# COSMOS-Web ring F277W and F444W noise maps are too large

Type: bug
Target: autolens_workspace
Repos:
- autolens_workspace
Themes:
- multi-band
- reduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-31
Consequence: judge
Witness: `noise_blocks.py` gives a scatter-to-prediction ratio near 1 for 4 x 4 blocks in all four COSMOS-Web bands and at the top level, and no band has more than 1 % of its pixels at one value.
Review-minutes: 10
Unattended: never
Lane: local-dev

## Original request (human, 2026-12-31)

> yes file both tasks and save the test scripts

This is the second of the two tasks: fix the example noise maps, since they affect any evidence or error bars from those datasets. The request was made when SLACS J1430+4105 was thought to have the same problem; a better check since then shows it does not (below).

## The problem

The two maps are a flat floor. In `dataset/imaging/cosmos_web_ring/`, 99.75 % of the pixels of the F277W noise map and 99.55 % of those of F444W are exactly 0.02. The top-level `data.fits` and `noise_map.fits`, which `scripts/imaging/start_here.py` loads, are identical to F444W. All four bands have the same minimum, 0.02, so a floor was probably applied to each; only F277W and F444W lie almost wholly below it.

Scatter of the mean of n x n blocks of blank sky, over what the noise map predicts for independent pixels. Drizzled pixels are correlated, so a correct map can start below 1 for single pixels but should reach about 1 for larger blocks:

| | 1 x 1 | 2 x 2 | 4 x 4 | 8 x 8 |
|---|---|---|---|---|
| F115W | 0.68 | 0.90 | 1.02 | 1.24 |
| F150W | 0.67 | 0.89 | 1.01 | 1.30 |
| F277W | 0.30 | 0.39 | 0.42 | 0.53 |
| F444W and top level | 0.36 | 0.47 | 0.56 | 0.60 |

F115W and F150W are fine. F277W and F444W are too large at every block size, by about 1.7-1.9 times at 8 x 8.

## What it does

An RTU source fit of the top-level image has chi squared 713 for 2010 pixels; with 0.6 times the noise it has 1888. Evidence, error bars and the relative weight of the bands in `scripts/multi_dataset/start_here.py` are all affected.

## Work

1. Find where the floor was applied and why. The dataset's README does not say, and nothing in the workspace does it.
2. Rebuild the F277W and F444W maps without it, from the reduction's own error arrays, and copy F444W to the top level. If the originals are gone, estimate the background noise from blank sky in blocks and add the source's Poisson noise.
3. Check that `start_here.py` in `imaging` and `multi_dataset` still runs and that its text and settings still hold.
4. State the noise treatment, the correlation included, in the dataset's README.

## Not part of this

SLACS J1430+4105 (`slacs1430+4105`): its scatter reaches 0.86 of the prediction for single pixels and passes 1 for 2 x 2 blocks, so its map is not too large. An earlier single-pixel figure of 0.66 came from a filter which also removed noise.

## Script

`draft/bug/autolens_workspace/cosmos_web_ring_noise_maps_assets/noise_blocks.py`. Run it with `WORKSPACE` set to an autolens_workspace checkout; it needs numpy, scipy and astropy.

<!-- formalised by the Intake (Conception) Agent on 2026-12-31 from file:/tmp/claude-0/s/788681857458/scratchpad/t2.md -->
