North-up imaging epic, piece A1 (autolens_workspace#745, PR #746). Stamped `PYROWS='NATIVE'` on every HDU of cosmos_web_ring (top level, 4 bands, masks), sdssj1011+0143 and slacs1430+4105 (headers only; rotated about 20, 71 and 90 degrees, so they load as stored before and after the switch), with README frame notes; added a north-up TAN WCS to the group 102021990 dataset (positions and extra-galaxy centre land on the image under the `wcs` load); the smacs0723 cut-out writer no longer reverses columns and keeps the RELICS WCS (the downloaded `data.fits` is gitignored, so old local copies stay wrong until deleted); slacs1430 pixel scale 0.03 -> 0.05 in `scripts/guides/plot/visuals.py`. Default loads byte-identical to main (witness); smoke passed locally and in CI.

Scope merged is A1 only. The remainder (A2: coordinate-file conversion, euclid simulator stamp, HowToLens re-runs) is re-filed as `draft/feature/autolens_workspace/north_up_a2_coordinate_conversion.md`, to land with B. B must load `PYROWS='NATIVE'` files as stored under its `wcs` default.

## Original prompt

# North-up A: audit shipped real datasets and convert shipped coordinate files

Type: feature
Target: autolens_workspace
Repos:
- autolens_workspace
- autogalaxy_workspace
- HowToLens
- euclid_strong_lens_modeling_pipeline
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Lane: any
Epic: active/north_up_imaging_staged.md (piece A; human ruling 2026-12-13: one convention)
Filed: 2026-12-13
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/autolens_workspace/issues/745
Witness: every shipped real dataset has a recorded frame verdict (native today -> what the north-up default will load, with the WCS evidence), and every shipped coordinate file and hard-coded y value is listed with its conversion; converted files and scripts land together with B (switch the default) so loads and coordinates always agree.

Two steps. (1) Read-only audit, findings to the human in Science/scratch/north_up_dataset_audit/:
- sdssj1011+0143 is already stored row-reversed (`prep.py:300-310`; `prep.py:313-316` hard-codes today's frame);
- rxj1131 literature positions (Suyu et al. 2013): which frame;
- a2744 cluster/weak data use an east-positive frame;
- `scripts/cluster/lenstool/data.py:437-438` flips columns "so +x points West": check against the RELICS header;
- slacs1430, cosmos_web_ring, group 102021990, and any other real dataset found;
- for each: does the FITS carry a WCS, what the orientation import resolves it to (or refuses), and what the default switch would do.
- coordinate files: about 10 JSON files in autolens_workspace (group 102021990, sdssj1011, rxj1131), 5 stored HowToLens outputs, 16 euclid test fixtures, hard-coded y values in real-data `start_here` scripts; confirm the list and which need y -> -y.
(2) Conversion (after the human reviews the audit): workspace branches with the converted files and script edits, held to merge with B.

Step 1 done 2026-12-13 (`Science/scratch/north_up_dataset_audit/AUDIT.md`); rulings recorded in the epic.
A1 approved 2026-12-13 (autolens_workspace#745): stamps, group WCS, smacs0723 and pixel-scale fixes; A2 lands with B.
