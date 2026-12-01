# Maintenance noise source files judge drafts for intentional log lines

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoHeart
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Issued: 2026-12-01
Consequence: judge
Witness: On the live board, `batch maintain --dry-run --sources noise` no longer lists the TEST MODE and multiprocessing-hint keys, and reports them as "expected: N". The remaining keys are unchanged.
Review-minutes: 14
Unattended: never
Lane: local-dev

## What happened

The first live read of the M7d `noise` source (2026-11-30) gave 30 keys: 10 for PyAutoGalaxy, 10 for autogalaxy_workspace and 10 for autolens_workspace. Several are messages the code emits on purpose, not defects:
- `TEST MODE <n> (bypass + likelihood)` / `(reduced iterations)` log lines from `autofit.non_linear.search.test_mode_bypass`, which appear in every smoke run;
- the multiprocessing hint from `autofit.non_linear.search.runtime` ("… environment variables are not …").

Each becomes a `judge` draft and competes for the shared judge cap (3) with real findings.

## What it should do

Add a curated list of expected messages, held in one reviewed place and keyed by `<warncls>:<module>:<msg pattern>`. The noise source (or Heart's noise block) drops matching rows before filing and reports their count separately. Decide the list's home: Heart's `cli_noise` aggregation, or Brain's `_maintain` noise source.

<!-- formalised by the Intake (Conception) Agent on 2026-11-30 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/c5a0a3ac-2339-45ec-9b8d-7385056160ab/scratchpad/intake5/3_noise_expected_message_allowlist.md -->
