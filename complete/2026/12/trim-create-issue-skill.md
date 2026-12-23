`skills/create_issue/SKILL.md` is under its 200-line budget (219 to 199); the long-form detail is in the new `skills/create_issue/reference.md`. Merged by [PyAutoMind#660](https://github.com/PyAutoLabs/PyAutoMind/pull/660) (issue #659).

- Patch written by shift 2026-12-23-am, which could not commit PyAutoMind code and parked as Q72; shipped from an attended chat on the human's answer (option 1).
- Independent review CLEAN; 1,091 tests passed. One line of headroom is left: put further detail in `reference.md`.
- Not yet seen: the Witness, the key absent from a fresh hygiene ledger day.

## Original prompt

# Maintenance: PyAutoMind/skills/create_issue/SKILL.md breaks the `skill-200` token-load budget (219 > 20

Type: maintenance
Target: pyautomind
Repos:
- PyAutoMind
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-23
Consequence: judge
Witness: the key is absent from a fresh hygiene ledger day whose mode is complete
Review-minutes: 9
Lane: local-dev
Unattended: ready
Issued: 2026-12-23
Verified: 2026-12-23 0827e6ea (PyAutoMind)
Source-key: tokens:PyAutoMind:skills/create_issue/SKILL.md:skill-200

**Re-check first.** Filed from the `hygiene:tokens` source (published hygiene ledger, day 2026-12-23, 10.6 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:tokens`, key `tokens:PyAutoMind:skills/create_issue/SKILL.md:skill-200`):
> PyAutoMind/skills/create_issue/SKILL.md breaks the `skill-200` token-load budget (219 > 200 lines)

**Action.** Trim the file under its budget: move detail verbatim into the skill's `reference.md` (or the organ's REFERENCE.md); no rule, gate or refusal is removed.

Evidence:
```json
{
 "action": "trim the file under its budget: move detail verbatim into the skill's `reference.md` (or the organ's REFERENCE.md); no rule, gate or refusal is removed",
 "date": "2026-12-23",
 "ledger_evidence": {
  "budget": 200,
  "measured": 219,
  "unit": "lines"
 },
 "mode": "tokens",
 "mode_count": 1,
 "mode_status": "finding",
 "reference": "skill-200",
 "sha": "266ec95337e33a4f69f2df8f3c6c3d156c631219"
}
```

Paths: `skills/create_issue/SKILL.md`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: tokens:PyAutoMind:skills/create_issue/SKILL.md:skill-200 -->
<!-- filed 2026-12-23 by the maintenance writer (PyAutoBrain#733) -->

## Answers from the human
- Q72 (2026-12-23, shift 2026-12-23-am question on PyAutoMind#659): Option 1: a non-shift session applies the posted patch, reviews it and opens a PR. https://github.com/PyAutoLabs/PyAutoMind/issues/659#issuecomment-7992718687
