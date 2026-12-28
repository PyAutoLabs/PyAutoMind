- completed: 2026-12-28
- pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/974
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** a head commit under 120 s old whose only checks come from outside apps reads PENDING. It could read GREEN.
- **Decision:** repositories with only outside checks can wait up to two minutes.
- **Follow-up filed:** `draft/bug/pyautobrain/ci_verdict_ignores_how_recently_a_commit.md`, for an old commit that was only just pushed.

## Original prompt

# ci-verdict can read GREEN before Actions has registered

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- ci-verdict
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: a head commit under 120 s old whose only check run is a successful one from an outside app reads PENDING; the same head after 120 s, and every head with an Actions run, keep their verdicts.
Review-minutes: 5
Unattended: ready
Lane: any

For the first 120 s after a commit, `ci-verdict` holds a PR with no checks, or with commit statuses only, as PENDING (PyAutoBrain#973). A **check run** from an outside app is not held. If it passes before GitHub Actions registers its runs, the verdict is GREEN and `/prm` could merge before the tests start.

It was left because waiting for an Actions run delays repositories that use only outside checks, by up to two minutes. Decide whether that delay is acceptable. The code is `bin/ci_verdict.py`.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/ci_verdict_can_read_green_before_actions_registers.md -->
