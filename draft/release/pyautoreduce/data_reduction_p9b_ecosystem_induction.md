# Data reduction phase 9b: induct PyAutoReduce, autoreduce_workspace and autoreduce_assistant into the whole PyAuto ecosystem

Type: release
Target: pyautoreduce
Themes:
- release
- reduce
Difficulty: too-large
Autonomy: human-required
Priority: normal
Status: formalised
Consequence: judge
Witness: `pip install pyautoreduce` from PyPI installs a family-shaped date version and the nightly release includes the repo; Heart's readiness verdict covers the library and its workspace; the epic ledger's census table has one row per organ and surface, each either "inducted" with the PR that did it or "deliberately omitted" with the reason written where the next reader will look; autoreduce_assistant is public with its Heart newborn legs passed.
Review-minutes: 30
Unattended: never
Lane: any
Epic: data-reduction
Phase: 9b
Filed: 2026-12-12
Repos:
- PyAutoReduce
- autoreduce_workspace
- autoreduce_assistant
- PyAutoMind
- PyAutoBrain
- PyAutoHeart
- PyAutoHands
- PyAutoDNA
- PyAutoNerves
- PyAutoEyes
- PyAutoPulse
- PyAutoMemory
- PyAutoEars
- PyAutoBroca
- PyAutoCortex
- PyAutoGut
- PyAutoScientist
- pyautolabs.github.io
- autolens_assistant

Phase 9b of the `data-reduction` epic (ledger:
`draft/feature/autoreduce/data_reduction_epic.md`), its last phase. **Marked
for slicing: slice at pick-up, one organ or surface per slice.**
Human-required: it ends with a public assistant and touches release
machinery.

## Why

The human, 2026-12-12: "update plan to end with a PyAutoReduce release and
formal induction into the whole PyAuto ecosystem". Phase 9a
(`complete/2026/12/pyautoreduce-release-train.md`) wires
PyAutoReduce into the PyAutoHands release train and ships the first release.
This phase does the rest.

Goal: after 9a, PyAutoReduce, autoreduce_workspace and autoreduce_assistant
are first-class members of the organism. Every organ that enumerates
libraries, workspaces or assistants either lists them or carries a
commented, deliberate omission. Nobody has to remember that reduction
exists.

Precedent: the `cti-upkeep` epic (`draft/maintenance/autocti/cti_upkeep_epic.md`):
its phase 1 "release-train wiring + first modern release" (record
`complete/2026/11/cti-release-train-wiring.md`) and its later phases
(integration parity, profiling birth, figures / assistant / docs currency).
Its `epics.md` notes line lists the surfaces it touched: Hands LIB_PROJECTS /
release.yml / python_matrix / pre_build / COLAB_PROJECTS, Nerves
setup_colab, Heart release_gate + integrate / validation / docs-build rows,
wiki-currency and the release dispatch.

## Scope

**Step 1 is a census** (the cti-upkeep phase 0 pattern). For each organ and
surface below, find where libraries / workspaces / assistants are enumerated
(by name, or read from `PyAutoMind/repos.yaml`), record whether the three
reduce repos are present, and write the result as a table in the epic
ledger. Then slice: one organ or surface per slice.

The candidates are a starting list to verify, not a finished design:

