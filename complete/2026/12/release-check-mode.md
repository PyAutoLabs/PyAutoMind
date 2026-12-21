## release-check-mode
- issue: https://github.com/PyAutoLabs/autofit_inference/issues/23
- completed: 2026-12-21
- workspace-pr: https://github.com/PyAutoLabs/autofit_inference/pull/24
- approved: human 2026-12-20 in chat ("Add a release-check mode", then plan approval: "i approve but going bed so dont start until tomorrow"); merged by human "/prm on #24" 2026-12-21
- heart: organism Heart RED at start 2026-12-21; human dev override "Proceed under override"; scoped dev-ship gate GREEN at ship, override not exercised
- summary: `--wave 2 --release-check` runs a wave-2 gaussian_x3 cell at the installed PyAutoFit instead of the wave pin; rows stamped `release_check: true` with their real commit, judged under gaussian_x3@2 at write time; refused without a --results-root outside results/searches/, for correlated_nd, or off wave 2; `_wave2.admit` and every results/searches scanner skip them. Witness: NSS 50-step seed 0 at 2026.12.20.1 (6bbd287f) reproduced the pinned seed 0's ln Z_norm (137.146). The runner's verdict path reproduces the catalogue's 29/50 on data_seed1, so the first live Adaptation card (PyAutoInsight#55, gaussian-x3-release-drift / nss_blend_release_check) compares like with like. Gotchas: rows land at <results-root>/results/searches/...; a row's `version` is the source checkout's stale __version__, compare by pyautofit_commit.

## Original prompt

# autofit_inference: a release-check mode for wave-2 search cells

Type: feature
Target: autofit_inference
Repos:
- autofit_inference
Themes:
- inference
- adaptation
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Lane: any
Filed: 2026-12-20
Issued: 2026-12-21
Issue: https://github.com/PyAutoLabs/autofit_inference/issues/23
Witness: `scripts/gaussian_x3_blend/searches/nss/gaussian_x3.py --settings n_live_200_mcmc_steps_50 --config-name local_jax_cpu_fp64 --data-seed 1 --wave 2 --release-check --results-root results/release_checks/pyautofit_<release> --seed 0` runs at the installed PyAutoFit (not the wave pin), writes one row under that root stamped `release_check: true`, `protocol_id: gaussian_x3@2` and its real autofit commit, and `_protocol.verdict` judges it against the committed reference; the same command without `--release-check` is still refused off the pin, and `--release-check` with no `--results-root`, or one under `results/searches/`, is refused; `judge_wave2.py --check`, the catalogue and the exporter are unchanged.

## Request (verbatim, human in chat 2026-12-20)

"Add a release-check mode"

(chosen from: "Add a release-check mode to autofit_inference first: a small harness PR through `/start_dev`: a flag such as `--release-check` that runs a wave-2 menu cell at the installed revision, seeds it the wave-2 way, stamps the row `release_check: true` with its real commit, and refuses any results root under `results/searches/`, with tests.")

## Why

The first live Adaptation campaign card (Insight campaign `gaussian-x3-release-drift`, task
`nss_blend_release_check`, card approved by the human in chat 2026-12-20: "Approve the card")
re-runs af.NSS `n_live_200_mcmc_steps_50` on `gaussian_x3_blend` data_seed1, jax_cpu, at
PyAutoFit 2026.12.20.1, search seeds 0-29, and judges the rows under `gaussian_x3@2` against
wave 2's 158/250. Today `wave_refusal()` in `scripts/misc/searches/_runner.py` refuses every
wave-2 run off `_wave2.PYAUTOFIT_PIN`, by design (a scored row comes only from the pin), and a
wave-1 run seeds NSS differently (`seed_kwarg_for`). The card cannot run without this mode.

## What to build

- A `--release-check` flag on the shared leaf CLI (`_autofit_inference_cli.py`), valid only with
  `--wave 2`.
- With it, the runner skips the pin refusal but keeps every other wave-2 check (menu settings,
  deferrals, wave-2 seeding), and stamps the row `release_check: true` beside its real
  `library_revisions` / `pyautofit_commit`, still `protocol_id: gaussian_x3@2`.
- Refused unless `--results-root` is given and resolves outside `<repo>/results/searches/`, so
  the wave-2 judge, the catalogue and the exporter (which scan only `results/searches/`) never
  see these rows.
- Defence in depth: the wave-2 admission (`_wave2.admit`) and the catalogue/exporter refuse or
  skip a row stamped `release_check: true` if one is ever copied into `results/searches/`.
- Tests for each refusal and for the stamped row; README/AGENTS note on what a release check
  is and that it never feeds the scored wave.

## Out of scope

- Running the release check itself (the Adaptation shift's worker does that).
- Any change to the wave-2 rows, catalogue, accounting or protocol thresholds.
- correlated_nd release checks (a later card may add them).
