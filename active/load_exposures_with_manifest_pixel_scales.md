# autoreduce_workspace: load exposures with the manifest's (y, x) pixel scales

Type: docs
Target: autoreduce_workspace
Repos:
- autoreduce_workspace
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: no `individual.py` script loads an exposure with `manifest["native_scale"]`; the HST scripts run on real exposures and print the manifest's two scales; `hst_acs/individual.py` states the 0.12" error that remains on ACS.
Review-minutes: 10
Filed: 2026-12-17
Issued: 2026-12-17

PyAutoReduce#150 added `pixel_scales_arcsec` ([y, x]) and `pixel_axes_angle_deg` to each entry of
`frames/manifest.json` (version 6) and labelled `native_scale` nominal. The largest position errors
within 2.5" of the lens are in PyAutoReduce `docs/design/fits_contract.md`.

1. `scripts/jwst_nircam/individual.py`: load the exposure with `tuple(entry["pixel_scales_arcsec"])`
   instead of `manifest["native_scale"]`, and correct the printed scale and the manifest-walk prose.
   Drop the out-of-date "Schema v2" wording.
2. `scripts/hst_acs/individual.py`: it says 0.05" is "the pixel scale every frame loads at". Correct
   this: `native_scale` is nominal, ACS pixels are skewed (axes about 85 degrees apart), and the load
   there is only a check that the files open. Positions near the lens come from
   `registration.jacobian_arcsec_per_px`. Load with the per-axis scales and state that they still leave
   an error of about 0.12". Correct the closing advice to fit all frames simultaneously, which ignores
   the skew.
3. `scripts/hst_wfc3_ir/individual.py` and `start_here.py`: read `pixel_scales_arcsec` instead of
   computing the scales, where that makes them shorter and clearer.

Out of scope: the full linear map in the modelling libraries
(`draft/feature/autoarray/joint_inversion_p1b_dataset_model_linear_map.md`).
