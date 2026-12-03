The database scrape scripts in autolens_workspace_test run again, in smoke and release, under test mode (`PYAUTO_TEST_MODE=2`, fake samples) instead of a real search. Four had been parked in `no_run.yaml` as SLOW since 2026-07-30, which hid two library bugs.

## What shipped
- **PyAutoFit#1822**: `autofit/database/model/instance.py` `Value` gains a `value_type` column, so int and bool values reload as their own types. Rectangular mesh `shape` came back as floats (16.0), which broke `FitImagingAgg`. Migration step `ALTER TABLE value ADD COLUMN value_type VARCHAR`. 4 tests.
- **PyAutoGalaxy#836**: `aggregator/agg_util.py` `adapt_images_from` guards a missing `adapt_image_plane_mesh_grids` file (rectangular adapt meshes don't write it), matching the writer. 2 tests.
- **autolens_workspace_test#381**: scrape path via `al.with_test_mode_segment`; `grid_offset[1]` and the stray `point=` fixed; the four `_jax` scripts renamed (human: the suffix is no longer novel); 4 `no_run.yaml` SLOW entries and the smoke scrape override removed; all six scripts on `smoke_tests.txt`; one `profile_release.yaml` override (test mode 2, small datasets, fast plots) by human ruling 2026-12-03.

Net run-rule exceptions: 5 removed, 1 added. Scripts run 17–50 s each.

## Follow-ups
- `draft/feature/pyautohands/let_workspace_scripts_declare_test_mode_in.md`: an `__Env__` test-mode token that retires the release override (now unblocked).
- Assessment of test mode for the whole `_test` release leg: Science/scratch/release_test_mode_assessment_2026-12-03/REPORT.md (no wall-clock gain; not adopted).

## Original prompt

# Maintenance: SLOW since 2026-07-30: re-measured: times out at the real 300s cap (full search, no test m

Type: maintenance
Target: autolens_workspace_test
Repos:
- PyAutoGalaxy
- autolens_workspace_test
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-03
Consequence: judge
Witness: the entry is gone from the repo's no_run.yaml and the script passes under the smoke cap
Review-minutes: 9
Lane: local-dev
Unattended: never
Issued: 2026-12-03
Verified: 2026-12-03 3dcc9c3e (autolens_workspace_test)
Source-key: no_run:autolens_workspace_test/misc/database/scrape/multi_analysis_jax

**Re-check first.** Filed from the `census` source (board census rows, 2.1 h old). Before any work, re-read the no-run census (`batch maintain --dry-run --sources census`) and the repo's `no_run.yaml`: if the entry is gone, close this draft as already fixed and stop.

Finding (`census`, key `no_run:autolens_workspace_test/misc/database/scrape/multi_analysis_jax`):
> SLOW since 2026-07-30: re-measured: times out at the real 300s cap (full search, no test mode)

**Action.** Retime the script against the real cap, then fix its cost or remove the `no_run.yaml` entry. Speed evidence is CI: the PR head's run time against Heart's baseline for the same row. Laptop wall-clock is advisory only (on 2026-11-28 laptop scripts hit 300 s timeouts at load 33–36, #707). Put one line in the PR body: `Before → after: <before> → <after> (<CI run URL>)`.

Evidence:
```json
{
 "date": "2026-07-30",
 "entry": "misc/database/scrape/multi_analysis_jax",
 "marker": "SLOW",
 "measured": false,
 "prompt": "Use the bug skill. no_run: autolens_workspace_test misc/database/scrape/multi_analysis_jax SLOW since 2026-07-30 with no measurement \u2014 retime against the real cap, then fix it or delete the marker",
 "reason": "re-measured: times out at the real 300s cap (full search, no test mode)",
 "repo": "autolens_workspace_test"
}
```

Paths: `misc/database/scrape/multi_analysis_jax`, `no_run.yaml`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: no_run:autolens_workspace_test/misc/database/scrape/multi_analysis_jax -->
<!-- filed 2026-12-03 by the maintenance writer (PyAutoBrain#733) -->

## Scope update (2026-12-03, human in chat): run the scrape scripts under test mode

Q47 answered in chat: none of A–D. The four `misc/database/scrape/*_jax` scripts go back into smoke under `PYAUTO_TEST_MODE=2`. Human: "these tests are important so having them run via this fix is worthwhile"; drop the `_jax` suffix ("no longer novel"). Laptop pilot: `Science/scratch/scrape_test_mode_2026-12-03/README.md` (multi_analysis 12.9 s, slam_multi_one_by_one 10.6 s under the smoke profile + script fixes).

Library first (PyAutoGalaxy; PyAutoFit only if bug 2 lives there, and then ask: it is claimed by nuts-diagnostics-jit):
1. `autogalaxy/aggregator/agg_util.py::adapt_images_from` reads `adapt_image_plane_mesh_grids` unguarded; rectangular adapt meshes do not write it, so reload raises `TypeError` on `None[1:]`. Guard it as the writer (`galaxy/plot/adapt_plots.py::fits_adapt_images`) does.
2. Aggregator reload returns a rectangular mesh's fixed int `shape` as floats (`16.0`), failing in `adaptive_rectangular_node_centres_from`. `model.json`/`tracer.json` store ints; it fails under test mode 1 too, so it is not caused by the fake samples. Root-cause it, then fix it with a reload unit test.

Then workspace (autolens_workspace_test): scrape path via `al.with_test_mode_segment(Path("output"))` in all four scripts; `multi_analysis` `grid_offset.grid_offset_1` → `grid_offset[1]`; `slam_multi_one_by_one` drop the `point=...lens.point` line; rename the four scripts dropping `_jax` (update references); remove the `misc/database/scrape/` override in `config/build/profile_smoke.yaml` (check `general.py` and `scaling_relation.py` still pass); remove the four SLOW lines from `config/build/no_run.yaml`; CI re-time from the branch with `Before → after:` in the PR body. Closes the sibling maintenance keys `no_run:…/slam_general_jax`, `…/slam_multi_one_by_one_jax`, `…/slam_pix_jax` as well.
