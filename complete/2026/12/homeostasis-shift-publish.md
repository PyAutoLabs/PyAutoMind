The Homeostasis page rebuilds after each shift. The human ruled this in on 2026-12-22, with the new watcher permission. Merged on the human's "Merge both", 2026-12-22, CI 3/3 green.

- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/917
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/914

## What shipped
- `_orchestrator._board_dispatch`: once a closed live shift's record is pushed, one start of the workflow in `config/shift_board.yaml`, and at most one more when a late sweep amends the record. Never from a shadow or fake shift, never retried, 30 s limit, never fails the close. A blank `repo:` turns it off.
- `AUTONOMY.md` "The watcher's network surface", amendment 2026-12-22, with a revert condition.
- `tests/conftest.py` sets `PYAUTO_BOARD_DISPATCH=off`, so no test can start the real workflow.

## Verification
- Full suite: 4666 passed, 2 skipped. Independent review found no route to a third start or a start before a push; its findings (weak tests, an unrelated late op spending the spare start, a contradiction in AUTONOMY.md) are fixed, and the tests catch five deliberate breaks. The fixes were not reviewed again.

## Follow-ups (none filed)
- Check `<slot>/board.dispatched` after the first live shift closes: no real start has happened yet.

## Original prompt

# Rebuild the Homeostasis page after each shift

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: A closed live shift starts the board workflow once after its record is pushed; shadow, fake and failed starts change nothing else.

Plan approved by the human in chat 2026-12-22, issue https://github.com/PyAutoLabs/PyAutoBrain/issues/914.

The Homeostasis page rebuilds on a schedule, so a finished shift can take up to two hours to show. The human ruled on 2026-12-22 that it should also rebuild after each shift.

- [ ] When a live shift closes and its record is pushed, the shift watcher starts the Brain board workflow once; late arrivals may start one more
- [ ] Never from a shadow or fake shift; a failed start never holds up or fails the close
- [ ] Amend `AUTONOMY.md` "The watcher's network surface": this one workflow, no inputs, under the human's `gh` login
- [ ] The scheduled rebuilds stay as the backup
