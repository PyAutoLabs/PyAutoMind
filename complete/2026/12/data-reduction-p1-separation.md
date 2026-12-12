Phase 1 of the `data-reduction` epic (PyAutoReduce#102), merged 2026-12-12.

- PyAutoReduce#104 (c0fca41): three lens-fit prototypes moved out; package description, README and
  design docs reworded (bar 2 measured downstream); `test_no_modelling_imports.py` bans autolens,
  autogalaxy, autoarray, autofit (autonerves allowed, not adopted).
- autoreduce_workspace#12 (7e62225): twelve load blocks on `aa.Imaging.from_fits(..., orientation="wcs")`
  / `aa.Interferometer` + `aa.TransformerNUFFT`; `config/build/check_imports.py` in CI (R2 as amended
  2026-12-12); HST noise text, `notebooks/` claim and manifest-key mismatch fixed.
- autolens_workspace_test#389 (64a9371): prototypes in `scripts/imaging/data_preparation/reduce_parity/`
  with an OPTIONAL-DEP `no_run.yaml` entry (human: keep until phase 7 replaces them).
- Witness: import grep clean; same printed facts before/after on the cached `j0252+0039_f390w`
  (WFC3/UVIS only). Evidence `Science/scratch/data_reduction_p1/witness.md`.
- Release gate (not a pending-release line: autoreduce_workspace is not a published library): the
  workspace loads need `orientation=`, on PyAutoArray main only; users on PyPI autoarray 2026.12.3.1
  hit a TypeError until the next PyAutoArray release (human: merge now).

## Original prompt

# Data reduction phase 1: no autolens or autogalaxy in PyAutoReduce or autoreduce_workspace

Type: refactor
Target: PyAutoReduce
Repos:
- PyAutoReduce
- autoreduce_workspace
- autolens_workspace_test
Themes:
- reduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `grep -rE "^\s*(import|from) (autolens|autogalaxy|autoarray|autofit)"` over PyAutoReduce, and the same grep without `autoarray` over autoreduce_workspace, return nothing and the new tests in both repos enforce it; every changed workspace script still runs to the same printed facts on a cached reduction (the laptop has `output/j0252+0039_f390w/`).
Review-minutes: 20
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Phase: 1
Filed: 2026-12-12
Issued: 2026-12-12

Phase 1 of the `data-reduction` epic (ledger:
`draft/feature/autoreduce/data_reduction_epic.md`). Library first:
PyAutoReduce, then autoreduce_workspace, with the moved prototypes landing in
autolens_workspace_test.

## Why

The human, 2026-12-12: "PyAutoReduce and the autoreduce_workspace should not
have autolens or autogalaxy as a dependency, they are purely going to use
stars and standard data reduction things." Lensing findings belong in
autogalaxy_workspace and autolens_workspace. "Separation of concerns is key."
This is the epic's rule R2, as amended by the human on 2026-12-12: the
PyAutoReduce library never imports autolens, autogalaxy, autoarray or
autofit; autoreduce_workspace never imports autolens, autogalaxy or autofit
and may use autoarray to load and inspect products. A CI check in each repo
enforces its own list.

Where things stand (surveyed 2026-12-12; PyAutoReduce origin/main dbc6a7a,
autoreduce_workspace main 8e17282):

- PyAutoReduce: no PyAuto import under `autoreduce/`, `scripts/`,
  `test_autoreduce/`, `docs/`; `AGENTS.md:23-24` forbids it;
  `.github/workflows/main.yml:19` clones no PyAuto chain; `pyproject.toml`
  lists none. Only `prototypes/slacs1430_parity_fit.py`,
  `prototypes/b1938_lens_fit.py` and `prototypes/alma_g09v140_spike.py`
  import autolens. Wording still couples: `pyproject.toml:14` and
  `README.md:3` ("for PyAutoLens and PyAutoGalaxy");
  `docs/design/hst_acs_pipeline.md:423-426`, `keck_ao.md:63`, `alma.md:109`
  name a PyAutoLens fit as the acceptance test.
- autoreduce_workspace: 12 scripts import autolens, all
  try/except-guarded. Ten only call `al.Imaging.from_fits` and print a shape
  (`start_here.py:358-382`; `hst_acs/start_here.py:343-368`;
  `hst_acs/individual.py:359-382`; `hst_wfc3_ir/start_here.py:293-315`;
  `hst_wfc3_uvis/start_here.py:287-308`; `jwst_nircam/start_here.py:394-415`;
  `jwst_nircam/individual.py:282-306`; `jwst_nircam/multi_band.py:252-276`;
  `keck_nirc2/start_here.py:405-421`; `guides/output_contract.py:264-283`).
  `alma/start_here.py:448-488` and `alma/simulator.py:283-318` use
  `al.Interferometer.from_fits` + `al.TransformerNUFFT` for a dirty image. No
  autogalaxy import. Simulators build their injected arc in pure numpy.
  `requirements.txt` has only `pyautoreduce[hst]`.

## Scope

Library (PyAutoReduce):

- Move the three `prototypes/` scripts that import autolens out of
  PyAutoReduce, to `autolens_workspace_test` as the downstream bar-2 /
  parity scripts, keeping their headers and a history note.
- Reword `pyproject.toml:14` and `README.md:3` so the product is
  "modelling-ready FITS datasets" with PyAutoLens / PyAutoGalaxy named as
  consumers, not as what it is for.
- In the design docs (`docs/design/hst_acs_pipeline.md:423-426`,
  `keck_ao.md:63`, `alma.md:109`), restate each "PyAutoLens fit is the
  acceptance test" passage as bar 2, measured downstream.
- Add a test that fails if any file under `autoreduce/`, `scripts/`,
  `test_autoreduce/` or `prototypes/` imports autolens, autogalaxy,
  autoarray or autofit. `autonerves` is permitted by ruling D4 (2026-12-12)
  and is not adopted in this phase.

Workspace (autoreduce_workspace):

- Replace the ten `al.Imaging.from_fits` blocks with
  `aa.Imaging.from_fits(..., orientation="wcs")` loads that print the same
  facts (shape, pixel scale, units), so each script also checks the product
  against the north-up import (R2 amended 2026-12-12).
- Replace the two ALMA dirty-image blocks' `al.` calls with
  `aa.Interferometer` + `aa.TransformerNUFFT` (the same computation).
- Add `autoarray` to the workspace requirements and CI install.
- Add the workspace import check to its CI: bans autolens, autogalaxy and
  autofit, permits autoarray and autonerves.
- Keep one short "use this dataset in PyAutoLens" pointer per folder as
  prose with a link, no import.
- Fix while there: the contradictory noise text
  (`hst_acs/start_here.py:223-232,270`, `guides/output_contract.py:75,126-127`
  and `keck_nirc2/start_here.py:416` say the Casertano R factor is applied;
  `start_here.py`, `guides/noise_maps.py` and `hst_acs/dials.py` say the
  empirical calibration is the default); the `AGENTS.md:21-22` claim of a
  `notebooks/` folder that does not exist; the `manifest_version` /
  `version` mismatch (`guides/output_contract.py:240` against
  `hst_acs/individual.py:166`).

## Out of scope

- The downstream per-instrument lensing scripts (phase 7).
- Any change to reduction behaviour or outputs.
- The FITS orientation contract (phase 1b).

## Dependencies

None inside the epic; independent of phases 0, 1b, 2, 3 and 4. Phase 7 needs
this phase. Rulings D1-D3 do not affect it.

## Evidence

- Survey of 2026-12-12 recorded in the epic ledger ("What already exists"),
  with the path:line citations above.
- Cached reduction for the witness: `output/j0252+0039_f390w/` on the
  laptop.
