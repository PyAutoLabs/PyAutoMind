North-up A2, shipped inside the north-up B task (`complete/2026/12/north-up-b-default-switch.md`) and released with 2026.12.14.1.

- PyAutoLabs/autolens_workspace#747 (5e96a1bd): group 102021990 `scaling_galaxies.csv` y flipped (S/N at the entries 0-1 before, 10-21 after under the north-up load). `positions.json`, `extra_galaxies_centres.json` and `main_lens_centres.json` already matched the north-up image (the second main-lens centre sits 0.01" from the image peak, so no re-centroid). rxj1131 needed nothing.
- PyAutoLabs/euclid_strong_lens_modeling_pipeline#151 (55b4a2c1): the simulator stamps `PYROWS='NATIVE'` on every 2D HDU; the committed `dataset/simulated/euclid_dr1_like/` was re-stamped with pixels unchanged.
- HowToLens stored outputs: no re-run needed (fit identifiers do not depend on the sky frame, human ruling 2026-12-14).
- euclid positions-gate fixtures left native; their conversion belongs to `draft/feature/euclid/euclid_dr1_v2_north_up_conversion.md`.

## Original prompt

# North-up A2: coordinate-file conversion and euclid simulator stamp (lands with B, the default switch)

Type: feature
Target: autolens_workspace
Repos:
- autolens_workspace
- euclid_strong_lens_modeling_pipeline
- HowToLens
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Lane: any
Epic: active/north_up_imaging_staged.md (piece A2; remainder of A after A1, `complete/2026/12/north-up-a1-dataset-stamps.md`)
Blocked-by: B (switch the default to `orientation="wcs"`); merge in the same release
Filed: 2026-12-13
Witness: after B, every shipped coordinate file agrees with its image under the default load (positions land on arcs), and the euclid simulated dataset agrees with its own truth file.

From the audit (`Science/scratch/north_up_dataset_audit/AUDIT.md`, section 2):
- group 102021990 `scaling_galaxies.csv`: y -> -y (native today; S/N 43-146 as stored).
- group `main_lens_centres.json`: second centre (0.051, -0.360) re-centroided under the north-up load (about a 0.1" move).
- rxj1131 positions and the group `positions.json` / `extra_galaxies_centres.json`: no change (already north-up; they start matching their images when B flips the default).
- euclid `scripts/simulator.py:354, 393-420, 489`: stamp `PYROWS` on write (or flip on write) and re-stamp the tracked `dataset/simulated/euclid_dr1_like/`; fixtures under `tests/fixtures/positions_gate/` left as they are (mirror-invariant). The euclid pipeline was claimed by dr1-campaign-sed-status-root on 2026-12-13; check the claim at pick-up.
- HowToLens stored outputs (`output/howtolens/chapter_2/lens_sersic/*`): re-run after B (identifiers change).
