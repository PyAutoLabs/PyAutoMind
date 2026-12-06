## group-los-halos
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/703
- completed: 2026-12-06
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/729

- Added the group line-of-sight halos feature example at `scripts/group/features/advanced/los_halos/` (`start_here.py`, `simulator.py`, `modeling.py`, `README.md`): extra galaxies at the group redshift share one plane, LOS galaxies/halos at other redshifts get their own (prior-median tracer planes `[0.3, 0.5, 1.0]`, 33 free parameters).
- `modeling.py` documents that `AnalysisImaging` builds the tracer only from `galaxies`, `extra_galaxies` and `scaling_galaxies`, so a LOS galaxy in any other collection is silently dropped.
- Cross-links from the group features READMEs and the `__Redshifts__` section of `scripts/group/modeling.py`.
- A catalogue regen commit (77592038ae) fixed the Catalogue staleness check before merge.
- Gate: tests n/a (workspace scripts); Witness pass under smoke; targeted smoke `group/modeling.py` PASS; independent Opus review CLEAN; Heart GREEN (dev-ship); CI 8/8 green. Merged by human /prm (e20705e86e), unchanged.

## Original prompt

# The imaging `features/advanced/los_halos` example needs improving and padding out before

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
Witness: `scripts/group/features/advanced/los_halos/` runs to completion under the smoke profile with at least one LOS halo at a redshift distinct from the group redshift, and its `model.info` places that halo on its own plane rather than the group plane — the distinction the prose must teach, made checkable.
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-04-27 (backfilled from git)

The imaging `features/advanced/los_halos` example needs improving and padding out before adapting to group.

Once the imaging version is more complete, adapt it to the group context in
`scripts/group/features/advanced/los_halos/`.

For group lenses, line-of-sight halos at different redshifts from the main group introduce additional
deflections via multi-plane lensing. The distinction between "extra galaxies at the group redshift"
(which are already modeled) and "LOS halos at other redshifts" must be clearly explained.

<!-- formalised retroactively by the Intake (Conception) Agent on 2026-07-08 -->

## Answers from the human
- Q39 (2026-11-27, shift 2026-11-26-pm2 question on autolens_workspace#703): (a) wait for #701, then build the plan in #703 as written. #701 merged 2026-11-27T10:57Z; claim released. https://github.com/PyAutoLabs/autolens_workspace/issues/703#issuecomment-7216556772
