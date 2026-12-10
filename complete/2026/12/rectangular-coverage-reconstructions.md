# Coverage page: source reconstructions (follow-up to slice 1 of adaptive-rectangular-meshes-repeat-the-adapt-ima)

Completed 2026-12-10, research and no PR. Shift 2026-12-10-pm, local commit `9c1c6d7` in `Science/development/adapt_snr_cap` (no remote).

- **Built:** `results/rectangular/index.html` now shows one reconstruction figure per dataset (24 datasets, 192 reconstructions): the Delaunay reference plus 8 rectangular variants on a fixed lens model, each at the highest-evidence `Constant` coefficient. Verdict: https://github.com/PyAutoLabs/PyAutoArray/issues/725#issuecomment-7597147733
- **Witness:** a clean-shell rerun gave exit 0, every dataset has its reconstruction figure, and no coefficient sits at the edge of the grid. The review found 3 issues, all fixed, then came back clean.
- **The human's read (2026-12-10), an impression and not a ruling:**
  - The density meshes are too coarse.
  - Bilinear-image uncapped and RTU-image uncapped look good.
  - Soft looks over-adapted.
  - Some input models and images look poor.
- **Decision:** slice 2 keeps 6 arms (https://github.com/PyAutoLabs/PyAutoArray/issues/725#issuecomment-7597367896).
- **For slice 3:** at the fixed lens model, soft Bilinear has the highest median evidence (+532 over Bilinear density), against its over-adapted look.

## Original prompt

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
