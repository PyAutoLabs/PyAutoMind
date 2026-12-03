# Speed up autocti smoke and release runs, including PYAUTO_SMALL_DATASETS support

Type: maintenance
Target: PyAutoCTI
Repos:
- PyAutoCTI
- autocti_workspace
- autocti_workspace_test
Difficulty: too-large
Autonomy: supervised
Priority: medium
Status: formalised
Consequence: judge
Witness: under `PYAUTO_SMALL_DATASETS=1` PyAutoCTI simulates capped, layout-valid ImagingCI and Dataset1D data with the SMALLDAT stamp set (unit tests pass both regimes); both autocti workspaces set the variable in their smoke and release profiles; the autocti_workspace Smoke Tests runner step and Heart's release-integrate autocti shard are measured before/after with the numbers recorded; the fpa database.py masked load is reduced or its cost explained; no smoke entry removed and no cap or threshold lowered.
Review-minutes: 14
Unattended: needs-slicing
Lane: any

Request (verbatim, 2026-12-03): "intake an issue to speed up autocti stuff which inclues PYAUTO_SMALL_DATASET support"

The env var is `PYAUTO_SMALL_DATASETS` (plural). The lensing stack caps simulated datasets under it: PyAutoArray `Grid2D` shape caps (uniform_2d.py), over-sampling sizes, mesh shapes, `dataset_util`; PyAutoNerves `fitsable.stamp_small_datasets_regime` writes a `SMALLDAT` FITS card so capped data is never loaded silently at full resolution. autocti has **no** handling: both autocti_workspace and autocti_workspace_test `config/build/profile_release.yaml` say "autocti has no JAX likelihood path and no PYAUTO_SMALL_DATASETS handling, so those autolens keys are deliberately absent".

Scope:
1. **PYAUTO_SMALL_DATASETS in PyAutoCTI.** Cap the simulated charge-injection imaging (`ImagingCI` layouts / shape_native, injection regions, FPR/EPER extents consistent) and `Dataset1D` sizes when the variable is set, reusing the PyAutoArray/Nerves conventions (and the SMALLDAT stamp on every FITS PyAutoCTI writes) rather than a new mechanism. Decide whether the FPA example's 36 CCDs is also capped. Physics guards: CTI trailing needs enough parallel/serial pixels after the injection to resolve EPERs, so the cap must keep layouts valid; add unit tests for capped vs uncapped layouts.
2. **Workspace adoption.** Set `PYAUTO_SMALL_DATASETS: "1"` in autocti_workspace and autocti_workspace_test `profile_smoke.yaml` / `profile_release.yaml` (remove the "deliberately absent" comment), and measure the suite before/after from a fresh clone, recording it in AGENTS.md's smoke table.
3. **Remaining hot spots found by the /health session (autocti_workspace#52/#53):**
   - `scripts/plot/fpa/imaging_ci/database.py` still spends ~26 s loading the *masked* dataset list (likely the mask step in `ImagingCIAgg`'s `_imaging_ci_list_from`), the biggest cost left in the suite's slowest script.
   - Release `scripts/plot/fpa/imaging_ci/fit.py` hit the 300 s per-script cap once on the laptop (28/36 fits done; 204 s on a later run) — marginal on a slow runner.
   - autocti_workspace AGENTS.md still lists `plot/fpa/imaging_ci/database.py` under "Five scripts that currently fail", though it is in smoke_tests.txt and passes; re-triage that list.
4. Out of scope: arcticpy's source-only build (21–41 s per CI leg) — owned by the cti-upkeep epic phase 2 (`draft/maintenance/autocti/cti_upkeep_epic.md`, `draft/release/arcticpy/upstream_packaging_pr.md`). Do not lower thresholds, caps or coverage to gain speed.

Witness: under `PYAUTO_SMALL_DATASETS=1` PyAutoCTI simulates capped, layout-valid ImagingCI and Dataset1D data with the SMALLDAT stamp set (unit tests pass both regimes); both autocti workspaces set the variable in their smoke and release profiles; the autocti_workspace Smoke Tests runner step and Heart's release-integrate autocti shard are measured before/after with the numbers recorded; the fpa database.py masked load is reduced or its cost explained; no smoke entry removed and no cap or threshold lowered.

Related: cti-upkeep epic (`draft/maintenance/autocti/cti_upkeep_epic.md`); shipped autocti_workspace#53 (`complete/2026/12/cti-smoke-fpa-database-load-once.md`).

## Slices

1. **PyAutoCTI library: PYAUTO_SMALL_DATASETS caps.** Capped, layout-valid ImagingCI / Dataset1D simulation under the variable, SMALLDAT stamp on PyAutoCTI's FITS writes, unit tests in both regimes. *Witness:* PyAutoCTI unit tests pass with and without `PYAUTO_SMALL_DATASETS=1`, a capped simulated ImagingCI still resolves FPR and EPER regions, and every FITS PyAutoCTI writes carries `SMALLDAT`.
2. **Workspaces adopt it.** Set the variable in autocti_workspace and autocti_workspace_test smoke + release profiles (after slice 1 is released), drop the "deliberately absent" comment, re-time from a fresh clone. *Witness:* both workspaces' Smoke Tests are green with the variable set, and the before/after runner-step times (and Heart's release-integrate autocti shard) are recorded in AGENTS.md.
3. **Remaining hot spots.** fpa `database.py` masked-dataset load (~26 s), release fpa `fit.py` margin against the 300 s cap, re-triage AGENTS.md's stale "currently fail" list. *Witness:* the masked load is reduced or its cost explained in AGENTS.md, release fpa `fit.py` has a measured margin under its cap, and the "currently fail" list matches a fresh triage; no smoke entry removed, no cap lowered.

<!-- formalised by the Intake (Conception) Agent on 2026-12-03 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/73b0b492-d7f7-428a-b46c-2a67f6958a60/scratchpad/intake_raw.md -->
