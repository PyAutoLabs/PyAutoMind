# Re-base planned review minutes on the pilot's actual minutes (plans run 4-5x high)

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: active
Issued: 2026-11-29
Filed: 2026-11-29
Epic: autonomous-orchestrators
Consequence: judge
Witness: `review-minutes-planned` for a new brief, and the sizing faculty's per-task review cost, are derived from (or calibrated against) the recorded `review-minutes-actual`; replayed on the 22 pilot rows, the median actual/planned ratio is within 0.75-1.25; tests cover the calibration
Review-minutes: 15
Lane: any
Unattended: never

Filed from the 4c pilot close-out write-up (PyAutoBrain#574, 2026-11-29; doctrine PR PyAutoBrain#755; ledger `batches/pilot/pilot.md`).

The pilot target was planned vs actual review minutes within 25 % by the sixth shift. It was never met, always in the safe direction: 835 planned vs 168 actual over 22 rows, median actual/planned 0.17 (live rows with work: 0.22, range 0.11-0.44). The last five briefs planned 30-45 minutes and each took 5. The largest real review was 20 minutes (2026-11-16-pm).

Re-base the planned figure (brief `review-minutes:`, the sizing faculty's review cost per task, any per-tier defaults) on the recorded actuals in `batches/*.md` (`review-minutes-actual:`). A too-high plan makes the budget refuse work that would fit.


## Folded in 2026-11-29: shadow baselines log the human's development time

(was `draft/feature/pyautobrain/shadow_baseline_logs_human_dev_time.md`, folded into this task by the approved plan, PyAutoBrain#758)

Filed from the 4c pilot close-out write-up (PyAutoBrain#574, 2026-11-29; doctrine PR PyAutoBrain#755; ledger `batches/pilot/pilot.md`).

The pilot's "verified work per review-minute" measure came out 0.14 merges/min live vs 1.14 shadow, but the two are not like-for-like: shadow minutes counted only the human's review of their own merges, not the development time behind them, while live minutes cover the whole human cost. The data cannot say whether live beats the baseline on a fair count.

For any future shadow baseline, record the human's development time in the window as well, and define the comparison (merges per total human minute).
