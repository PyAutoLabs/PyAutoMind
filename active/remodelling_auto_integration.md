# Remodelling — Allocate bounded read-only reviews in Auto

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-22
Consequence: judge
Witness: Replay a mixed shift with recovery, insufficient capacity and a permitted review without launching a PR worker.
Review-minutes: 14
Unattended: never
Lane: any
Epic: remodelling
Phase: 6
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/950

Read the [epic ledger](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/pyautobrain/remodelling_source_code_refactoring_review.md) in Mind and apply its scientific safeguards. The human approved phases 4, 5 and 6 on 2026-12-23 (chat: "Do 4 5 6 auto mode").

Integrate explicit opt-in composition, _brief.py, _allocate.py and batch _orchestrator.py. Respect recovery precedence, claims, attention, session, time and token limits. Plan eligible scopes outside the watcher tick. Record selection, holds, exhaustion and completion even for zero findings. Test retries and disabled defaults. No source writes, automatic task filing, new scheduler or merge budget.
