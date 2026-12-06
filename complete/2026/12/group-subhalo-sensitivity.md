## group-subhalo-sensitivity
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/702
- completed: 2026-12-06
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/730

- Added the group subhalo sensitivity mapping example at `scripts/group/features/advanced/subhalo/sensitivity/start_here.py`, with a deterministic injected-signal S/N map computed with and without the companions (the Witness accepted in Q40; spread 0.423 with companions, max |difference| 3.355).
- Fixed the imaging sensitivity example: linear light profiles are converted for the simulation, so simulated datasets now contain the lensed source.
- Removed the stale `no_run.yaml` entry; the imaging and two SLaM sensitivity scripts are now smoke-run.
- Decision taken (label `decision-taken`): the S/N map uses the simulator's true lens, not the fitted `simulation_instance` (all-zero under smoke); the script says to use the `simulation_instance` galaxies for real data. The imaging linear-light-profile fix was out of plan. The branch shared autolens_workspace with `group-los-halos` (disjoint folders).
- Before merge the branch merged origin/main (6e0d7331) and regenerated the catalogue (3c8af4ff).
- Not run: release profile and a full real-search evidence map.
- Gate: witness PASS under smoke; tests n/a; targeted smoke import check PASS; review CLEAN after one low fix; Heart RED acked at launch (report-only); CI 8/8 green. Merged by human /prm (3c5a735a9b), unchanged.

## Original prompt

# The imaging `features/advanced/subhalo/sensitivity` example needs improving and padding out before

Type: feature
Target: workspaces
Themes:
- cluster
- notebooks
Difficulty: medium
Autonomy: safe
Priority: normal
Status: formalised
Consequence: glance
Witness: `scripts/group/features/advanced/subhalo/sensitivity/` runs to completion under the smoke profile and produces a sensitivity map whose detectability threshold varies across the group field rather than being spatially constant, i.e. the multi-deflector field measurably changes where subhalos are detectable.
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-04-27 (backfilled from git)

The imaging `features/advanced/subhalo/sensitivity` example needs improving and padding out before adapting to group.

Once the imaging version is more complete, adapt it to the group context in
`scripts/group/features/advanced/subhalo/sensitivity/`.

Sensitivity mapping for subhalo detection in group lenses requires injecting mock subhalos into the
group-scale data and measuring detectability across the field. The more complex deflection field from
multiple group galaxies affects where subhalos are detectable and at what mass threshold.

<!-- formalised retroactively by the Intake (Conception) Agent on 2026-07-08 -->

## Answers from the human
- Q40 (2026-11-27, shift 2026-11-26-pm2 question on autolens_workspace#702): (a) wait for #701 (merged 2026-11-27T10:57Z, claim released); accept the injected-signal S/N map (with vs without companions) as the Witness. https://github.com/PyAutoLabs/autolens_workspace/issues/702#issuecomment-7216557095
