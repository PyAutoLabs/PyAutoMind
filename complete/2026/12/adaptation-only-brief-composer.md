## adaptation-only-brief-composer
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/882
- completed: 2026-12-21
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/883
- approved: human 2026-12-21 in chat ("Fix composer first (Recommended)", then "Approve and override"); merged by human "Run /prm on #883"
- heart: organism Heart RED at start; human dev override "Approve and override"; scoped dev-ship gate GREEN after a Heart tick at ship, override not exercised
- summary: `batch brief --new --processes adaptation=K --campaigns <ids>` composes an Adaptation-only shift brief (one Adaptation block, the dev composer's shared keys, no queue.md entry taken, keep-Heart-green lane held via ADAPTATION_ONLY_HOLD, merge-cap with Adaptation merging nothing); every other combination byte-identical. 46 new tests; suite 4286 passed. Gotchas: `batch plan --brief` lists no campaign steps (they join only in the watcher's tick); a temp Mind worktree beside folders named PyAutoPulse/PyAutoInsight makes organ_beside read those. Unblocks the first live Adaptation shift (insight:gaussian-x3-release-drift).

## Original prompt

# Brief composer: compose an Adaptation-only shift brief (`--processes adaptation=K`)

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- adaptation
- physiology
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Lane: any
Epic: autonomous-orchestrators (follow-up to PyAutoBrain#879)
Filed: 2026-12-21
Issued: 2026-12-21
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/882
Witness: `batch brief --new <slot> --processes adaptation=100 --campaigns insight:gaussian-x3-release-drift --shadow --out <tmp>` writes a brief whose `processes:` holds exactly one block, `adaptation` (share and campaigns only), with the dev composer's shared keys (header, goals, review-minutes, lanes, token-budget, ral-allowance) and no Growth `tasks:`/`backlog:`/`scoped:`; `batch brief --check` and `batch plan --brief` read it as one Adaptation block that plans only the campaign step and merges nothing; growth+homeostasis, growth+adaptation and growth+homeostasis+adaptation composer output is byte-identical to main's.

## Request (human in chat 2026-12-21)

"Fix composer first (Recommended)" — chosen over launching the first live Adaptation campaign with
`growth=1,adaptation=99`, after the human asked for an Adaptation-only shift ("Adaptation only
(Recommended)").

## Why

The first live Adaptation campaign (Insight `gaussian-x3-release-drift`, PyAutoInsight#55 merged)
should run as a one-variable shift. `parse_process_shares` in
`agents/conductors/batch/_batch.py` refuses `adaptation=K` without `growth` ("name growth beside
adaptation — the shared keys come from the dev composer"), and growth must be 1-100 %. With
`growth=1` Growth starts at 0 sessions, but `_allocate.allocate` hands it Adaptation's idle sessions
once the campaign parks, and its block names ~20 queue tasks. The shift side already reads an
Adaptation-only brief (`tests/test_adaptation_review_fixes.py::ADAPT_ONLY`,
`tests/test_brief_processes.py::test_an_adaptation_only_brief_takes_no_mind_task`); only the
composer refuses it.

## What to build

- `parse_process_shares`: accept `adaptation=K` alone (1-100). Keep refusing `homeostasis` alone,
  `growth` alone, and every other current refusal.
- `new_process_brief` / `_main_process_brief`: with only an adaptation share, still take the shared
  keys from the dev composer's output (it is run for them), drop Growth's `tasks:`/`backlog:`/`scoped:`,
  write the one Adaptation block, and a `merge-cap:` line that says Adaptation merges nothing.
  The printed per-process line still appears.
- `skills/shift/shift.md` (and the batch reference if it names the rule): an Adaptation-only shift is
  `--processes adaptation=K --campaigns <ids>`.
- Tests: the parser, the composed text (one block, shared keys present, no Growth keys), `brief --check`
  and `batch plan --brief` on the composed brief, and a byte-identical regression of the existing
  process combinations against main.

## Out of scope

- Any change to the tick, allocator, scope or check rules for Adaptation-only briefs (already supported).
