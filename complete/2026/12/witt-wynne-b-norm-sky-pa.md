Shipped 2026-12-12 by human `/prm` (merged together, as the task's `next:` asked).

- euclid_strong_lens_modeling_pipeline#147 (merge 7ee94dfd): the Witt–Wynne SIEP projection now *matches* the tracer's effective Einstein radius instead of copying it. A new `siep_einstein_radius_ratio(e)` gives f(e) in closed form, and `_matched_b_and_e` solves `b = b_tracer / f(e)` jointly with `e`. Median image-position error on the 56-model grid fell from 0.147 b to 0.089 b. `match_einstein_radius=False` restores the old behaviour. The position-angle frame is now labelled. This follows up Paul Schechter's report (Nov 2026) that `witt_wynne.csv` could not be reproduced.
- ECLIPSE_lens_catalogue#14 (merge 676cd514): a note on the site explaining the Witt–Wynne position-angle frame.

CI: euclid#147 GREEN (7 success, 1 named skip: Smoke Tests). ECLIPSE#14 GREEN (1 success). Neither PR closed an issue; the task had none (claim registered retroactively 2026-12-03).

Follow-up not done here: the regenerated Witt–Wynne files still need producing and uploading for the catalogue; the library home for the solver is `draft/refactor/autolens/witt_wynne_solver_library_home.md`.
