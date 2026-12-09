# Physiology-life follow-up: the Heart stale exemption per pick in a two-process shift

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- autonomy
- orchestration
Difficulty: medium
Autonomy: human-required
Priority: low
Filed: 2026-12-09
Epic: physiology-life
Consequence: judge
Lane: local-dev
Unattended: never

## Request (human, 2026-12-09)

Deferred from phase 6a, 6b and 6c plan approval (PyAutoBrain#843). The Homeostasis Heart
stale exemption (`_batch.py`, `_brief.homeostasis_only`) holds only when every process
block is Homeostasis, and it is checked once at launch, before any pick exists. In a
two-process shift a Growth block therefore needs a fresh Heart for the whole shift. The
alternative is a per-pick rule: under STALE a Homeostasis pick may launch and a Growth
pick may not. That needs a Heart read at each spawn, which is new behaviour for the
watcher and must stay inside AUTONOMY.md "The watcher's network surface" (reading the
local Heart snapshot, not a network call, is the likely shape).

## Witness (to settle at planning)

A two-process brief launched under a STALE Heart with no heart-ack starts its Homeostasis
picks and refuses its Growth picks with a reason naming the stale Heart.
