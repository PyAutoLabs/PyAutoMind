# Data reduction, formalised around PyAutoReduce: research write-ups, maturity bars, a per-dataset record, an assistant, a first release and ecosystem induction

Type: feature
Target: PyAutoReduce
Themes:
- reduce
- release
Difficulty: too-large
Autonomy: human-required
Priority: normal
Status: campaign map: phases route through /start_dev one at a time; this file is never issued itself and nothing here is bulk-issued
Consequence: judge
Review-minutes: 30
Unattended: needs-slicing
Lane: any
Epic: data-reduction
Filed: 2026-12-12
Repos:
- PyAutoReduce
- autoreduce_workspace
- autolens_workspace
- autogalaxy_workspace
- autolens_workspace_test
- PyAutoMind
- PyAutoCortex
- PyAutoBrain
- PyAutoBroca
- autoreduce_assistant
- PyAutoHeart
- PyAutoHands
- PyAutoDNA
- PyAutoNerves
- PyAutoEyes
- PyAutoPulse
- PyAutoMemory
- PyAutoEars
- PyAutoGut
- PyAutoScientist
- pyautolabs.github.io
- autolens_assistant

## Brief

Data reduction with PyAutoReduce is about to become a large, repeated body of
work (HST ACS F814W and WFC3/IR F160W so far, with JWST, Keck, ALMA and Euclid
to follow). Today the knowledge it produces lives in two science projects'
journals and scripts, and nothing in the library or the workspace says which
reductions have been tested or how well. This epic formalises the process so
that the knowledge is retained, separates star-based reduction evidence from
lensing evidence, records how mature each reduction is, gives every reduced
dataset a two-file record, and ends with an assistant that only supports
reductions that have passed the star-residual bar.

The human's intent, 2026-12-12 (quotes verbatim):

- "we are going to do a hell of a lot of work like this over the next few
  months, and we need to formalise the process so that knowledge is
  retained."
- Research and the reasons for decisions belong in `autoreduce_workspace`:
  "priortize research and explanations of why we do things a certain way
  being the core purpose of start_here.py and anything else just being API
  stuff." One resource per instrument where the human can reduce, optimally,
  both a drizzled version and the individual exposures, see the optimal PSF
  and other methods, "and visually see the limitations of the mosaic".
- "PyAutoReduce and the autoreduce_workspace should not have autolens or
  autogalaxy as a dependency, they are purely going to use stars and standard
  data reduction things." Lensing findings belong in autogalaxy_workspace and
  autolens_workspace, as dedicated concise per-instrument scripts that link to
  autoreduce_workspace. "Separation of concerns is key."
- Build "science research -> autoreduce_workspace write up when polished"
  into the development workflow.
- Do not delete ALMA / Keck / JWST support, but have "a notion of what has
  undergone thorough research". Maturity has two bars: (1) "really good
  residuals on stars or other objects"; (2) "using it successfully in
  PyAutoLens (e.g. it passing lensing metrics)". Do not touch Euclid yet.
- Build an `autoreduce_assistant` that "should only support data reductions
  which are at the good residuals on stars maturity gate": general skills and
  papers always; instrument-specific skills only after that gate.
- A structured per-dataset record: "I should be able to open at most 2 files
  (one image, one text based) to understand how its data was reduced, how
  good the PSF fit to stars was, other steps and choices."
