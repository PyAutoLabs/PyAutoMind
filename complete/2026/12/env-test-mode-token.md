Workspace scripts can now declare test mode themselves: `ENV: test_mode` in the `__Env__` section sets `PYAUTO_TEST_MODE=2`, `PYAUTO_SMALL_DATASETS=1` and `PYAUTO_FAST_PLOTS=1` in every profile. It replaced the last release-profile override in autolens_workspace_test.

## What shipped
- **PyAutoHands#347**: `ENV_SETTING_TOKENS` in `autohands/env_config.py`, separate from the releasing table (allowlist guard unchanged). Setting tokens apply before releasing tokens, so `test_mode full_datasets` is test mode at full resolution. `test_mode` with `real_search`/`real_output` raises. Validator: round-trip check for set values; `--strict-declarations` warns on an override whose `set:` equals a setting token's values. Docs §10. 673 tests pass (4 local-only `test_tombstone` sdist failures, same on main); control fails 6 new tests. A follow-up commit reworded a comment that named a workspace (PyAutoMind tenant firewall).
- **autolens_workspace_test#382**: six `misc/database/scrape/` scripts declare `test_mode` (`scaling_relation.py`: `test_mode full_datasets`); `profile_release.yaml` override removed. Resolved env identical before/after under both profiles; strict validator 0/0; six pass under both profiles.

Net run-rule exceptions: 1 removed, 0 added.

## Follow-ups (not filed)
- Promote the set-override warning to an error now that no workspace carries a matching override.
- Inventory remaining run exceptions across workspaces (`no_run` tags, profile overrides such as autolens_workspace `interferometer/features/datacube/delaunay`, in-script forced test modes, smoke demotions).

## Original prompt

# Let workspace scripts declare test mode in their `__Env__` section

Type: feature
Target: PyAutoHands
Repos:
- PyAutoHands
- autolens_workspace_test
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Issued: 2026-12-03
Consequence: judge
Witness: the `misc/database/scrape/` override is gone from `profile_release.yaml`; the six scrape scripts declare the token; the profile validator passes; and the six run at test mode 2 under both the smoke and release profiles (runner logs show the resolved env).
Review-minutes: 9
Unattended: ready
Lane: local-dev

@PyAutoHands @autolens_workspace_test

The human (2026-12-03): work towards no exceptions and simplify the rules of when workspace scripts run. "Getting them out of the exception is the key point."

Add a declaration token to the `__Env__` header section that workspace scripts already use (PyAutoHands `autohands/env_config.py`, next to `jax`, `full_datasets`, `real_search` and `real_output`). With it, a script can say "run me under test mode" itself, in every profile, instead of a config file listing paths.

- What the token sets: `PYAUTO_TEST_MODE=2`, and small datasets and fast plots as appropriate. Decide whether that is one token or a pair.
- It mirrors `real_search` inverted. `real_search` unsets test mode in both profiles; the new token sets it in both.
- It keeps Heart's `docs/release_validation.md` default (test mode 0 for `*_workspace_test`). Only scripts that declare the token deviate, and they say so in their own header.
- The resolver, the profile validator and the docs on `__Env__` tokens need updating.

**Order:** unblocked 2026-12-03: the override this replaces merged in autolens_workspace_test#381 (record `complete/2026/12/scrape-scripts-test-mode.md`).

**First consumer:** autolens_workspace_test's `config/build/profile_release.yaml` has a `misc/database/scrape/` path override setting test mode 2, small datasets and fast plots. It was added 2026-12-03 by human ruling, in the scrape-scripts-test-mode task (autolens_workspace_test#380), as the first deliberate exception to the test-mode-0 rule. Replace it with per-script declarations in the six `misc/database/scrape/*.py` scripts, so no profile override remains. Smoke behaviour must be unchanged.

**Follow-on, not in scope:** inventory the other run exceptions across workspaces (`no_run` entries by tag, profile overrides, in-script forced test modes such as `misc/aggregator/*`, and smoke allowlist demotions), and convert what can be converted to declarations.

Context: `Science/scratch/release_test_mode_assessment_2026-12-03/REPORT.md` (shows the token route needs no Heart spec change and that `real_search` applies to both profiles).

Witness: the `misc/database/scrape/` override is gone from `profile_release.yaml`; the six scrape scripts declare the token; the profile validator passes; and the six run at test mode 2 under both the smoke and release profiles (runner logs show the resolved env).

<!-- formalised by the Intake (Conception) Agent on 2026-12-03 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/a95a1771-cea7-4512-a7dd-195676adf9b9/scratchpad/intake_raw.md -->
