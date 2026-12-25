- completed: 2026-12-25
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/965
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/964 (merged 6094db0753)
- insight-pr: https://github.com/PyAutoLabs/PyAutoInsight/pull/60 (merged 458d583c54)
- pulse-pr: https://github.com/PyAutoLabs/PyAutoPulse/pull/123 (merged 3d3d81741f)
- approved: merged on the human's message in chat, "make sure on all PyAuto repos all prs are merged up to tondate"
- merge order: PyAutoBrain, PyAutoInsight, PyAutoPulse, as the PRs asked.
- summary: a campaign card can no longer route its results to the Cortex. The one live card that did, `multi_galaxy_hard_nss_phase1`, lost only that route.

## Original prompt

# Adaptation: stop sending results to the Cortex

Type: refactor
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoPulse
- PyAutoInsight
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: active
Filed: 2026-12-24
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/965
Consequence: judge
Witness: A card whose routes include `cortex` is refused with a reason by the Brain, Pulse and Insight card checks alike, and `adaptation rule` no longer takes or returns a Cortex line. A card with `pulse`, `insight` or `memory` behaves as before.
Review-minutes: 10
Unattended: never
Lane: any

## Decision

Asked in chat on 2026-12-24 (PyAutoBrain#963) whether Adaptation should still be able to send results to the Cortex, the human answered "No". It follows from the ruling that a physiology process belongs to software or to science, never both.

## What allows it today

- `agents/physiology/process_adaptation.py`: `ROUTES` holds `cortex`, and `rule` takes a `cortex` line, checks it with `cortex_row` and returns it.
- `tests/test_adaptation_verdict.py`, `agents/conductors/batch/AGENTS.md`, `agents/conductors/batch/_status.py` and `AUTONOMY.md` mention the Cortex. Check which mentions are about this.
- PyAutoPulse `pulse/card.py` and PyAutoInsight `insight/card.py` mirror the card shape. The three change together. `tests/test_adaptation_cards.py` runs one table through them.

## Steps

1. Find any existing Pulse or Insight card that routes to `cortex`. Report them to the human before refusing the route, since a refused card stops its campaign task.
2. Remove the route from the three card checks and their docs.
3. Remove the Cortex line from `adaptation rule` and its command, with `cortex_row` if nothing else uses it.
4. Simplify the route check in `_metacognition.py` if the shared check now covers it.

Old rulings and records stay as they are. Do not change the Cortex, and do not design a science process.
