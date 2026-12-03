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
Blocked-by: active/maint_no_run_autolens_workspace_test_misc_database_scrape_multi_an.md (task scrape-scripts-test-mode: its autolens_workspace_test PR adds the release override this replaces, and must merge first)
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

**Order:** start after the autolens_workspace_test PR from task `scrape-scripts-test-mode` (branch `feature/scrape-scripts-test-mode`) merges, since it adds the override this replaces.

**First consumer:** autolens_workspace_test's `config/build/profile_release.yaml` has a `misc/database/scrape/` path override setting test mode 2, small datasets and fast plots. It was added 2026-12-03 by human ruling, in the scrape-scripts-test-mode task (autolens_workspace_test#380), as the first deliberate exception to the test-mode-0 rule. Replace it with per-script declarations in the six `misc/database/scrape/*.py` scripts, so no profile override remains. Smoke behaviour must be unchanged.

**Follow-on, not in scope:** inventory the other run exceptions across workspaces (`no_run` entries by tag, profile overrides, in-script forced test modes such as `misc/aggregator/*`, and smoke allowlist demotions), and convert what can be converted to declarations.

Context: `Science/scratch/release_test_mode_assessment_2026-12-03/REPORT.md` (shows the token route needs no Heart spec change and that `real_search` applies to both profiles).

Witness: the `misc/database/scrape/` override is gone from `profile_release.yaml`; the six scrape scripts declare the token; the profile validator passes; and the six run at test mode 2 under both the smoke and release profiles (runner logs show the resolved env).

<!-- formalised by the Intake (Conception) Agent on 2026-12-03 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/a95a1771-cea7-4512-a7dd-195676adf9b9/scratchpad/intake_raw.md -->
