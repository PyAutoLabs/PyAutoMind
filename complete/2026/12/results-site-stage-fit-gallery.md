Results-library phase 6 follow-on, from the human's request on 2026-12-10. Each results-site stage page (`stages/<stage>.html`) is now a fit gallery, built for judging a stage's lens models at a glance.

- PyAutoFit#1842 (merged 423f3a0ca, closes #1841):
  - Each row is one object, in natural alphanumeric order: the contact image (`fit.png`) on the left, and on the right the log evidence, max log L and a median + 3σ table from the copied `samples_summary.json`.
  - Above `SiteHook.gallery_max_parameters` (default 30), a link to `model.results` replaces the table.
  - A result with no summary shows its state. Kept results read their summary back from the site, so incremental builds keep their tables.
  - Object pages link to the gallery ("All objects at this stage →", and "all objects →" on each stage heading).
  - Code: `autofit/export/site_html.py` (`sigma_table`, `gallery`, CSS) and `autofit/export/site.py` (`_contact_sheet`, `_natural`, `_summary_text`).
- Tests: `test_stage_fit_gallery` and `test_default_gallery_cap`; 71 export tests pass, and CI is green.
- The human checked it live on the sdssj0946_subhalo_v2 pilot, republished from the branch, and approved it.
- Possible follow-up, offered but not asked for: shorter parameter names (the last two segments). The shared-prefix trim rarely fires because `galaxies.` and `fields.` share nothing.

- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1842

## Original prompt

# Results site: a per-stage fit gallery with 3-sigma limits beside each lens

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- results
Difficulty: small
Autonomy: human-required
Priority: high
Status: active
Issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1841
Consequence: judge
Filed: 2026-12-10
Epic: results-library
Phase: 6

## Request (human, 2026-12-10, verbatim)

> It would be good at the project level (e.g. in the h25 folder) to have a button which takes us to the fit subplot of every lens based on a certain folder (e.g. mass[1]). This could be the fits for each lens in alpha numeric order, and on the right it could have the 3 sigma model.results or something, provided the model isnt too many parameters? This is the main information I use to assess if a lens model is ok

## What exists (found 2026-12-10 on the sdssj0946 pilot site)

- `autofit.export site` already writes one page per stage (`stages/<stage>-<hash>.html`, e.g. `mass_total[1]`), which shows each result's `image/fit.png` with the object name and state. The project index links to them. Nothing sits beside the image.
- Every copied `model.results` holds a `Summary (3.0 sigma limits):` block, about 15 lines for `mass_total[1]`, nested by model path. `samples_summary.json` is copied too, and it is the structured source to prefer over parsing text.

## Shape (to confirm at planning)

- On each stage page: one row per object, in alphanumeric order, with `fit.png` on the left and the 3-sigma table (median and limits per parameter) on the right. When there are more than N free parameters (N about 30, configurable), show only a link to the full `model.results`.
- A clear "fits for this stage" link from each object page (the "button in the h25 folder") and from the index.
- "Every lens" depends on the grouping. In sdssj0946 the objects are data variants (`h25`, `h25_rep1`) and the lens lives in `path_prefix`, so lens grouping comes from the SLaM hook ruling (p6 prompt, "Site grouping"). For slacs_bells_subhalo_grid each lens is an object.
- Generic PyAutoFit (no lensing): the table comes from the samples summary of any model.

Witness: on a site built from a fixture index with three objects in one stage, the stage page lists the objects alphanumerically, each `fit.png` beside a 3-sigma table matching its `model.results`. A model above the parameter cap shows the link instead of a table, and each object page links to the stage gallery.
