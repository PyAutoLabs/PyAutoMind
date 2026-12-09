- epic: results-library (phase 6a; map draft/feature/autofit/results_library_p6_project_results_website.md)
- summary: `python -m autofit.export site INDEX_DIR SITE [--library] [--title] [--hook] [--force]` builds a static,
  self-contained HTML site + versioned `site.json` from a results index (never updates it; F2). Pages: project
  (state counts, objects + status/problems/latest, completeness gaps with reasons, new since last build, stages in
  run order + object × stage grid), object, object×stage, search, per-stage contact sheet. Copies only an allow-list
  (image/*.png, model.results, samples_summary.json, status record) from folders or lazily from zips; never links
  into output/. Incremental via row_fingerprint + status/model.results/image listing/state/placement; write-if-changed.
  `SiteHook` for object/stage/variant grouping, stage order, contact image, extra object sections.
- rulings (human, 2026-12-09): default object grouping stays; lens grouping (sdssj0946 unique_tag = h25) comes from a
  hook. Stages follow run order (earliest result date) by default — added on request after the pilot.
- tests: witness first; 9 site tests; full suite 4455 passed. CI green.
- pilot: sdssj0946_subhalo_v2, 36 fits → 114 MB / 386 files, first build 41.6 s, warm 15–39 s (/mnt/c stats);
  site at Science/scratch/results_site_p6a/.
- built by a delegated Opus worker, reviewed in-session; stage-order follow-up in-session.
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1836

## Original prompt

# Results library 6a — static site export (`python -m autofit.export site`)

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- results
Difficulty: medium
Autonomy: human-required
Priority: high
Status: formalised
Filed: 2026-12-09
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1835
Epic: results-library
Phase: 6a
Consequence: judge
Witness: `python -m autofit.export site` over a fixture results index holding completed folder results, one zip-only result and one failed result writes a static site tree (one page per object and per search, a manifest, copied PNGs) in which the zip-only result's images are present, the failed result is listed with its state and reason, no file outside the PNG / summary allow-list is copied, and a second run with one result changed rewrites only that result's files
Review-minutes: 14
Unattended: no
Lane: any

Slice 6a of phase 6. The phase map, with the design, the review findings and the
rulings not to reopen, is `draft/feature/autofit/results_library_p6_project_results_website.md`
(never issued itself). Do not start 6b–6e from this prompt.

## Scope

Library-only, in PyAutoFit: a `site` command in `autofit.export`
(`python -m autofit.export site`) that takes a results index, and optionally a
`library.yaml`, and writes a static site tree plus a versioned manifest.

- Ruling F2 stands: the fit writes only `status.json` and identity; the site is built
  after the run from the index, never by the fit.
- The builder copies an allow-listed slim subset (the PNGs in `image/`,
  `model.results`, `samples_summary.json`, the status record) into the site tree. It
  never links into `output/`, so a moved output root cannot break a page.
- Reads results from folders and from zips (phase 1b lazy zip reads).
- Rebuilds are incremental through the phase 3 row fingerprint.
- No network and no upload. Hosting is slice 6d and is the human's.
- PyAutoFit stays free of lensing science: SLaM stage order and subhalo-grid pages
  arrive through a hook, as the COOLEST/FITS hooks do. Design the hook point; the
  PyAutoLens side is a later slice unless the plan shows it is a few lines.

Pages: project → object → pipeline stage → search; a contact sheet of one stage across
every object; a status column from the index's state classes, with completeness gaps
and their reasons when a `library.yaml` is given; date order from the `status.json`
timestamps.

Build the witness fixture test first. After the library tests pass, run the export once
against the laptop copy of `~/Science/Science/active/sdssj0946_subhalo_v2/output`
(read-only, 36 fits) into `Science/scratch/results_site_p6a/`, open it with opera-gx,
and report the site's size and build time. Stop at an open PR.

## Original request (verbatim, 2026-12-09)

> Use the start-dev skill for slice 6a of the results-library epic.
>
> The phase map is organs/PyAutoMind/draft/feature/autofit/results_library_p6_project_results_website.md.
> Read it in full first: it holds the human's request verbatim, the review findings,
> the design, the rulings that must not be reopened, and the five slices. The map
> itself is never issued. File slice 6a as its own child prompt beside it
> (Epic: results-library, Phase: 6a), then run start_dev on that child. Do not
> start 6b-6e.
>
> Slice 6a is library-only, in PyAutoFit: a `site` command in `autofit.export`
> (`python -m autofit.export site`) that takes a results index, and optionally a
> `library.yaml`, and writes a static site tree plus a versioned manifest.
>
> What is already decided:
> - Ruling F2 stands: the fit writes only status.json and identity. The site is
>   built after the run from the index, never by the fit.
> - The builder copies an allow-listed slim subset (the PNGs in image/,
>   model.results, samples_summary.json, the status record) into the site tree. It
>   never links into output/, so a moved output root cannot break a page.
> - It reads results from folders and from zips (the phase 1b lazy zip reads).
> - Rebuilds are incremental through the phase 3 row fingerprint.
> - No network and no upload in this slice. Hosting is slice 6d and is the human's.
> - PyAutoFit stays free of lensing science. SLaM stage order and subhalo-grid
>   pages arrive through a hook, as the COOLEST/FITS hooks do; design the hook
>   point, and leave the PyAutoLens side for a later slice unless the plan shows
>   it is a few lines.
>
> Pages wanted: project -> object -> pipeline stage -> search; a contact sheet of
> one stage across every object; a status column from the index's state classes,
> with completeness gaps and their reasons when a library.yaml is given; date
> order from the status.json timestamps.
>
> The witness is the `Witness:` line in the phase map (a fixture index with
> folder results, one zip-only result and one failed result). Build that fixture
> test first.
>
> Before planning, read how `autofit.export package` and `autofit.results` are
> laid out and follow their conventions (CLI shape, atomic writes, manifest and
> versioning). For the HTML, look at organs/PyAutoBrain/board/_theme.py and at
> lens/ECLIPSE_lens_catalogue/docs/site.js as precedents, and say in the plan
> which you follow and why. Check active.md for other PyAutoFit claims before
> proposing a branch.
>
> Present the plan and wait for my approval before editing. Stop at an open PR:
> no merge, and nothing left running to wait on CI. After the library tests pass,
> run the export once against the laptop copy of
> ~/Science/Science/active/sdssj0946_subhalo_v2/output (read-only, 36 fits) into
> Science/scratch/results_site_p6a/, open the result with opera-gx, and report
> the site's size and build time.
