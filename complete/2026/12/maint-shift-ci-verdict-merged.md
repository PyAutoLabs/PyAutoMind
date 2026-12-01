## maint-shift-ci-verdict-merged
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/790
- completed: 2026-12-01
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/793
- summary: Shipped as item 3 of maint-shift-rough-edges (commit b66610c). `ci-verdict` on a merged PR prints `MERGED (<sha>, <when>, by <who>)` with exit 3, never GREEN, and `--until` returns at once. `/prm` (prm.md, mcp.md, reference.md) and the close-out template skip the merge, check that no other session holds the close-out, then close out. `public-names` passes an already-merged PR, and `_digest.health_word` maps MERGED to its own word.
- see: complete/2026/12/maint-shift-rough-edges.md

## Original prompt

# ci-verdict reports GREEN on an already-merged PR

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: safe
Priority: low
Status: formalised
Issued: 2026-12-01
Consequence: judge
Witness: `ci-verdict` on a merged PR prints MERGED with its own exit code. A test with a merged-PR fixture fails on base.
Review-minutes: 9
Unattended: never
Lane: local-dev

## What happened

On 2026-11-30, `pyauto-brain ci-verdict PyAutoLabs/PyAutoBrain#789` printed `GREEN — mergeable_state clean` when the PR had already been merged at 19:18Z by another session. `/prm` then ran `gh pr merge`, which answered "already merged". The other session had closed the issue but not the Mind close-out, and that was hidden until checked by hand.

## What it should do

`ci-verdict` reads the PR's `state` / `merged_at`. For a merged PR it prints `MERGED (<sha>, <when>, by <who>)` with its own exit code, never GREEN. `/prm` treats MERGED as "skip the merge, go to the close-out" after checking that no other session holds the close-out.

<!-- formalised by the Intake (Conception) Agent on 2026-11-30 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/c5a0a3ac-2339-45ec-9b8d-7385056160ab/scratchpad/intake5/4_ci_verdict_reports_merged.md -->
