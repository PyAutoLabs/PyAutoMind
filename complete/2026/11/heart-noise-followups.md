Merged PyAutoHeart#390 on 2026-11-30 (human `/prm`), closing PyAutoHeart#389. These are the CLI-noise follow-ups from the auto batch of 2026-11-30, issue-only with no prompt file.

- `skills/cli_noise_clean/SKILL.md` now reads the board's `performance.noise` block (M7c) instead of a local baseline file.
- The discard steps in `smoke-tests.yml`, `workspace-validation.yml` (both) and `no-run-retime.yml` drop `cli_noise.json` and `retime_skips.json`, so workspace commits never carry them.

Evidence:
- **Tests:** in `tests/test_workflow_wiring.py`. Suite 1762 passed. CI 2/2 green at `22a4c2a`; merged as `afac1ca`.
