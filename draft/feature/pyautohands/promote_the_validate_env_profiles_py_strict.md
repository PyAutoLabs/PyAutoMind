# Promote the validate_env_profiles.py --strict-declarations set-override WARNING to an ERROR. PyAutoHands#347 (2026-12-03) added…

Type: feature
Target: PyAutoHands
Repos:
- autolens_workspace_test
- PyAutoHands
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the validator reports the set-override case as an error (test updated), and the strict validator run over every workspace repo still reports 0 errors.
Review-minutes: 9
Unattended: ready
Lane: local-dev

Promote the validate_env_profiles.py --strict-declarations set-override WARNING to an ERROR. PyAutoHands#347 (2026-12-03) added the `test_mode` setting token to the `__Env__` declaration and a warning for any profile `overrides:` entry whose `set:` equals a setting token's values exactly (no `unset:`), telling the author to declare `ENV: test_mode` in-file instead. It was a warning only so a workspace's CI stayed green between the PyAutoHands merge and autolens_workspace_test#382, which removed the one matching override. Now no workspace carries one, so make it an error (keep the comment's rationale updated), update the validator docstring tier list and docs/env_profile_redesign.md §10, and flip the test. First check every workspace's config/build/profile_*.yaml with the strict validator to confirm zero matches before promoting. Human goal: work towards no exceptions and simplify when scripts run. Record: complete/2026/12/env-test-mode-token.md.

Witness: the validator reports the set-override case as an error (test updated), and the strict validator run over every workspace repo still reports 0 errors.

<!-- formalised by the Intake (Conception) Agent on 2026-12-03 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/a95a1771-cea7-4512-a7dd-195676adf9b9/scratchpad/raw_promote.md -->
