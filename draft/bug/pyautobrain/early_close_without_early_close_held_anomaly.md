# Shift closed early with tasks held, but no `early-close-held` anomaly (UNVERIFIED)

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- autonomy
- orchestration
Difficulty: small
Autonomy: human-required
Priority: medium
Filed: 2026-12-09
Epic: physiology-life
Consequence: judge
Lane: local-dev

## What happened

In run 1 of the live attention check (PyAutoBrain#837, 2026-12-09), the shift closed
early at 10:56:23Z, on the same tick attention session #2 ended, while t2 and t3 were
still held by the branchless claim `legacy-holder`. No `early-close-held` anomaly was
recorded, so Autonomic got no look before the close (the phase 5 rule: a running session
holds an early close, and early-close-held earns one session per shift).

Not yet diagnosed: it may be that the close fires on the tick a session ends, before
`result["early_close_holds"]` is computed, or that holds from a branchless claim are not
counted as holds. Reproduce first from the slot files of run 1
(copied to `Science/scratch/physiology_attention_live_check/run1_slot/` on the laptop;
the task worktree is gone; record `complete/2026/12/physiology-life-attention-live.md`),
e.g. with `_reflexes.replay(slot)`.

Witness: a test where a session ends on the tick an early close becomes ready with tasks
held, and `early-close-held` fires (or the close waits a tick).
