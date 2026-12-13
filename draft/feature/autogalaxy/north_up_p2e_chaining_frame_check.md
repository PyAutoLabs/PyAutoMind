# North-up phase 2e: chaining across frames raises even without adapt images (Result.sky_frame check)

Type: feature
Target: autogalaxy
Repos:
- PyAutoFit
- PyAutoGalaxy
- PyAutoLens
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Lane: any
Epic: active/north_up_imaging_staged.md (stage 1, phase 2, piece 2e; deferred from 2b ruling R2)
Filed: 2026-12-13
Witness: passing a north-up fit's `result.instance` / `result.model` priors into a fit on native-loaded data (and the reverse), with no adapt images, raises before the search starts; same-frame chaining (every existing SLaM script) is unchanged.

Gap left by 2b (PyAutoGalaxy#851, ruling R2 by the human 2026-12-13): 2b catches a cross-frame chain only when adapt images are passed (their frame is checked in `modify_before_fit`). Passing `result.instance` priors (e.g. SLaM source_lp -> light_lp) into a fit in the other frame passes no check, so the epic witness "chaining across frames raises" is only partly met.

Design to settle at pick-up: expose `Result.sky_frame` (from the result's analysis dataset), and find where results feed the next stage (SLaM passes `Result` objects; `af.Model` priors built from `result.instance` / `result.model` carry no frame). Options: tag priors/models created from a result with the source frame and check against the new analysis's tag in PyAutoFit at fit start; or a check in Galaxy/Lens `modify_before_fit` over results reachable from the model. Bare `af.Model.from_json` stays unchecked (2a ruling; phase 3 helper is the route).