- Added after approval: "also link it to the Euclid DR1 FITS library epic on
  going to ensure .fits standards are part of PyAutoReduce". Read as the
  north-up imaging epic (`complete/2026/12/north-up-imaging-staged.md`, active.md slug
  `north-up-imaging-staged`, PyAutoArray#737), which grew out of
  `active/sky_orientation_euclid_dr1_and_library.md`. Phase 1b carries it.
- Added later the same day: "update plan to end with a PyAutoReduce release
  and formal induction into the whole PyAuto ecosystem". Phase 9 carries it
  and closes the epic.

## What already exists (surveyed 2026-12-12, four read-only Opus surveys)

### Library (PyAutoReduce origin/main at dbc6a7a)

- No PyAuto import anywhere under `autoreduce/`, `scripts/`,
  `test_autoreduce/`, `docs/`; `AGENTS.md:23-24` forbids it;
  `.github/workflows/main.yml:19` clones no PyAuto chain; `pyproject.toml`
  lists none. Only `prototypes/slacs1430_parity_fit.py`,
  `prototypes/b1938_lens_fit.py` and `prototypes/alma_g09v140_spike.py`
  import autolens. Wording still couples: `pyproject.toml:14` and
  `README.md:3` ("for PyAutoLens and PyAutoGalaxy");
  `docs/design/hst_acs_pipeline.md:423-426`, `keck_ao.md:63`, `alma.md:109`
  name a PyAutoLens fit as the acceptance test.
- `reduction.json` (`autoreduce/package/provenance.py`) already records
  software, the full TargetSpec, acquire (exposures, exposure_facts), align,
  drizzle, calibration, noise, psf, bad_pixel_policy, package, frames. The
  library writes no image and no human-readable report (no matplotlib
  anywhere).
- Nothing refits the PSF to individual stars; the design promised "fit
  residuals go into reduction.json" (`hst_acs_pipeline.md:279`).
  `autoreduce/validation/parity.py` has registration/parity statistics only.
- STScI library PSFs (STDPSF / STDPBF) are not implemented. The HST tier-2
  PSF is a stub (`psf/fallback.py:21-31`). The default PSF is the field-star
  ePSF on the mosaic.
- Frame products (`frame_products=True`) exist for HST, JWST, Keck; WFC3/IR
  frames run but have no validation. No formal maturity field exists
  anywhere; `docs/design/roadmap.md` marks WFC3, JWST, Keck, ALMA and surveys
  all "in progress".
- PyAutoReduce has never been released;
  `complete/2026/12/pyautoreduce-release-train.md` is filed
  and unstarted.
- Minor: `work/` drizzle intermediates stay inside the dataset folder
  (inferred from `pipeline.py:945`); `alma.md:105` cites a prototype file
  under the wrong name.

### Workspace (autoreduce_workspace main at 8e17282)

- 12 scripts import autolens, all try/except-guarded. Ten only call
  `al.Imaging.from_fits` and print a shape (`start_here.py:358-382`;
  `hst_acs/start_here.py:343-368`; `hst_acs/individual.py:359-382`;
  `hst_wfc3_ir/start_here.py:293-315`; `hst_wfc3_uvis/start_here.py:287-308`;
  `jwst_nircam/start_here.py:394-415`; `jwst_nircam/individual.py:282-306`;
  `jwst_nircam/multi_band.py:252-276`; `keck_nirc2/start_here.py:405-421`;
  `guides/output_contract.py:264-283`). `alma/start_here.py:448-488` and
  `alma/simulator.py:283-318` use `al.Interferometer.from_fits` +
  `al.TransformerNUFFT` for a dirty image. No autogalaxy import. Simulators
  build their injected arc in pure numpy. `requirements.txt` has only
  `pyautoreduce[hst]`.
- No script states a verdict on mosaic versus individual exposures for F814W
  (`hst_acs/individual.py:387-390`: "Which to use is a modeling decision").
  `hst_wfc3_ir` has only `start_here.py` and `step_by_step.py`: no
  individual, psf, dials or simulator script, and no statement that F160W
  needs individual exposures. No star-residual or mosaic-limitation figure
  exists in any script.
- Contradictory noise text: `hst_acs/start_here.py:223-232,270`,
  `guides/output_contract.py:75,126-127` and `keck_nirc2/start_here.py:416`
  still say the Casertano R factor is applied; `start_here.py`,
  `guides/noise_maps.py` and `hst_acs/dials.py` say the empirical calibration
  is the default.
- No maturity labels in `README.md`, `AGENTS.md` or `llms.txt`. Natural
  homes: the README "Find Your Examples" table (`README.md:19-27`),
  `llms.txt:24-31`, each folder README.
- Every `smoke_tests.txt` entry is commented out (archive network + heavy
  stacks). No small reduced dataset is committed; `.gitignore:12-15` bans
  FITS. `AGENTS.md:21-22` cites a `notebooks/` folder that does not exist.
  `guides/output_contract.py:240` reads `manifest_version` while
  `hst_acs/individual.py:166` reads `version`.

### Science projects

- A = `Science/complete/reduce_hst_f814w` (ACS F814W; SLACS 0946, 1430,
  0252). B = `Science/development/reduce_hst_f160w` (WFC3/IR F160W; same
  lenses).
- F814W settled recipe: PyAutoReduce defaults (0.05", pixfrac 0.8, square,
  driz_cr, default bits) with `noise_calibration="empirical"` (k = 1.134 /
  1.167 / 1.099; PyAutoReduce#86). No formal PSF default was made. Held-out
  bright-star chi-squared: focus-matched STDPBF library 5.02 / 13.61 / 8.12,
  legacy 10.8 / 18.2 / 17.8, STARRED 9.8 / 14.2 / 39.9. Route A ePSF: 34-61%
  flat pedestal, excluded until fixed. Star test T7: drizzled/native residual
  0.64-0.72, so drizzling helps F814W stars. Exposure-level modelling of
  F814W was never run. The 1430 PSF misfit (13.6) is present in single
  exposures too. Lens evidence: 0946 subhalo dlogZ 84.3 (empirical) / 81.1
  (STDPBF), reseed scatter ~12; Einstein radius within 0.5%. Open: formal PSF
  default, the 1430 core excess (central chi-squared 1.54 against 0.44), blur
  test 422307.
- F160W: 1.31 pixels per PSF FWHM. Star core RMS 0.8% of peak on the
  exposures against 3.6-5.0% on every drizzle from 0.065" to 0.13". STDPSF
  library drizzled at the lens (FWHM 0.175-0.184") beats route A
  (0.26-0.31") by 4-7 times in chi-squared on stars. Registration ~0.1
  native pixel rms. `MDRIZSKY` holds 0.00-0.10 e-/s against a true sky of
  0.44-0.54 e-/s. driz_cr clips 1-2 core pixels of bright stars.
  Exposure-level route (`scripts/flt_imaging.py`, registration fitted with
  the lens centre pinned) gives lens cores of 0.6-1.2% of peak, 1.7-3.0
  sigma. No mass slope or subhalo result at exposure level yet.
- B's `wiki/project/handoff_pyautoreduce.md` is the only handoff file; A has
  none (its lessons are in a wrap-up journal). Unfiled from B: B3 (TweakReg
  trigger not wired; draft exists), B4 (IR driz_cr clips star cores; draft
  exists), L1 (exposure-level modelling requirements; draft exists), F2-F6
  (not drafted), B5 (minor). From A's wrap-up: STDPBF route, grid-centre
  option, QA checks: proposals with no filing. A's `state.md` is stale (lists
  merged bugs as not started).
- Prototype scripts to promote (none import PyAuto unless noted): B
  `scripts/stdpsf_drizzled.py` (270 lines), `star_aliasing_test.py` (295),
  `star_registration_test.py` (107), `flt_imaging.py` (280; lazily imports
  autolens in its loader); A `scripts/stdpbf_focus.py` (270),
  `stdpbf_pert.py` (186), `t6_psf_routes.py` (282, held-out-star
  chi-squared), `t7_native_vs_drizzled.py` (164).
- Star-only figures and tables: B `results/report/aliasing_report.pdf`,
  `results/figures/aliasing_star_test.png`, `star_concentration.png`,
  `psf_0946.png`, `noise_blocks.png`, `results/tables/aliasing/*.csv`; A
  `results/tables/psf_routes/residual_stacks.png`,
  `results/figures/t1_noise.png`, `t3_bits.png`.
- Provenance today: the F160W 1430 modelling dataset needs five sources to
  reconstruct (a `provenance.json`, a `reduction.json`, a `stdpsf.json`, a
  journal, a build script). No QA image in any dataset folder.

### Machinery

- Cortex: both projects are registered on origin/main
  (`projects.yaml:576-599`), both `status: active`, both
  `assistant: autolens_assistant`, both `local_path` under `development/`.
  The F814W folder is in `complete/`; its ledger still lists wave 2 runs as
  open. No Cortex or Brain step prompts a write-up.
- Closest ladder precedent: Brain `skills/sampler_pipeline/reference.md`
  (ingest, prototype, profile, promote, with one human gate). Closest
  registry precedent: PyAutoPulse `decisions.yaml` (human-only decisions with
  linked pages) generating `PyAutoArray/autoarray/config/setup_rules.yaml`;
  the samplers faculty's explicit promotion criteria; Heart's STALE status
  for expired evidence.
- Assistants: the Clone Agent's `lightweight-seed` is the only live birth
  mode (`organs/PyAutoBrain/agents/conductors/clone/`); its `DOMAIN_NOUNS`
  table has no reduction entry. Skills are published by
  `organs/PyAutoBrain/bin/project_discovery.py:68-110` with no gating of any
  kind. Registration: `organs/PyAutoMind/repos.yaml` (`category: assistant`),
  `PyAutoBroca/assistants.json`, the Cortex `assistant:` field.
- Downstream homes for lensing-side examples:
  `autolens_workspace/scripts/imaging/data_preparation/` and the same folder
  in `autogalaxy_workspace`. Per-dataset precedent:
  `autolens_workspace/dataset/multi_galaxy/sdssj1011+0143/` (README.md,
  info.json, prep.py).
- Mind: no PyAutoReduce epic existed before this one. Related prompts are
  listed below.

## Design rules

- **R1. Evidence is split by what it needs.** Star and blank-sky evidence
  lives in PyAutoReduce and autoreduce_workspace. Anything that needs a lens
  or galaxy fit lives downstream (autolens_workspace / autogalaxy_workspace
  `scripts/imaging/data_preparation/`, or a Cortex project), one concise
  script per instrument that links back to autoreduce_workspace.
- **R2. No PyAuto modelling imports.** The PyAutoReduce library never
  imports autolens, autogalaxy, autoarray or autofit; `autonerves` is its one
  PyAuto dependency, by the D4 ruling. autoreduce_workspace never imports
  autolens, autogalaxy or autofit, and may use autoarray to load and inspect
  the products (amended 2026-12-12, below). A CI check in each repo enforces
  its own list.
  **Amended 2026-12-12 by the human** ("ok I support your plan", on the
  proposal: library free of all four; workspace allowed autoarray). Why:
  the human's own rule named only autolens and autogalaxy; autoarray's base
  install is autonerves plus astropy, scipy, matplotlib, scikit-image,
  scikit-learn, dill, decorator and tqdm, with no lensing; and
  `aa.Imaging.from_fits(..., orientation="wcs")` in each workspace script
  checks every product against the north-up import (phase 1b's consumer
  side), while `aa.Interferometer` + `aa.TransformerNUFFT` keep the ALMA
  dirty images. The library stays free so its dependencies, CI and release
  order do not change.
- **R3. One maturity record, shipped inside the PyAutoReduce package.** Row
  key: instrument x filter x product, product in {mosaic, exposures}. Each
  row carries bar 1 and bar 2, each with a status (unresearched |
  in_research | passed | failed), a date and an evidence link. "failed" is a
  finding (F160W mosaic fails bar 1) and is surfaced, not hidden. Every other
  surface (workspace README status column, folder READMEs, llms.txt, the
  per-dataset report, assistant skill gating) reads this record and is
  generated from it; none is edited by hand.
- **R4. A bar's verdict is the human's,** recorded with its evidence (the
  Pulse `decisions.yaml` pattern). Metrics are fixed and measured by library
  code; thresholds are not automatic at this stage (two data points exist).
- **R5. Bar 1 is measured by the library's own star tests** (phase 4), so it
  is measured the same way for every instrument and lands in every dataset's
  record.
- **R6. Each reduced dataset folder holds `reduction.json`** (machine record,
  exists) plus two human files generated from it: `reduction.png` and
  `reduction.md`. A dataset comes from one call and one record; composites
  assembled from several folders are what this replaces.
- **R7. Nothing is deleted.** Unresearched instruments keep their code and
  scripts and gain a status.
- **R8. FITS products follow the north-up imaging epic's contract** (phase
  1b).

## Decisions (D1-D4 ruled)

- **D1. When does a bar count as passed? RULED 2026-12-12: strict.** The
  human, on the recommendation below: "tihs is good". Recommended (now the rule): only when code
  on PyAutoReduce main reproduces the result through the autoreduce_workspace
  script (strict). On that rule nothing has a tick today and F160W exposures
  is nearest. Alternative: count project-script results (ticks F160W
  exposures now, but the workspace would describe a reduction users cannot
  run). Note for the ruling: PyAutoReduce has never been released, so
  "released code" cannot be the test until
  `complete/2026/12/pyautoreduce-release-train.md` ships; the
  recommendation therefore says "main", and the assistant going public should
  wait for a release. Blocks: phase 2 starting values, phase 8 gating.
  Follow-up: once phase 9a has shipped the first release, phase 9b puts to
  the human whether the test tightens from "code on PyAutoReduce main" to
  "released code".
- **D2. Commit a small star-stamp evidence dataset? RULED 2026-12-12: yes.**
  The human: "yes do this". Commit a small
  star-stamp evidence dataset per researched instrument to
  autoreduce_workspace (a few hundred KB), reversing the `.gitignore` FITS
  ban for that folder, so star-residual sections run offline and in smoke
  tests. Recommended: yes. Blocks: phase 7.
- **D3. F814W individual exposures: write up as untested, or run a research
  wave first? RULED 2026-12-12 (below).** The evidence does not show exposures are better for
  F814W (T7: drizzling helps stars, 0.64-0.72); B's project expects a gain in
  lens cores but nobody measured it. Recommended: write up as "mosaic
  validated on stars to the level stated; exposures untested", and open a
  Cortex research wave separately. Blocks: phase 7 (F814W text).
  **RULED 2026-12-12: the recommendation.** The human: "yes do ecommended
  … This will act as a good example of us using the system we build in this
  task". So phase 7 writes F814W as "mosaic validated on stars to the level
  stated; exposures untested", and the F814W exposures research wave is filed
  as its own prompt
  (`draft/research/autoreduce/f814w_exposures_research_wave.md`), run as a
  worked example of the research ladder (phase 3) and the library star tests
  (phase 4) once they exist.
- **D4. Does PyAutoReduce adopt PyAutoNerves? RULED 2026-12-12.** The
  human: "yes reduce uses nerves". Decision: PyAutoReduce and
  autoreduce_workspace adopt `autonerves` for layered config, the workspace
  version handshake and test_mode. What was weighed: the human's separation
  rule names autolens and autogalaxy, and R2 also lists autoarray and
  autofit, but none of them names autonerves; for, one config /
  version-handshake / test-mode convention across every workspace, which the
  Heart smoke runner already speaks; against, PyAutoReduce's base install was
  PyAuto-free and its CI cloned no PyAuto chain. (The session had recommended
  deciding at the 9b census.) Consequences:
  - (a) Phase 1's library import check bans autolens, autogalaxy, autoarray
    and autofit, and permits autonerves (the workspace check permits
    autoarray too: R2 as amended 2026-12-12).
  - (b) `autonerves` becomes a declared dependency of `pyautoreduce`, so
    PyAutoReduce's CI installs or clones PyAutoNerves, and the release order
    in phase 9a places PyAutoReduce after PyAutoNerves.
  - (c) The adoption itself (config layout, version handshake between the
    workspace and the library, test_mode for smoke runs) is the Nerves row of
    phase 9b. If phase 7's smoke-test entries need test_mode before then,
    that part is pulled forward as its own prompt at that point; that is not
    decided now.
  - (d) The "What already exists" facts that PyAutoReduce's base install is
    PyAuto-free and its CI clones no PyAuto chain are true today and change
    when the adoption lands.

## Proposed starting values for the maturity record (proposed, not ruled)

Under D1-strict, for the human to rule row by row in phase 2:

| Instrument x filter x product | Bar 1 (stars) | Bar 2 (lensing) |
|---|---|---|
| ACS F814W mosaic | in_research (library has no library-PSF route; 1430 misfit open) | in_research (0946 subhalo recovered; PSF default and core excess open) |
| ACS F814W exposures | unresearched | unresearched |
| WFC3/IR F160W mosaic | failed | failed ("not for publication" by the project's own words) |
| WFC3/IR F160W exposures | in_research (passes with project scripts: 0.8% core RMS; not yet with library code) | in_research |
| WFC3/UVIS, NIRCam, NIRC2, ALMA, surveys | unresearched | unresearched |
| Euclid | out of scope, no row yet | out of scope |

## Phase map

One prompt per phase; each routes through /start_dev on its own, library
first where a phase spans library and workspace. This ledger is never issued.
Phases 0, 1, 1b, 2, 3 and 4 have no dependency on each other and can run in
parallel; 5 needs 4; 6 needs 4; 7 needs 1, 2, 5, 6 and rulings D2, D3; 8
needs 2, 7 and ruling D1; 9 (9a, then 9b) needs 1, 1b, 2, 4, 5, 6, 7 and 8,
and is the last phase: it closes the epic.

- **Phase 0, close the loop on the two finished projects** (maintenance,
  small): file every unfiled finding from B's handoff and A's wrap-up
  through intake (mapping F2, F3, F4, B3, B4 to phase 6 and F5 to phase 4
  instead of duplicating), write A's missing handoff file, fix the Cortex rows and
  refresh A's stale `state.md`. **DONE 2026-12-12** (PyAutoMind#635,
  PyAutoCortex#115); record `complete/2026/12/data-reduction-p0-close-the-loop.md`.
  Depends on nothing. Witness: every handoff row and wrap-up item has a
  prompt, issue or phase against it in this ledger, and the `cortex` drift
  check is clean for both projects.
- **Phase 1, separation** (refactor, medium): move the three autolens
  prototypes to autolens_workspace_test, reword the coupling text, replace
  the twelve workspace autolens blocks with autoarray (R2 as amended), add
  import checks in both repos' CI, fix the noise-text, notebooks and manifest-key
  inconsistencies. **DONE 2026-12-12** (PyAutoReduce#104,
  autoreduce_workspace#12, autolens_workspace_test#389); record
  `complete/2026/12/data-reduction-p1-separation.md`. Depends on
  nothing. Witness: the import grep returns nothing (all four in the library; autolens, autogalaxy and autofit in the workspace), the new
  tests enforce it, and the changed scripts print the same facts on a cached
  reduction.
- **Phase 1b, FITS output standard linked to `north-up-imaging-staged`**
  (feature, medium): write PyAutoReduce's FITS contract (north-up mosaics,
  declared detector-frame products, `PYROWS` decision), a pure-astropy
  conformance test and a downstream `orientation="wcs"` test in
  autoreduce_workspace, frame facts in
  `reduction.json`, the legacy `rot90` trap, and the reciprocal link.
  **DONE 2026-12-12** (PyAutoReduce#105,
  autoreduce_workspace#13); record `complete/2026/12/data-reduction-p1b-fits-contract.md`.
  Depends on nothing in this epic; coordinates with north-up and
  joint-inversion 1c. Witness: conformance passes for ACS, WFC3/UVIS and
  WFC3/IR mosaics, the downstream load recovers the known star within a
  pixel, and the contract doc and north-up ledger cite each other.
- **Phase 2, the maturity record** (feature, small):
  `autoreduce/maturity.yaml`, a reader, a schema test, decision pages, a
  generator with `--check` for the workspace status surfaces, seeded with the
  proposed values above, retiring the roadmap's "in progress" headers. Prompt
  **DONE 2026-12-13**; record `complete/2026/12/data-reduction-p2-maturity-record.md`
  (PyAutoReduce#106, PRs PyAutoReduce#107, autoreduce_workspace#14). The schema
  depends on nothing; the starting values need D1. Witness: the record
  validates, the surfaces regenerate and `--check` passes, and an
  unresearched folder README says so in one sentence.
- **Phase 3, the research ladder** (feature, medium): a Brain skill (research
  -> handoff -> promote -> write-up -> gate), a Cortex `writeup:` field with
  retire and drift-check warnings, the handoff template in the project birth
  template, the `reduce_<instrument>_<filter>` naming rule.
  **DONE 2026-12-21** (PyAutoCortex#117, PyAutoBrain#893); record
  `complete/2026/12/reduction-research-ladder.md`. Depends
  on nothing (its dry-run witness reads cleanly once phase 0 is done).
  Witness: a dry run on `reduce_hst_f160w` routes every handoff row and
  `cortex` warns on a fixture project with no handoff.
- **Phase 4, star tests in the library** (feature, large): star aliasing
  test, held-out-star chi-squared, native against drizzled ratio, pixels per
  FWHM, written into `reduction.json`, with synthetic unit tests and a
  real-data control. Prompt
  **DONE 2026-12-13** (PyAutoReduce#109, #110; folded #97); record
  `complete/2026/12/data-reduction-p4-star-tests.md`. Depends on
  nothing. Witness: unit tests pass with no heavy stack and the integration
  run reproduces the projects' numbers within scatter or explains the
  difference.
- **Phase 5, the per-dataset record** (feature, medium): `reduction.png` and
  `reduction.md` generated from `reduction.json`, `autoreduce.report(path)`,
  the pair for frame products, `work/` cleaned up or documented,
  `guides/output_contract.py` rewritten. Prompt
  `complete/2026/12/data-reduction-p5-dataset-record.md`; **DONE 2026-12-13** (PyAutoReduce#116, autoreduce_workspace#16). Needs
  phase 4. Witness: for one ACS and one WFC3/IR reduction a reader of the
  two files alone answers the listed questions, and an older dataset
  regenerates.
- **Phase 6, promote the validated routes** (feature, too-large; slice at
  pick-up, one PR each): 6a STScI library PSF backend, 6b per-exposure sky,
  6c WFC3/IR exposure-level product, 6d lens-centring check (existing prompt
  `complete/2026/12/data-reduction-p6d-centring.md`,
  adopted as a member), 6e alignment refinement and IR cosmic-ray handling.
  Prompt `complete/2026/12/data-reduction-p6-promote-routes.md`.
  Needs phase 4. Witness per slice: the phase-4 star tests on the projects'
  data match or beat the project-script numbers.
- **Phase 7, the research write-ups** (docs, large): rewrite
  `hst_acs/start_here.py` and `hst_wfc3_ir/start_here.py` as research
  write-ups, move API detail to the other scripts, make the top-level
  `start_here.py` the map, add the downstream lensing scripts, and (if D2 is
  yes) the star-stamp dataset and smoke entries. Prompt
  `draft/docs/autoreduce_workspace/data_reduction_p7_research_writeups.md`.
  Needs phases 1, 2, 5, 6 and rulings D2, D3. Witness: a reader of each
  `start_here.py` alone can say whether to drizzle and why, both run end to
  end on library code.
- **Phase 8, autoreduce_assistant** (feature, large, human-required): birth
  through the Clone Agent's `lightweight-seed`, general `ar_` skills and a
  literature wiki, instrument skills gated by `requires_maturity:` in
  `project_discovery.py`, registration in Mind and Cortex (Broca moved to 9b).
  **DONE 2026-12-21**; record `complete/2026/12/autoreduce-assistant.md`.
  Needs phases 2, 7 and ruling D1. Witness: discovery publishes exactly the
  general skills plus the passed-row instrument skills, a fixture flip
  publishes or hides the matching skill, and the assistant answers "should I
  drizzle F160W?" from the record. The assistant is born private; it goes
  public in phase 9b.
- **Phase 9a, release-train wiring and the first PyAutoReduce release**
  (release, medium): the existing prompt
  `complete/2026/12/pyautoreduce-release-train.md` (filed
  2026-08-24), adopted as a member. Its blocker PyAutoReduce#71 (PyPI name)
  has shipped; at pick-up it re-surveys PyAutoHands against the CTI
  release-train record (`complete/2026/11/cti-release-train-wiring.md`).
  The human's answers in it stand (nightly cadence, family date version,
  PyPI token from the Jammy2211 account then narrowed). The first live
  publish is a human step: the first upload needs the human at the keyboard
  for the PyPI token. Needs phases 1, 1b, 2, 4, 5, 6, 7 and 8. Witness (its
  "Done when"): a `pyautoreduce` release runs end to end through
  `release.yml`, TestPyPI then live, with a family-shaped `YYYY.M.D.N`
  version, and every omission from the release machinery is commented.
- **Phase 9b, ecosystem induction** (release, too-large, human-required;
  slice at pick-up, one organ or surface per slice): a census of every organ
  and surface that enumerates libraries, workspaces or assistants, written
  as a table in this ledger, then one slice per organ or surface (Mind,
  Hands, Heart, DNA, Nerves (adoption, ruled D4), Eyes, Pulse, Insight as a deliberate
  omission, Memory, Ears, Broca, Gut, Cortex, Brain, public front doors,
  downstream pointers), autoreduce_assistant going public, the D1
  follow-up, and the close-out. Prompt
  `draft/release/pyautoreduce/data_reduction_p9b_ecosystem_induction.md`.
  Needs 9a. Witness: `pip install pyautoreduce` installs a family-shaped
  date version and the nightly includes the repo; Heart's readiness verdict
  covers the library and its workspace; the census table has one row per
  organ and surface, each "inducted" with its PR or "deliberately omitted"
  with the reason; autoreduce_assistant is public with its Heart newborn
  legs passed.

## Finding mapping for phase 0

Findings from the two projects that later phases cover are mapped here rather
than filed again: F2 (library PSF route) -> phase 6a; F3 (exposure-level
product) -> phase 6c; F4 (per-exposure sky) -> phase 6b; F5 (star aliasing
test) -> phase 4; B3 (TweakReg trigger not wired) and B4 (IR driz_cr clips
star cores) -> phase 6e, which owns the fix for both, so phase 0 files no
duplicate prompt for either.

Completed by phase 0 (PyAutoMind#635, 2026-12-12). Every row of B's
`Science/development/reduce_hst_f160w/wiki/project/handoff_pyautoreduce.md`
and every numbered item of A's
`Science/complete/reduce_hst_f814w/wiki/project/2026-12-12-wrap-up-lessons-for-pyautoreduce.md`
(written up as A's `wiki/project/handoff_pyautoreduce.md`, ids A1-A13) has
one route. "New prompt" rows were filed through intake by phase 0.

### B = reduce_hst_f160w handoff

| Id | Finding | Route |
|---|---|---|
| B1 | `TargetSpec.final_scale` defaulted to 0.05" for WFC3/IR | fixed, PyAutoReduce#100 / #101 (`complete/2026/12/targetspec-final-scale.md`) |
| B2 | Route A star selection on WFC3/IR | PyAutoReduce#97, fixed in phase 4a (PyAutoReduce#109) |
| B3 | TweakReg trigger not wired | phase 6e |
| B4 | IR driz_cr clips star cores | phase 6e |
| B5 | `final_scale_source` written only by `reduce_target` | shipped 2026-12-20, PyAutoReduce#155 (record `complete/2026/12/pyautoreduce-final-scale-source-is-recorded-only.md`) |
| F1 | Lens-centring check | phase 6d (`complete/2026/12/data-reduction-p6d-centring.md`) |
| F2 | Library PSF route for WFC3/IR | phase 6a |
| F3 | Exposure-level product | phase 6c |
| F4 | Per-exposure sky | phase 6b |
| F5 | Star aliasing test | phase 4 |
| F6 | Detector-angle weight test for IR | new prompt `draft/feature/autoreduce/pyautoreduce_run_the_detector_angle_weight_test.md` |
| L1 | Shared source across exposures | new prompt in the `joint-inversion` epic (human, 2026-12-12): `draft/feature/autoarray/joint_inversion_requirements_from_wfc3_ir_f160w.md` |
| L2 | Fit registration with the lens centre pinned | as L1 (same prompt) |
| L3 | 4x library PSF, deboxed; rotated non-square pixels | as L1 (same prompt) |
| guidance | The "autoreduce_assistant: guidance and checks" bullets | phase 8 (its prompt names them as the first general content) |

### A = reduce_hst_f814w wrap-up

| Id | Finding | Route |
|---|---|---|
| A1 | Focus-matched STScI library PSF (STDPBF) route | phase 6a |
| A2 | ePSF star-stamp background | fixed, PyAutoReduce#98 (`complete/2026/12/epsf-local-background.md`) |
| A3 | Sky pedestal in the Poisson term | fixed, PyAutoReduce#95 (`complete/2026/12/residual-sky-pedestal-noise.md`) |
| A4 | Provenance in `reduction.json` | fixed, PyAutoReduce#93 (`complete/2026/12/record-calibration-state.md`); the "drizzle grid used" tail -> phase 5 |
| A5 | Detector-column weight stripes | fixed, PyAutoReduce#91 (`complete/2026/12/local-weight-deficit-detector-angle.md`) |
| A6 | Output grid centre option | **merged 2026-12-27** (PyAutoReduce#165), record `complete/2026/12/reduce-optional-output-grid-centre.md` |
| A7 | Held-out-star chi-squared per PSF route | phase 4 |
| A8 | Blank-sky statistics | phase 5 |
| A9 | Comparison against a reference dataset | new prompt `draft/feature/autoreduce/pyautoreduce_compare_a_reduction_against_a_refer.md` |
| A10 | Residual diagnostics on a model fit (needs a lens fit, R1) | new prompt `draft/feature/autolens_workspace/autolens_workspace_data_preparation_residual_dia.md` |
| A11 | Compare evidence only on identical data and noise | phase 8 |
| A12 | Reseed run as the yardstick for dlogZ scatter | phase 8 |
| A13 | Operational traps | phase 8 |
| (noise) | Empirical noise calibration | fixed, PyAutoReduce#85 / PR #86 (`complete/2026/12/noise-empirical-calibration.md`) |

Not routed by phase 0, on purpose: A's "Deferred until after the
formalisation" list (runs 421147 and 422307, exposure-level F814W modelling,
which is D3's question, and the formal PSF default) and retiring either Cortex
project. Both wait on the human.

## Linked epics

- **`north-up-imaging-staged`** (`complete/2026/12/north-up-imaging-staged.md`,
  PyAutoArray#737): phase 1b of this epic is the producer side of its FITS
  contract. PyAutoReduce writes the north-up FITS that the
  `orientation="wcs"` import consumes; frame products are in the detector
  frame and need an agreed declaration.
- **`joint-inversion`** (`draft/feature/autoarray/joint_inversion_epic.md`):
  its phase 1c (`complete/2026/12/frames-manifest-jacobian.md`,
  the frames manifest Jacobian and roll) stays in that epic and is cited by
  phases 1b and 6c here.
- **`cti-upkeep`** (`draft/maintenance/autocti/cti_upkeep_epic.md`): the
  precedent for phase 9. Its phase 1 "release-train wiring + first modern
  release" (record `complete/2026/11/cti-release-train-wiring.md`) and its
  later phases (integration parity, profiling birth, figures / assistant /
  docs currency) wired a sixth library through Hands LIB_PROJECTS /
  release.yml / python_matrix / pre_build / COLAB_PROJECTS, Nerves
  setup_colab, Heart release_gate + integrate / validation / docs-build
  rows, wiki-currency and the release dispatch.

## Related prompts (not moved or re-filed)

- `complete/2026/12/data-reduction-p6d-centring.md`:
  lens-centring check; adopted as member phase 6d (`Epic: data-reduction`,
  `Phase: 6d`).
- `complete/2026/12/frames-manifest-jacobian.md`:
  member of `joint-inversion` (phase 1c); cited by 1b and 6c.
- `complete/2026/12/pyautoreduce-release-train.md`: adopted as
  member phase 9a (`Epic: data-reduction`, `Phase: 9a`); gates the assistant
  going public (see D1 and phase 9b).
- `draft/research/pyautoreduce/legacy_flux_scale_parity.md`: related, low
  priority.
- PyAutoReduce#97 (route A star selection): folded into phase 4 and fixed by
  PyAutoReduce#109; record `complete/2026/12/route-a-star-selection-wfc3-ir.md`.
- `complete/2026/12/north-up-imaging-staged.md`: linked epic (phase 1b); a reciprocal
  "Linked epics" line was added.
- `active/sky_orientation_euclid_dr1_and_library.md`: origin of the north-up
  epic; cited, not edited.

## Log

- 2026-12-12: FILED from a Fable planning session with four Opus read-only
  surveys (library, workspace, science projects, machinery). Design rules
  R1-R8 approved by the human; D1-D3 open; ten phase prompts filed (0, 1,
  1b, 2, 3, 4, 5, 6, 7, 8) and the lens-centring prompt adopted as 6d.
  Nothing started.
- 2026-12-12: phase 9 added on the human's instruction ("update plan to end
  with a PyAutoReduce release and formal induction into the whole PyAuto
  ecosystem"). The existing release-induction prompt was adopted as 9a and a
  new 9b prompt (ecosystem induction) was filed; open decision D4 (PyAutoNerves)
  added; B3 and B4 mapped to phase 6e. Nothing started.
- 2026-12-12: D4 RULED by the human ("yes reduce uses nerves"):
  PyAutoReduce and autoreduce_workspace adopt `autonerves`. R2 now names
  autonerves as the one permitted PyAuto dependency; consequences recorded
  under D4; phase 1, 9a and 9b prompts updated. D1-D3 stay open. Nothing
  started.
- 2026-12-12: phase 0 (PyAutoMind#635): finding mapping completed for every
  row of B's handoff and A's wrap-up; six new prompts filed through intake
  (B5, F6, A6, A9, A10, and L1-L3 into `joint-inversion`). D1-D3 stay open.
- 2026-12-12: phase 0 DONE (PyAutoMind#635 closed, PyAutoCortex#115 merged).
  `cortex drift` clean for reduce_hst_f160w; reduce_hst_f814w keeps
  `category_status` while the human keeps it active until 421147 and 422307
  finish.
- 2026-12-12: D1, D2, D3 RULED by the human, each as recommended (D1 "tihs
  is good"; D2 "yes do this"; D3 "yes do ecommended", with the F814W
  exposures research wave as a worked example of the system this epic
  builds). Phase 1 and 1b started next.
- 2026-12-12: R2 AMENDED by the human ("ok I support your plan"): the
  PyAutoReduce library stays free of autolens, autogalaxy, autoarray and
  autofit; autoreduce_workspace may use autoarray (still not autolens,
  autogalaxy or autofit). Phase 1 and 1b prompts updated; phase 1b's
  downstream load test moves to autoreduce_workspace.
- 2026-12-12: phase 1 / 1b review decisions, the human ("Yes, all three", on
  the session's recommendations): (1) keep the `reduce_parity` OPTIONAL-DEP
  entry in autolens_workspace_test `config/build/no_run.yaml` for the moved
  prototypes until phase 7's downstream scripts replace them; (2) merge
  autoreduce_workspace#12 now, its `orientation="wcs"` loads needing the next
  PyAutoArray release (release gate carried on the Mind row); (3) phase 1b's
  NIRC2 finding (mosaic header claims north-up, pixels unrotated) filed as
  `draft/bug/autoreduce/pyautoreduce_keck_nirc2_mosaics_are_not_north.md`
  (phase 6); SDSS cutouts keep the survey's scan-aligned frame, colour
  context only, no action.
- 2026-12-12: phases 1 and 1b DONE. PyAutoReduce#104, #105 (which also
  fixed main's red tests), autoreduce_workspace#12, #13 and
  autolens_workspace_test#389 merged. Open from them: the PyAutoArray
  release gate on the workspace loads; the NIRC2 bug (phase 6).
- 2026-12-13: phase 2 SHIPPED to PRs (PyAutoReduce#107, autoreduce_workspace#14;
  issue PyAutoReduce#106), awaiting /prm. The human ruled all nine seeded rows
  as proposed ("Rule all as seeded"); decision pages for the F814W mosaic, F160W
  mosaic and F160W exposures. F160W evidence cites the PyAutoReduce#97 comment
  (no Cortex ledger yet): follow-up filed as
  `draft/maintenance/pyautocortex/register_reduce_hst_f160w_in_cortex.md`. Heart
  gate stale only because it does not poll the reduce repos (phase 9b); shipped
  with the human's OK, as 1b was.
- 2026-12-13: phase 2 DONE. PyAutoReduce#107 and autoreduce_workspace#14 merged,
  issue PyAutoReduce#106 closed. Phases 3 and 4 remain unblocked; 7 now needs 5 and 6.
- 2026-12-13: phase 4 STARTED (PyAutoReduce#108). The human ruled to fold
  PyAutoReduce#97 (route A star selection) into it: wave 4a star identity (Gaia
  DR3 prior, anchored locus fallback, IR saturation fix), wave 4b star tests. The
  tests take the PSF as input; the control uses the projects' STScI PSFs.
- 2026-12-13: wave 4a PR open (PyAutoReduce#109, closes #97); 0946 witness
  accepted as an explained fail and the ring-aware crowding kept (human). Wave 4b
  control reproduces the projects' numbers with library code; the frame ePSF route
  is weak, filed under phase 6 as
  `complete/2026/12/frame-epsf-route-weak.md`. Rulings:
  mosaic-side star tests by default, exposure side opt-in; pixels per FWHM recorded
  both native and drizzled.
- 2026-12-13: phase 4 DONE. PyAutoReduce#109 (4a, closes #97) and #110 (4b,
  closes #108) merged. Phases 5 and 6 are now unblocked; phase 3 remains open.
- 2026-12-13: independent Astra review (gpt-6.3-astra) of phases 0-4: 15 findings
  (2 blocker, 9 important, 4 minor), 6 verified by the session. Human: "Fix A and C
  first" -> PyAutoReduce#111 (findings 1-4, 7, 8, 10-15). Group B (5: T7 ratio
  sampling-dependent; 6: aliasing summary compares different star sets; 9: maturity
  validator cannot enforce D1-strict) awaits a ruling. Phase 2's "no F160W Cortex
  ledger" was wrong (projects/reduce_hst_f160w.md exists); the registration prompt
  was retired. Review and triage:
  Science/scratch/data_reduction_astra_review_p0_p4/.
- 2026-12-13: review fixes DONE (PyAutoReduce#112, autoreduce_workspace#15; record
  `complete/2026/12/data-reduction-review-fixes.md`). Group B filed for the human's
  ruling: `complete/2026/12/data-reduction-review-group-b.md` (PyAutoReduce#113, #114).
- 2026-12-13: review group B DONE (PyAutoReduce#114): matched-aperture ratio, common-star
  aliasing headline, maturity schema 2 (structured pass evidence). All 15 Astra findings
  resolved. Next: phase 5 (per-dataset record); phases 3 and 6 also open.
- 2026-12-13: phase 5 STARTED (PyAutoReduce#115).
- 2026-12-13: phase 5 DONE (PyAutoReduce#116, autoreduce_workspace#16): reduction.png + reduction.md
  per dataset, autoreduce.report, weight.fits product, work/ removed by default. Open: IR held-out
  bright-half chi2 43 (undersampling) for phase 6/7. Next: phases 3 and 6.
- 2026-12-13: phase 6 slice 6a STARTED (PyAutoReduce#117).
- 2026-12-13: 6a DONE (PyAutoReduce#118, autoreduce_workspace#17): stdpsf is the HST default by ruling
  (`docs/maturity/psf_default_hst.md`). Next: second Astra review (fixes, group B, p5, 6a), then 6b-6e.
- 2026-12-13: second Astra review (fixes, group B, p5, 6a): 19 findings, 2 blockers in stdpsf.
  Human: fix blockers + group A (PyAutoReduce#119); group B (5, 12, 13) awaits a ruling.
- 2026-12-13: review-2 blockers + group A DONE (PyAutoReduce#120, autoreduce_workspace#18). Group B of
  review 2 (5, 12, 13) awaits a ruling. North-up switch: NIRC2 honest WCS must ship before north-up B
  (complete/2026/12/nirc2-wcs-honest-label.md).
- 2026-12-14: NIRC2 honest WCS SHIPPED (PyAutoReduce#124, autoreduce_workspace#19; record
  complete/2026/12/nirc2-wcs-honest-label.md). North-up B gate cleared.
- 2026-12-13: review-2 group B ruled (5 refuse mixed epochs, 12 refresh note, 13 path/revision checks);
  started (PyAutoReduce#121).
- 2026-12-13: review-2 group B DONE (PyAutoReduce#122). Both Astra reviews fully addressed. Next: 6b-6e,
  phase 3; NIRC2 honest WCS before north-up B. Open ruling: F160W exposures bar-1 criterion vs 6a.
- 2026-12-14: phase 6 slice 6b STARTED (PyAutoReduce#125): measure the sky per exposure; Heart RED
  overridden by the human (not in the reduce repos).
- 2026-12-14: 6b witness ruled by the human ("Accept and ship"): library sky 0.8-1.3% below the
  project's (source masking + full chip; project recipe reproduced exactly). IR frame products'
  leftover sky 0.45 -> ~0.007 e-/s. Two follow-ups filed: skymatch silently falls back to globalmin
  (skypac/spherical_geometry), and stdpsf IVM sky uses MAST MDRIZSKY on IR.
- 2026-12-14: 6b SHIPPED to PRs (PyAutoReduce#126, autoreduce_workspace#20), awaiting /prm; Heart STALE
  (reduce repos not polled) shipped with the human's OK. Next: 6c, 6d, 6e, phase 3; 6b follow-ups filed.
- 2026-12-14: 6b DONE (PyAutoReduce#126, autoreduce_workspace#20 merged; issue #125 closed); record
  `complete/2026/12/data-reduction-p6b-exposure-sky.md`. Next: 6c, 6d, 6e, phase 3, and the two 6b follow-ups.
- 2026-12-14: 6b follow-up STARTED: sky matching silently falls back to globalmin (PyAutoReduce#127).
- 2026-12-14: skymatch fix SHIPPED to PR (PyAutoReduce#128), awaiting /prm. Pins spherical_geometry<1.4 and
  tweakwcs<0.9.1 (human-approved); drizzles now stop on a match fallback. DNA record filed as
  `draft/maintenance/pyautodna/record_spherical_geometry_tweakwcs_pin_for_skymatch.md`.
- 2026-12-14: skymatch fix DONE (PyAutoReduce#128 merged, #127 closed); record
  `complete/2026/12/skymatch-fallback.md`. Next: stdpsf IR IVM sky bug (now has a matched sky), 6c, 6d, 6e, phase 3, DNA pin record.
- 2026-12-14: stdpsf IR IVM sky fix STARTED (PyAutoReduce#129); Heart GREEN at the door.
- 2026-12-14: #129 re-measured the IVM sky: each chip uses its own subtracted sky (global min + match offset),
  and the drizzle writes it back into MDRIZSKY; the bug was the collapse to the minimum. 6b wording corrected.
  Filed `complete/2026/12/relative-cache-root-flat.md`.
- 2026-12-14: stdpsf IR IVM sky fix SHIPPED to PRs (PyAutoReduce#130, autoreduce_workspace#21), awaiting /prm.
- 2026-12-14: stdpsf IR IVM sky fix DONE (PyAutoReduce#130, autoreduce_workspace#21 merged; #129 closed); record
  `complete/2026/12/stdpsf-ivm-sky.md`. All 6b follow-ups done except the DNA pin record. Next: relative cache-root
  flat bug, DNA pin record, 6c, 6d, 6e, phase 3.
- 2026-12-16: relative cache-root flat fix STARTED (PyAutoReduce#132). Next after it: joint-inversion 1c, then 6c.
- 2026-12-16: relative cache-root flat fix SHIPPED to PR (PyAutoReduce#133), awaiting /prm; Heart STALE (reduce repos not polled)
  shipped with the human's OK. Next: joint-inversion 1c, then 6c.
- 2026-12-16: relative cache-root flat fix DONE (PyAutoReduce#133 merged, #132 closed); record
  `complete/2026/12/relative-cache-root-flat.md`. Next: joint-inversion 1c, then 6c; also open: DNA pin record, 6d, 6e, phase 3.
- 2026-12-16: joint-inversion 1c (frames-manifest Jacobian and roll, needed by 6c) STARTED (PyAutoReduce#134). Witness restated: a linear map
  is good to 0.02 px (F160W) / 0.06 px (F814W) within 3.5", not at the cutout corners (0.22 / 0.82 px).
- 2026-12-16: joint-inversion 1c SHIPPED to PRs (PyAutoReduce#135, autoreduce_workspace#24), awaiting /prm; Heart STALE (reduce repos not
  polled) shipped with the human's OK. Found: frame registration residuals of up to 3.7 px (F160W) / 8.0 px (F814W) flagged
  reliable; filed `complete/2026/12/frame-registration-residuals.md`, to fix with or before 6c. Next: 6c.
- 2026-12-16: joint-inversion 1c DONE (PyAutoReduce#135, autoreduce_workspace#24 merged; #134 closed). Next: the registration-residual
  bug with 6c; also open: DNA pin record, 6d, 6e, phase 3.
- 2026-12-16: rest of phase 6 STARTED under --auto on the human's "do everything left in phase 6 autonomously": registration residuals, 6e, 6c, 6d
  (one stack, PRs on the human's go); Keck north-up assessed after them.
- 2026-12-16: registration residuals, 6e, 6c and 6d BUILT and reviewed (local stack, not pushed). Review caught chance cosmic-ray pairs
  passing as a registration on ACS/UVIS; fixed. For the human: F160W bar-1 ruling; default `cr_method` for WFC3/IR. Keck north-up NOT done:
  first Gaia check shows the sky angle of the label is about 0.66 deg off (see the prompt); needs a ruling on the offset and on CRVAL.
- 2026-12-16: HUMAN RULINGS: F160W exposure star numbers accepted for bar 1 (formal pass waits for a workspace script run from main);
  F160W mosaic stays failed; WFC3/IR defaults to `cr_method="none"` (built, local branch). Keck offset: no view; recommendation on the prompt.
- 2026-12-16: phase 6 PRs OPEN, merge in order: PyAutoReduce 140 (residuals), 141 (6e), 142 (6c), 143 (6d), 144 (WFC3/IR default), then autoreduce_workspace 25.
- 2026-12-16: Keck NIRC2 sky angle fixed, PyAutoReduce 146 OPEN (independent of the stack). North-up resampling and CRVAL stay open.
- 2026-12-16: PyAutoReduce 140-144 MERGED (main 536a4f5). Closed: residuals, 6c, 6e. Open: 6d until autoreduce_workspace 25 merges; keck-sky-angle (146).
  Filed from 6c: `complete/2026/12/f160w-exposure-stars.md`.
- 2026-12-16: autoreduce_workspace 25 and PyAutoReduce 146 MERGED. Phase 6a to 6e are all shipped. Open in phase 6: the F160W star script, Keck
  north-up resampling and CRVAL, and the two other phase 6 drafts (epsf route, promote routes).
- 2026-12-16: F160W exposures stars bar reproduced from main (PyAutoReduce#138 comment 7772232844): 0.81% on the accepted ten, 0.73% on all 18 stars.
  The accepted list missed nine sources because the one-off script obeyed stale driz_cr flags (DQ 4096) in the cached exposures. PRs OPEN: PyAutoReduce 148,
  then autoreduce_workspace 26.
- 2026-12-16: PyAutoReduce 148 and autoreduce_workspace 26 MERGED: F160W exposures stars bar PASSED, the first pass in the record. Open in phase 6: Keck
  north-up resampling and CRVAL; drafts to rule on: the frame ePSF bug, and the phase 6 map (all of 6a to 6e shipped).
- 2026-12-16: HUMAN retired the phase 6 map (all slices shipped) and the frame ePSF bug (superseded, not fixed). PHASE 6 DONE. Next: phase 7; phase 3 also open.
- 2026-12-16: PHASE 7 STARTED, four slices: 1 F160W write-up (`complete/2026/12/f160w-write-up.md`), 2 F814W write-up, 3 top-level map, 4 lensing scripts (own plan).
- 2026-12-17: PHASE 7 SLICE 1 DONE (autoreduce_workspace 28 merged, #27 closed): the F160W write-up recommends the exposures. Next: slice 2, F814W.
- 2026-12-17: PHASE 7 SLICE 2 STARTED (autoreduce_workspace#31): F814W. A new star test favours the exposures on bright stars (0.83% against 2.69%), so D3's "untested" no longer holds for stars; the human approved recommending the mosaic for now.
- 2026-12-17: PHASE 7 SLICE 2 DONE (autoreduce_workspace#32 merged, #31 closed): the F814W write-up recommends the mosaic for now. Bright stars: 0.83% exposures, 2.68% mosaic, 0.96% mosaic with the PSF drizzled at the star, so the single PSF is the cause. Next: slice 3, the top-level map.
- 2026-12-17: HUMAN ruled F814W exposures "in research" on stars (PyAutoReduce#152, autoreduce_workspace#33); lensing stays unresearched.
- 2026-12-17: PHASE 7 SLICE 3 STARTED (34 on autoreduce_workspace): the top-level map.
- 2026-12-17: PHASE 7 SLICE 3 DONE (autoreduce_workspace#35, PyAutoReduce#153): the top-level map. The output guides pass on a fresh ACS reduction. Open: phase 9 changes the map's install lines when PyPI is live. Next: slice 4, the lensing scripts.
- 2026-12-17: PHASE 7 SLICE 4 STARTED (autolens_workspace#753): lensing scripts on J1430, F814W first, then F160W. The human approved sharing autolens_workspace with elliptical-power-law-multipoles.
- 2026-12-18: PHASE 7 SLICE 4 DONE (autolens_workspace#755, #756; autoreduce_workspace#36, #37; PyAutoReduce#154): lensing scripts on J1430, record `complete/2026/12/hst-lensing-scripts.md`. PHASE 7 DONE.
- 2026-12-21: PHASE 3 STARTED (PyAutoBrain#891): the research ladder. The human approved sharing PyAutoBrain with homeostasis-digest. Next after it: phase 8.
- 2026-12-21: PHASE 3 SHIPPED to PRs (PyAutoCortex#117, then PyAutoBrain#893), awaiting /prm. Both projects' handoff files have a Routed to column; the dry run shows 23 and 13 findings, none unrouted.
- 2026-12-21: PHASE 8 STARTED (PyAutoBrain#895). The human ruled: PyAutoLabs/autoreduce_assistant, created now, private until 9b, lightweight-seed; Broca registration waits for 9b.
- 2026-12-21: PHASE 3 DONE: PyAutoCortex#117 and PyAutoBrain#893 merged under a human /prm. PHASE 8 STARTED (PyAutoBrain#895): the human approved the plan, the name `autoreduce_assistant`, clone mode lightweight-seed, private until 9b, and leaving the Broca registration to 9b. The private repo is created.
- 2026-12-21: PHASE 8 SHIPPED to PRs, awaiting /prm, in this order: autoreduce_assistant#1, PyAutoBrain#897, PyAutoMind#652, PyAutoCortex#118. The skill gate publishes F160W exposures and hides F814W mosaic; flipping a copy of the record flips both. A fresh agent answered "should I drizzle F160W?" correctly from the record. Broca registration and going public stay in 9b.
- 2026-12-21: PHASE 8 DONE: autoreduce_assistant#1, PyAutoBrain#897, PyAutoMind#652 and PyAutoCortex#118 merged under a human /prm. Docs corrections found on the way merged too (PyAutoReduce#157, autoreduce_workspace#38). Next: 9a, then 9b (which now also carries the Broca registration).
- 2026-12-21: PHASE 9a STARTED (PyAutoHands#358). Findings: no per-repo PyPI token exists, one shared token published autonerves for the first time in 2026-07; the August claim that no packaging change was needed was wrong (no `setup.py`, so rehearsal builds got 0.0.postN). The human approved the plan: `autonerves` becomes a dependency in 9b, when the code uses it.
- 2026-12-21: PHASE 9a MERGED, FIRST LIVE RELEASE PENDING: PyAutoMind#653, PyAutoReduce#158, PyAutoHands#359, PyAutoBrain#904 and PyAutoHeart#411 merged on the human's command after a passing TestPyPI rehearsal (run 50917396783). The next green nightly publishes `pyautoreduce`; 9b starts once it is on PyPI.
- 2026-12-22: PHASE 9a DONE: `pyautoreduce 2026.12.22.1` is on PyPI, tagged, from the 02:00 UTC nightly. It installs cleanly alone and all five extras resolve (`psf` and `frames` need source builds).
- 2026-12-22: PHASE 9b STARTED (PyAutoReduce#159). Census result and the approved slices: (1) PyPI install docs; (2) Heart polls the workspace, install check G; (3) assistant public, Broca, front doors, autolens_assistant pointers; (4) Read the Docs; (5) Brain hygiene lists, DNA spec, Memory section; (6) `autonerves`, then close. Already covered: Mind `repos.yaml`, Ears (reads it), Cortex. Deliberately omitted: notebooks, Colab, pre_build and workspace release (reductions need archive access and heavy software), Insight (no inference), Eyes and Pulse (no figure or timing collection yet). Open for slice 6: `autonerves` brings JAX into every install; the D4 ruling stands unless the human changes it.
- 2026-12-22: 9b SLICES 1-2 DONE (PyAutoHeart#413, PyAutoReduce#160, autoreduce_workspace#39, autoreduce_assistant#3). autoreduce_assistant MADE PUBLIC on the human's command after its publish checks and a privacy scan. Slice 3 listings started.
- 2026-12-22: 9b SLICE 3 DONE (PyAutoMind#655, PyAutoScientist#98, PyAutoBroca#21, PyAutoHeart#414, autolens_assistant#215, autoreduce_assistant#4). SLICE 4 (Read the Docs) DEFERRED by the human: "I dont think we need to do a Readthedocs yet". It does not block closing the epic. Next: slice 5 (Brain hygiene lists, DNA spec, Memory section), then slice 6 (`autonerves`, ask first).
- 2026-12-22: 9b SLICE 5 DONE (PyAutoMind#656, PyAutoMemory#159, PyAutoBrain#916, PyAutoDNA#11). Only slice 6 is left: ask the human about D4 (`autonerves` as a base dependency brings JAX into every install; an optional extra was recommended) and about D1's follow-up, then close the epic.
- 2026-12-22: RULED by the human. D4 amended: `autonerves` is an optional extra ("Optional extra"), so the base install stays free of JAX. D1 tightened: a bar passes only on released code (slice 6 plan approved). No test_mode adoption: it shortens fits, and reductions have none. Slice 6 step 1 started.
- 2026-12-22: 9b SLICE 6 STEP 1 DONE (PyAutoNerves#229, PyAutoReduce#162, PyAutoBrain#919). Step 2 waits for a release that contains them: `draft/release/pyautoreduce/data_reduction_p9b_close_epic.md`. It closes the epic.
