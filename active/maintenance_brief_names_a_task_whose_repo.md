# Maintenance brief names a task whose repo is claimed, so it never starts

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: safe
Priority: normal
Status: formalised
Issued: 2026-12-01
Consequence: judge
Witness: A replay of the 2026-11-30-pm brief against that `active.md` passes over the config task with "repo autolens_workspace claimed by maint-escapes-interferometer-pixelization" and names the next eligible judge prompt in its place. A test fails on base.
Review-minutes: 9
Unattended: never
Lane: local-dev

## What happened

In live maintenance shift 2026-11-30-pm (PyAutoMind#617), `batch brief --new --maintenance` named `maint_config_autolens_workspace_config_general_yaml_output_fit_dil` under `tasks:`. Its repo, autolens_workspace, was claimed in `active.md` by `maint-escapes-interferometer-pixelization`, whose PR (autolens_workspace#726) was awaiting `/prm`. The watcher skipped the task with "repo autolens_workspace claimed by …", so the shift ran 1 of 2 named tasks. The judge cap of 3 had passed over other filed drafts (the PyAutoFit slow test, the PyAutoGalaxy noise draft), and the PyAutoGalaxy one was also repo-claimed.

## What it should do

When the brief composes `tasks:`, pass over a generated prompt whose target repo is claimed in Mind `origin/main` `active.md`, with the reason in `### Passed over` (as it already does for a claimed prompt). Then name the next eligible prompt in that tier, up to the cap. `brief --check` should warn on a named task whose repo is claimed.

<!-- formalised by the Intake (Conception) Agent on 2026-11-30 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/c5a0a3ac-2339-45ec-9b8d-7385056160ab/scratchpad/intake5/1_brief_passes_over_claimed_repo.md -->
