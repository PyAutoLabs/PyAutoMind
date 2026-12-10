# Results library p6 project results website

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
- autolens_assistant
- PyAutoCortex
Themes:
- results
- hpc
Difficulty: too-large
Autonomy: human-required
Priority: high
Status: formalised
Filed: 2026-12-09
Epic: results-library
Phase: 6
Consequence: judge
Witness: slice 6a — `python -m autofit.export site` over a fixture results index holding completed folder results, one zip-only result and one failed result writes a static site tree (one page per object and per search, a manifest, copied PNGs) in which the zip-only result's images are present, the failed result is listed with its state and reason, no file outside the PNG / summary allow-list is copied, and a second run with one result changed rewrites only that result's files
Review-minutes: 14
Unattended: needs-slicing
Lane: any

Phase 6 of the results-library epic (`draft/feature/autofit/results_library_epic.md`).
Phases 0–4 are merged and released; 5a/5b are merged; 5c (the DR1 census) is running
(`active/results_library_p5c_dr1_census.md`). Phase 6 does not depend on 5c and does
not touch 5d.

## Original request (verbatim)

2026-12-09, first message:

> Review how I am looking at and inspecting results for some of the science project.s At the moment, I have noticed a few patterns:
>
> 1) i am not interacting with the output folder of lens model fits too often, and often I have to ask Claude to download it so I can look at it in my pycharm.
>
> 2) Looking at it in Pycharm is often slow, as the folder distributes results in a distributed way. This is how its always been, albeit I did used to put all the fits and whatnot in old folder using aggregator stuff.
>
> I am wondering if we can make there a more first class interface between the raw output lens modeling results and a .html website (probably github repos) which are built on RAL and upload the results directly. Websites are easier to navigate, and they could be directly paired to each PyAutoCortex project. They are a more permenant history of the work and I can share with collaborator. I think the autolens assistant (and others) had project functionality for this kind of built in too.
>
> More generally, I am finding project folders hard to navigate in terms of working out what progress was made on a project. The factt trhe contents of something like results is not dated or chronological means it becoems a dump of info, and the large markdown files which are important for tracking progress and tasks are too word dense to actually get a concise summary of how insight formed. I can also image we try and have the html alongside results actually provide dated traceable updates of science analysis and conclusions and how insight was gained. I dont just want the huge info dump of stuff in each projct to go online, I want a means with which we translate experiments and results to gained understanding, with the html website the best place to store this in one place.
>
> Do a review and assess what would be possible.

2026-12-09, follow-up:

> could the results building be part of the lens modeling pipelines which run, so its a bit more live, to which may mix in with the autonomous lens modeling results task that is active? It would be good to avoid having to ask an agent to do this constantly after runs

The human then confirmed the active task meant is this epic, and said "Yes, file it".

## What the review found (2026-12-09)

Three read-only surveys of the five active projects, Cortex and the dashboard organs,
and the results tooling. Counts and sizes are from those surveys.

- One fit is about 20 MB and 43 files, five to seven folders below `output/` under a
  hash name, with an identical `<hash>.zip` beside it. The part worth looking at is
  5–9 ready-made PNGs in `image/`, `model.results`, `files/samples_summary.json` and
  `<hash>.status.json`: roughly 1–3 MB a fit (estimated, not measured per file).
- Scale: 9 to 62 lenses a project, 5–6 SLaM stages a lens. Fits on the laptop:
  `sdssj0946_subhalo_v2` 36, `stars_dm_slope_hst` 90, `euclid_detailed` 155 (zip-only,
  seven output roots), `slacs_bells_subhalo_grid` 352 (31 GB), `cowls_diana_v2` 0.
- The need has been met by hand three times, none reusable:
  `slacs_bells_subhalo_grid/results/inspection/mass_total_fits.html` (its 37 image
  links broke when the output moved to `output_pre_refactor_20261201/`),
  `Science/scratch/sdssj0946_v2_subhalo/make_page.py`, and
  `euclid_strong_lens_modeling_pipeline/scripts/tools/north_up_review_page.py`.
- No active project uses `Aggregator`, `AggregateImages` or `AggregateCSV`.
- `start-new-project` and `al_build_results_library` (autolens_assistant) scaffold the
  project and export CSVs and zips. Neither writes HTML.
- Nothing records findings. `wiki/project/state.md` is overwritten each session and
  mixes science with queue and job notes; journal pages run to 3,000 words; the
  Cortex ledger is dated but logs job events (`sdssj0946_subhalo_v2` has no `result`
  entry); no figure is tied to the claim it supports.
- `slacs_bells_subhalo_grid` has no row in `PyAutoCortex/projects.yaml`.

## Design

Two layers on one site.

1. **Fit browser (mechanical).** Built from the results index. Pages: project → object
   (lens) → pipeline stage → search; contact sheets of one stage across every object;
   model comparison by evidence across variants; a status column from the index's
   state classes and `library.yaml` completeness (gaps listed with their reason).
   `status.json` timestamps give date order and a "new since the last build" view.
   The builder **copies** the slim subset into the site tree. It never links into
   `output/`, so a refactor or a moved output root cannot break a published page.
