# Sweep `data_no_ellipse` from the visualization, assistant and Euclid repositories

Type: maintenance
Target: workspaces
Repos:
- autogalaxy_visualization
- autolens_visualization
- autogalaxy_assistant
- autolens_assistant
- euclid_strong_lens_modeling_pipeline
Themes:
- hygiene
- visualization
Difficulty: small
Autonomy: safe
Priority: low
Status: draft
Consequence: glance
Witness: after the sweep, `grep -rn data_no_ellipse` over the listed repos returns nothing, and `autogalaxy_visualization` re-rendered on a release with PyAutoGalaxy#698 has `ellipse_fit.png` + `ellipse_fit_log10.png` per ellipse scenario in its manifest and GALLERY.md.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2027-01-01

The remainder of `complete/2027/01/data-no-ellipse-config-and-prose-sweep.md`, which did the other seven repositories.

PyAutoGalaxy#698, released in 2026.11.12.1, removed the `fit_ellipse.data_no_ellipse` toggle. The library does not read the key, so the copies left are inert, but they mislead readers.

1. Delete the `data_no_ellipse:` line from every `config/visualize/plots.yaml` that has it.
2. Prose: `autogalaxy_visualization/scripts/ellipse/visualization.py:216` "(+ data_no_ellipse variants)"; `autogalaxy_visualization/AGENTS.md:102-104`, which describes the old filename collision. Check the line numbers, they are of November 2026.
3. Re-render `autogalaxy_visualization` on the release. `ellipse_fit.png` changes content (it was the log10 image, it is now linear) and `ellipse_fit_log10.png` is new.
4. The `multipole` and `multipole_scaled` ellipse scenarios render byte-identical figures. Check whether the producer parameters make the two models coincide. If so, file it as an Eyes critique rather than fixing it here.

**Built on 2027-01-01, not merged:** autogalaxy_visualization#9, autolens_visualization#30, autogalaxy_assistant#56, autolens_assistant#220 and euclid_strong_lens_modeling_pipeline#158. The re-render was already done in December: 21 of 21 ellipse figures are identical. The critique of `multipole_scaled` is `ellipse_gallery_multipole_twins_look_the_same.md`. Do not start it again. Cloud shift 2027-01-01-pm.