- **Mind:** `repos.yaml` (role text after phase 1's rewording;
  `smoke_bootstrap` for autoreduce_workspace once smoke tests run; the
  assistant's entry), then `python3 scripts/repos_sync.py --write` so every
  AGENTS.md table carries it; themes; dashboard links.
- **Hands:** everything 9a leaves out; the `pre_build` workspace spec; the
  notebook-generation decision for autoreduce_workspace (its AGENTS.md cites
  a `notebooks/` folder that does not exist); Colab projects.
- **Heart:** release gate; readiness checks that name libraries
  (`version_skew`, `wiki_currency`); smoke-test rows for autoreduce_workspace
  (depends on ruling D2: every smoke entry is commented out today because
  the scripts need archive access and heavy stacks); `verify_install` paths
  for `pip install pyautoreduce` and its extras (`hst`, `keck`, `psf`,
  `starred`, `frames`) across the Python matrix; docs-build row; the newborn
  validation legs for autoreduce_assistant.
- **DNA:** a stack specification for the reduction dependencies
  (drizzlepac, drizzle, astropy, photutils, astroquery, crds, jwst, pykoa,
  deepCR, starred, matplotlib once phase 5 adds it), the environment
  inventory, and the dependency-cap audit.
- **Nerves:** the adoption ruled in D4 (below): `autonerves` layered config,
  the version handshake between autoreduce_workspace and the library, and
  test_mode for smoke runs, plus Nerves `setup_colab` coverage as the CTI
  precedent had.
- **Eyes:** whether the star-test figures and `reduction.png` sheets become
  a gallery with a `gallery/viz_manifest.yaml` (an `autoreduce_visualization`
  instance in the Eyes registry), re-rendered each release.
- **Pulse:** whether per-stage reduction timings become a profiling
  instance. **Insight:** no inference in reduction; record as a deliberate
  omission.
- **Memory:** a reduction section in `organs/PyAutoMemory/wiki/` (it has
  lensing, smbh, cti, methods, galaxies), fed from the phase 7 write-ups, and
  its wiki-currency hook.
- **Ears:** the three repos in the community-listening coverage.
  **Broca:** `assistants.json` and evaluation history for
  autoreduce_assistant (not done in phase 8: left to this phase by human
  ruling 2026-12-21, because the assistant was private). **Gut:** branch /
  stash lifecycle coverage.
- **Cortex:** reduction projects point at `autoreduce_assistant` and carry
  `writeup:` (phases 3 and 8; verify).
- **Brain:** the nightly activity gate (9a), `_repo_paths.py`, the repo
  lists inside the hygiene skills (dep_audit, audit_docs, cli_noise_clean,
  repo_cleanup, issue_cleanup), the docs and workspace conductors'
  catalogues, the clone rename table (phase 8; verify).
- **Public front doors (Read the Docs DEFERRED by the human, 2026-12-22: "not yet"; do not build it):** Read the Docs for PyAutoReduce (its `docs/` holds
  design notes only: an API reference and user pages per Brain
  `skills/WRITING_STYLE.md`), the pyautolabs.github.io docs hub,
  PyAutoScientist's landing pages, READMEs, `llms.txt`, a citation file.
- **Downstream pointers:** autolens_assistant's `al_prepare_imaging_data`
  and `start-new-project` skills point at autoreduce_assistant for
  reduction; the phase 7 downstream scripts exist in autolens_workspace and
  autogalaxy_workspace.
- **autoreduce_assistant goes public:** only after its Heart newborn legs
  pass and a `pyautoreduce` release is on PyPI (phase 8 births it private).
- **Maturity rule follow-up:** once a release exists, put to the human
  whether ruling D1's test tightens from "code on PyAutoReduce main" to
  "released code".
- **Close-out:** every phase has a `complete/` record; the ledger's status
  begins COMPLETE so `lifecycle.py epics --retire` archives the epic.

## Decision D4: RULED 2026-12-12

Does PyAutoReduce adopt PyAutoNerves (`autonerves`: layered config,
workspace version handshake, test_mode)? The human: "yes reduce uses
nerves". PyAutoReduce and autoreduce_workspace adopt `autonerves`;
`autonerves` is a declared dependency of `pyautoreduce` (released after
PyAutoNerves, phase 9a), and it is the one PyAuto dependency rule R2
permits. The adoption is this phase's Nerves row. If phase 7's smoke-test
entries need test_mode earlier, that part is pulled forward as its own
prompt at that point.

## Out of scope

- Euclid (the human: "lets not touch Euclid here yet").
- Any change to reduction science.

## Dependencies

Needs phase 9a (the first release) and, through it, phases 1, 1b, 2, 4, 5,
6, 7 and 8. Rulings: D2 (smoke rows for autoreduce_workspace), D4 (ruled:
the Nerves row is the adoption), and D1's follow-up once a release exists. `autoreduce_assistant`
was born private in phase 8 (2026-12-21).

## Evidence

- `draft/maintenance/autocti/cti_upkeep_epic.md` and
  `complete/2026/11/cti-release-train-wiring.md` (precedent).
- `complete/2026/12/pyautoreduce-release-train.md` (9a).
- `PyAutoMind/repos.yaml` (body map).