2. **Findings timeline (judgment, human-gated).** A small record per finding: date,
   one-sentence claim, the searches or figure behind it, what it changed, and whether
   the human confirmed it. The site's front page is these records, newest first, each
   opening onto its evidence. Each publish also appends a factual, dated entry built
   from the campaign digest and the completeness report (for example "source_pix[2]
   finished for 61 of 62 lenses, 1 oom"), which needs no author.

## Constraints already ruled (do not reopen without the human)

- **F2 (2026-10-28):** the fit writes only `status.json` and identity. The site is
  built post-run from the index, never by the fit. Images come from `image/` or
  lazily from the result zip (phase 1b `ZipMember`); F7 keeps PNGs STORED, so this
  is cheap and covers zip-only output.
- **Epic boundary:** results-library owns post-run (the site export and the dated
  feed); hpc-campaign owns run time (the publish stage, and any in-progress view).
- **Cortex `AGENTS.md`:** "Never write a result or a lesson the human did not say."
  Agents may draft a finding in the project; only a confirmed one is shown as
  confirmed or reaches the ledger.
- **Cortex `pages_dashboard.yml`:** laptop paths and `projects/` are "not for a public
  site". Every active project is `visibility_stage: private` with `remote: none`.
- **Refused earlier** (`complete/archive/shelved/batch_science_lane.md`): a cron or
  courier or any persistent process on the RAL login node. Publishing is an ordinary
  scheduler job or nothing.
- **Decision 63:** assistants are public and must not learn the private Science tree.
  The builder is generic; private deployment settings stay in the project.
- **Phase 5 `hpc/sync` rule:** pull the index and `inspect/` only, never the whole
  `output/`. The site replaces most such pulls.

## Slices (issue one at a time, library first)

- **6a — site export (PyAutoFit, `autofit.export`).** COMPLETE 2026-12-09 — PyAutoFit#1836 merged (record complete/2026/12/results-site-export.md; stages follow run order, lens grouping via hook). `python -m autofit.export site`:
  from an index (and optional `library.yaml`), write the static site tree and a
  versioned manifest. Allow-list of copied files; reads folders and zips; incremental
  through the phase 3 row fingerprint; no network. The witness above is this slice.
  Lensing-specific pages (SLaM stage order, subhalo grid) come through a hook, as the
  COOLEST/FITS hooks do; no lensing science in PyAutoFit.
- **6b — publish stage (PyAutoFit, `autofit.campaign`; epic hpc-campaign).** COMPLETE 2026-12-09 — PyAutoFit#1838 merged (record complete/2026/12/campaign-publish-stage.md; also a plain `python -m autofit.export publish` for batch-script projects, and `publish.setup`). RAL/R2 still untested (6d). A stage
  kind in `campaign.yaml` that runs the export and an upload command `after:` each
  modelling stage, so no agent is asked after a run. The partition lint applies (CPU,
  never `gpu`). A failed publish never marks a modelling task failed.
- **6c — findings record and dated feed (PyAutoFit export + autolens_assistant
  project template).** COMPLETE 2026-12-09 — PyAutoFit#1840 + autolens_assistant#208 merged
  (record complete/2026/12/results-findings-feed.md). The record format, the front-page timeline, the automatic
  digest entry, and the confirmed / agent-draft distinction.
- **6d — hosting (human decisions; ECLIPSE_lens_catalogue is the precedent).** COMPLETE 2026-12-10 — pyauto_results_site#2 + #3 merged (record complete/2026/12/results-library-p6d-hosting.md); live at https://pyauto-results-site.pages.dev (Pages project name, not renameable). Ruled: new private bucket `pyauto-results` (prefix per project), bucket-scoped Object Read & Write token as rclone remote `r2results`, `pyauto-results-site.pages.dev` behind Access, code in new private repo `pyauto_results_site`; the three p6c findings went into sdssj0946 as agent drafts. One
  private site with a section per Cortex project: Cloudflare Pages, a private R2
  bucket behind a Pages Function, one login with an email allow-list. Not GitHub
  Pages: those sites are public on most plans and committed images bloat git (the
  ECLIPSE repo is 1.1 GB from thumbnails). Bucket, Access policy and the RAL upload
  token (write-only, one bucket) are the human's to create.
- **6e — organism wiring.** A seventh step in `al_build_results_library`; a site link
  on each Cortex board card; `hpc/sync` learns `publish` for projects that do not
  run through a campaign. **COMPLETE 2026-12-10** (PyAutoFit#1844 + #1845, autolens_assistant#209, PyAutoBrain#849, PyAutoCortex#113; record `complete/2026/12/results-site-6e.md`). With 6e, all of phase 6 is shipped.

## Pilot

`sdssj0946_subhalo_v2`: 36 fits, one lens, model comparison is the science, a
throwaway viewer to compare against and four journal pages to backfill findings from.
`slacs_bells_subhalo_grid` (352 fits, about 1 GB slim) is the scale test and needs its
Cortex row first.

- **Site grouping (2026-12-09, human, after the 6a pilot):** `SiteHook`'s default
  object order (`unique_tag` → `object_id` → `path_prefix`) stays. Projects whose
  `unique_tag` is a data variant (sdssj0946: `h25`, lens only in `path_prefix`) get
  lens grouping from a hook — the PyAutoLens SLaM hook slice or the project's own.

- **Findings home (2026-12-09, human, before 6c):** one file per finding in the project's
  `wiki/project/findings/` (agent drafts and confirmed alike); confirming one also writes a
  dated Cortex `result` entry (`cortex.py log --kind result`, on the human's ask) linking to
  the file. The site reads the files.

## Open, to settle before the slice that needs it

- ~~Can a RAL **compute** node upload to R2?~~ **Yes** (2026-12-10, job 421605 on
  euclid-ral-compute-10-2: list, put, get, delete all ok; rclone at /mnt/ral/jnightin/.rclone).
- Which active projects run through `autofit.campaign` and which through plain batch
  scripts (before 6b / 6e).
- The findings record: its home (`wiki/project/findings/` or the Cortex Log's
  `result` / `lesson` kinds with evidence links) and who may draft (before 6c).
- Updates while a fit is still running belong to hpc-campaign and are out of scope
  here.

<!-- formalised by the Intake (Conception) Agent on 2026-12-09 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/cb98593f-cb01-4098-a5de-a7546b136e6d/scratchpad/raw_prompt.md -->
