# Adversarial review of the image-count report (2027-01-01)

Asked for by the human in chat: "do an adverserial review with fable on high and then file the epic and well do it". A Fable reviewer at high effort attacked `../image_count_epic_report.md`; the filing session then re-ran the findings that change the plan. **Verdict: build with changes.** Scripts: `review/`.

"Re-run" = the filing session ran it again or checked it another way. "Reviewer" = one run by the reviewer only.

## Findings, most serious first

1. **The 0.5 solver threshold rejects the true lens in ordinary doubles (re-run).** It was merged on 2026-12-31 (autolens_workspace#779, autolens_profiling#604) on this session's advice, which looked only at how often two solvers disagree, not at observed faint images.
   - For an isothermal lens the fainter image has |μ| = θ_E/β − 1, below 0.5 whenever the flux ratio is above 5:1. That is 56 % of the area in which a source is doubly imaged.
   - For an isothermal ellipse with source at 0.75 θ_E and 0.05″ errors, `PairAll` gives the true model ln L = 6.9 at threshold 0.1 and −1717 at 0.5 (`threshold_check.py`). Reviewer: truth rejected in 12 of 12 such doubles at 0.005″.
   - What 0.5 bought was small: in models that fit, the errors it removed were at most 0.9 in ln L.
2. **The triangle solver misses faint images whatever the threshold (re-run).** With the workspace's 0.2″ starting grid:
   - one lens galaxy, threshold 0.1, 300 doubles (`gridchk.py`), fainter image of |μ| 0.15 to 0.5 missed, one cloud CPU core, one model per call:

     | Starting grid | Missed | ms per solve |
     |---|---:|---:|
     | 0.2″ (now) | 62 of 165 | 3.6 |
     | 0.1″ | 9 of 165 | 7.0 |
     | 0.07″ | 1 of 165 | 10.5 |
     | 0.05″ | 0 of 165 | 14.2 |

     No image above 0.5 was missed on any grid (135 doubles).
   - two lens galaxies, threshold 0.02: 7 of 20 images of |μ| 0.1 to 0.5 found, 60 of 60 brighter ones (`tri.py`). Reviewer: a 0.05″ grid finds 16 of 20.
   - Every experiment in the report used `CertifiedPointSolver`, so none of them shows this.
3. **The matched factor p_j with a default limit of 0.5 penalises real images (reviewer).** 12 doubles whose fainter image (|μ| 0.13 to 0.40) is observed: the report's likelihood charges the truth a median of 2.8 for its own counter-image and moves the Einstein radius by −0.69 posterior sd on average (rms 1.34), against −0.08 (0.79) without the factor. It also breaks the mass-sheet degeneracy. 12 lenses, selected on the faint image.
4. **No new class is needed for what was tested (re-run).** `PairRepeat` with unmatched images charged −ln(1 − p) rejects the truth in the same scenarios as the report's likelihood in all 12, with wrong-count probabilities within 0.04 and Einstein-radius rms z within 0.15 apart from the spurious-position cases (`repdet_output.txt`). At large σ it fails: for a merging pair 1.0″ apart with σ = 0.5″ it prefers one image to two (reviewer, `eps.py`). That is the cluster regime.
5. **The experiments could not fail for the candidate (reviewer, arithmetic checked).** Largest charge 4.6 per unseen image, rejection at 13; generator and scorer share the detection limit; true mass profile, no free slope. Where it tightens the Einstein radius most, the truth sits further out: rms z 1.5 near a caustic against 0.75 for `"ignore"` (re-run).
6. **The marginalisation term needs both source-plane classes treated together (reviewer).** It shifts the Einstein radius by 0.26 to 0.39 posterior sd (rms) for doubles, 0.02 to 0.04 for quads. Free and solved centre agree today to 0.01 sd; dropping the term from one breaks that. ln L rises by 10 to 14 per source, so evidences are not comparable across the change. arXiv:2612.02902 section 11 (read): item 1 drops the term in source-plane analyses; item 2 gives image-plane analyses with a sampled source position a weight, and a wall rejecting uncovered images.
7. **Plan defects.** A warning cannot live in a compiled likelihood, so it must be a check before and after the fit. An image-count report needs a solver that finds every image. The certified solver covers one lens plane and a fixed list of profiles, so multi-plane lenses are not covered.

## Claims that held up

- The pairing recurrence and its normalisation. The 1e-3 fallback never lets too few images win at 5 mas.
- The `PairRepeat` default fails for an unseen bright image at any limit (20 of 20).
- `PairAll` charges only 0.8 to 1.4 for an extra image.
- Solved centres are well defined with no spurious-position term, and not with one.

## Bugs

| Bug | State |
|---|---|
| `PairAll` forms `n ** N` as an integer: wrong, NaN, or **ln L = +inf** (n = 8, N = 22; n = 4, N = 32) | Re-run; phase 0 |
| `image_plane_multiple_image_positions` drops `plane_redshift` in the single-image recovery | Re-run; phase 0 |
| A recovery that fails completely returns (1, 1) twice, so `PositionsLH` is zero for every model | Reviewer; phase 1 |
| Default classes drop the fluxes without a message; `fit/dataset.py` does the same to positions | Reviewer; phase 1 |
| `PairRepeat` and the one-to-one class use a 1D normalisation for a 2D distance | Reviewer; phase 2 |
| The `PairRepeat` penalty uses the mean noise, so one noisy image weakens it for all | Reviewer; phase 2 |
| `PairAll.residual_map` raises with unequal counts | Reviewer; filed already, `draft/bug/autolens/point_source_plot_script_residual_shape_mismatch.md` |
