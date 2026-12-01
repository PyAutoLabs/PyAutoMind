## maint-shift-rough-edges
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/790
- completed: 2026-12-01
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/793
- summary: Four rough edges from maintenance shift 2026-11-30-pm (PyAutoMind#617), fixed in one PR with one commit each. (1, 8855dc3) The maintenance brief passes over a generated prompt whose declared repo is claimed in active.md, before the cap, so the next eligible prompt is named; `brief --check` warns. (2, 764be41) Watcher /prm wait: maint-shift-watcher-prm-wait. (3, b66610c) ci-verdict MERGED: maint-shift-ci-verdict-merged. (4, b50f5b6) Heart-ack ruling (a): maint-shift-heart-ack-ruling.
- decision: item 1 takes the prompt's repos from `grade()["declared_repos"]` (the watcher's claim gate), not ruling (c)'s `_prompt_repos`, which also counts repos named in the body and would pass over tasks the watcher would start.
- traps: the tenant firewall refuses real owner and repo names in Brain organ code, tests included. Replays of real active.md claims must use ExampleOrg / demo_workspace, plus a fixture that adds the placeholders to `_sizing.KNOWN_REPOS` (5aa5a41).
- related: complete/2026/12/noise-expected-messages.md (draft 3 of the same intake batch, PyAutoBrain#792)

## Original prompt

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
