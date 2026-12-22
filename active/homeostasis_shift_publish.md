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
