- completed: 2027-01-01

Retired on the human's command in chat (2027-01-01), with no open work in it. Rounds 1 and 2 shipped on 2026-08-23, and its item 2 was overtaken on 2026-11-05. Not done, because no morning showed the need: hygiene sensors which run in CI (item 1). File a new draft for that, or for a new gap of the board.

## Original prompt

# Brain board follow-ups: what real mornings surface

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Themes:
- dashboard
- mind-workflow
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: none — a living catch-all ("pick up only when a real morning shows the need"); each item gets its own witness when it is filed as a task.
Review-minutes: 20
Unattended: ready
Lane: any
Filed: 2026-08-23

The living catch-all for Brain-board gaps found by actually using it as the
morning door. Two rounds already shipped from this prompt (2026-08-23, both
via branch `claude/pyautobrain-dashboard-o33z4r`):

- **Round 1** (PyAutoBrain#254 + the boards-footer arc): README dashboard
  paragraph, per-conversation community chips, the cross-board footer on all
  six boards, the Brain row on the organism router.
- **Round 2** (readiness/devbox/trend arc, with PyAutoHeart#160 publishing
  `board.json`): the Readiness & release section consumes the Heart's
  structured blockers verbatim (their own `/bug` prompts as chips) plus the
  Hands headline; ⏸ blocked-gate annotations render inline; `board publish`
  (morning.sh's last step) pushes the dev-box observation — hygiene pre-scan
  rows + worktree state, age-stamped, stale at 48h, dropped at 7d; the
  autonomy log's tail renders as a section; the header carries the
  self-carrying "N need you" trend sparkline.

Remaining candidates — pick up only when a real morning shows the need:

1. **Cloud-safe hygiene sensors in CI** — some hygiene modes (dep-cap drift,
   optdeps/extras) could run in brain_board.yml against fresh checkouts,
   making those rows live rather than devbox-stamped. Only worth it if the
   devbox stamp proves too stale in practice.
2. **Sweep lists single-sourced** — `bin/overnight_status.sh` and
   `bin/version_drift.sh` read `config/policy.yaml board:` instead of their
   own copies (the keep-in-step comments then come out).
   **Overtaken 2026-11-05:** both `board:` lists were deleted from
   policy.yaml (41ec5c5 `version_stamps`, e6a48ff `overnight_jobs`) and the
   board no longer collects either sweep, so each script's list is the only
   copy. The stale keep-in-step comments were corrected on PyAutoBrain branch
   `claude/pyautomind-queue-management-vdiv9c`; nothing else remains here.
3. **Whatever a week of mornings surfaces** — append here before starting.

Filed separately, because it is not a nit: **`board_without_gh.md`** (umbrella archived 2026-09-17 under `complete/archive/epics/`; phase 2 shipped 2026-11-03, record `complete/2026/11/board-without-gh-phase2-legs.md`) — the
eleven legs that read GitHub through `gh api` are dark in a remote session,
which has no `gh`. A mobile morning is mostly blind until that is closed.
