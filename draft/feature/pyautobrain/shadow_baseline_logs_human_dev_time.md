# Shadow baselines log the human's development time, so work per review-minute compares like with like

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Consequence: glance
Witness: the shadow-brief and pilot-ledger instructions (batch AGENTS.md, `batches/pilot/pilot.md` header) ask for a `dev-minutes-actual` (or equivalent) at check-in on a shadow row, and the digest/ledger carries it; documented how work per minute is computed for shadow vs live
Review-minutes: 10
Lane: any
Unattended: never

Filed from the 4c pilot close-out write-up (PyAutoBrain#574, 2026-11-29; doctrine PR PyAutoBrain#755; ledger `batches/pilot/pilot.md`).

The pilot's "verified work per review-minute" measure came out 0.14 merges/min live vs 1.14 shadow, but the two are not like-for-like: shadow minutes counted only the human's review of their own merges, not the development time behind them, while live minutes cover the whole human cost. The data cannot say whether live beats the baseline on a fair count.

For any future shadow baseline, record the human's development time in the window as well, and define the comparison (merges per total human minute).
