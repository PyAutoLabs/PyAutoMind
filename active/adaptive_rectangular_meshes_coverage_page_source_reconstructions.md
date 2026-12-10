# Rectangular mesh coverage page: show the source reconstructions

Type: research
Target: PyAutoArray
Repos:
- PyAutoArray
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Consequence: glance
Witness: `results/rectangular/index.html` in `adapt_snr_cap` shows, for every dataset, the source reconstruction on each rectangular mesh variant (Bilinear and RTU; cap3, uncapped and soft, each rescaled to peak 1) beside the mesh-cell figure, with the magnified image pixel drawn to scale, and `python scripts/rectangular_metrics.py` reruns from a clean shell.
Review-minutes: 5
Lane: wsl-data
Filed: 2026-12-08

The human's follow-up from reviewing slice 1 of epic `adaptive-rectangular-meshes-repeat-the-adapt-ima` (PyAutoArray#725, 2026-12-08): "looking at the examples of adaptation in the figure I don't have a good sense of what is a good choice as I can't see the source reconstructions and thus don't have a sense of how zoomed in they are. So I probably need better visuals to guide on whether a certain implementation is best."

In `~/Science/Science/development/adapt_snr_cap`, extend `scripts/rectangular_metrics.py` and its page `results/rectangular/index.html`. For each dataset and each mesh variant, show the source reconstruction on that mesh at a representative grid point. One option is an offline inversion at the completed Delaunay arm's lens model and regularization; the session chooses and states which. Draw it at the same source-plane extent as the mesh-cell figure, so it is clear how far each variant zooms onto the source. Cover both meshes, since the ruling of 2026-12-08 says adaptation must work on RTU as well as Bilinear. No library or workspace edits. The human judges; record no verdict.
