# Dev orchestrator pilot — one row per shift

The measurement ledger of the autonomous-orchestrators pilot (epic phase 4,
`draft/feature/pyautobrain/autonomous_orchestrators_epic.md` "What the pilot
measures"). It lives in a subfolder because every `batches/*.md` is read as a
batch record.

**Who writes what.** The shift watcher appends one row at the first tick after
`review-at:`, in the same commit as the record's `## Digest`. `mode` is
`shadow` for a `shadow: yes` brief (the baseline: the orchestrator proposes,
the human works as today) and `live` otherwise. The two cells marked `?` are
the **human's**, filled at check-in: `review-minutes-actual` (the minutes the
review really took — also the record's `review-minutes-actual:`) and
`overrules` (orchestrator picks or proposals the human would not have made).
Every other cell is the digest's counter of the same name.

**Shadow rows measure the human, not the orchestrator** (corrected
2026-11-04 after shift 1, PyAutoBrain#579). A shadow shift merges nothing, so
its `review-minutes-actual` is the minutes the human spent reviewing **their
own** work in the window (PRs, `/prm`, results; not the digest), and its
`merges` (also `?`) is the human's own merges in the window. That is the
baseline the live rows are measured against.

The target metric is verified merges (plus accepted drafts and packets) per
`review-minutes-actual`, against the shadow rows as the baseline.

**Columns added 2026-11-29 (PyAutoBrain#758/#759).** `review-minutes-planned` is
the brief's `review-minutes:` budget, a ceiling. `review-minutes-forecast` is the
planner's forecast: the summed per-task review estimates of the tasks the shift
dispatched (`-` on a shadow row, and on every row before 2026-11-29, which
recorded none). `dev-minutes-actual` is the human's development minutes in a
shadow window (`?` until filled at check-in; `-` on a live row, and on the
shadow rows before 2026-11-29, which logged review time only). The fair measure
is merges per (review + dev) minute for a shadow row and merges per review
minute for a live row. `batch calibrate` reports forecast against actual.

| slot | mode | review-minutes-planned | review-minutes-forecast | review-minutes-actual | dev-minutes-actual | merges | glance-auto-merges | reverts | overrules | pushes | drafts-filed | tokens | workers-crashed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-05-am | shadow | 30 | - | 5 | - | 11 | 0 | 0 | 6 | 0 | 0 | 0 | 0 |
| 2026-11-05-pm | shadow | 20 | - | 1 | - | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-06-am | live | 30 | - | 0 | - | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-06-pm | live | 30 | - | 5 | - | 0 | 0 | 0 | 0 | 0 | 0 | 233215 | 0 |
| 2026-11-13-am | shadow | 20 | - | 10 | - | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-14-pm | live | 15 | - | 5 | - | 1 | 1 | 0 | 0 | 0 | 0 | 568626 | 0 |
| 2026-11-14-pm2 | live | 30 | - | 5 | - | 1 | 1 | 0 | 0 | 2 | 0 | 778498 | 1 |
| 2026-11-14-pm3 | live | 20 | - | 5 | - | 0 | 0 | 0 | 0 | 2 | 0 | 498380 | 1 |
| 2026-11-16-pm | live | 45 | - | 20 | - | 2 | 0 | 0 | 0 | 0 | 0 | 2657915 | 0 |
| 2026-11-18-pm | live | 45 | - | 10 | - | 2 | 1 | 0 | 0 | 0 | 0 | 1097204 | 0 |
| 2026-11-18-pm2 | live | 45 | - | 5 | - | 0 | 0 | 0 | 0 | 0 | 0 | 878300 | 0 |
| 2026-11-19-pm | live | 45 | - | 10 | - | 0 | 0 | 0 | 0 | 0 | 0 | 1094448 | 0 |
| 2026-11-19-pm2 | live | 45 | - | 15 | - | 2 | 0 | 0 | 0 | 0 | 0 | 1134807 | 0 |
| 2026-11-20-am | live | 45 | - | 15 | - | 1 | 0 | 0 | 0 | 0 | 0 | 755794 | 0 |
| 2026-11-23-am2 | live | 5 | - | 2 | - | 0 | 0 | 0 | 0 | 0 | 0 | 166804 | 0 |
| 2026-11-23-am3 | live | 55 | - | 15 | - | 0 | 0 | 0 | 0 | 0 | 0 | 1027420 | 0 |
| 2026-11-24-am | live | 100 | - | 15 | - | 1 | 0 | 0 | 0 | 0 | 0 | 856496 | 0 |
| 2026-11-26-pm | live | 45 | - | 5 | - | 6 | 3 | 0 | 0 | 0 | 0 | 2025671 | 0 |
| 2026-11-26-pm2 | live | 30 | - | 5 | - | 0 | 0 | 0 | 0 | 0 | 0 | 935250 | 0 |
| 2026-11-27-pm | shadow | 45 | - | 5 | - | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-11-28-pm | live | 45 | - | 5 | - | 2 | 2 | 0 | 0 | 0 | 0 | 759063 | 0 |
| 2026-11-28-pm2 | live | 45 | - | 5 | - | 3 | 3 | 0 | 0 | 0 | 0 | 907690 | 0 |

The `?` cells were filled at the 4c close-out on 2026-11-29 (PyAutoBrain#574): `review-minutes-actual` from each record's `- review-minutes-actual:` line in `batches/<slot>.md`; `overrules` as 0, by the human's ruling "0 unless recorded" (no batch record records an overrule); and the shadow `merges` of 2026-11-13-am (8) and 2026-11-27-pm (1) from a GitHub search of PRs the human merged in the org inside each shift window, counted 2026-11-29.

The 2026-11-24-am `tokens` cell was corrected on 2026-11-29 from `unmeasured` to 856496 (689002 measured + 167494 from Codex session `ed9c0813`, which the watcher marked unmeasured while it was still running; read again after PyAutoBrain#760). `pilot.jsonl` carries the same correction.
| 2026-11-29-pm | live | 45 | 11 | ? | - | 3 | 3 | 0 | ? | 0 | 0 | 931933 | 0 |
| 2026-11-30-pm | live | 45 | 20 | ? | - | 0 | 0 | 0 | ? | 0 | 0 | 172876 | 0 |
| 2026-12-03-pm | live | 45 | 29 | ? | - | 1 | 1 | 0 | ? | 0 | 0 | 774389 | 0 |
| 2026-12-06-pm | live | 45 | 52 | ? | - | 3 | 1 | 0 | ? | 0 | 0 | 1960049 | 0 |
| 2026-12-08-pm | live | 45 | 61 | ? | - | 0 | 0 | 0 | ? | 0 | 0 | 2410251 | 0 |
| 2026-12-10-pm | live | 45 | 49 | ? | - | 2 | 0 | 0 | ? | 0 | 0 | 1533791 | 0 |
| 2026-12-12-pm | live | 10 | 5 | ? | - | 1 | 0 | 0 | ? | 0 | 0 | unmeasured | 1 |
| 2026-12-17-pm | live | 60 | 87 | ? | - | 1 | 1 | 0 | ? | 0 | 0 | 4705900 | 1 |
| 2026-12-18-am | live | 90 | 98 | ? | - | 0 | 0 | 0 | ? | 0 | 0 | 2500819 | 0 |
| 2026-12-18-pm | live | 90 | 101 | ? | - | 1 | 1 | 0 | ? | 0 | 0 | 2724772 | 0 |
| 2026-12-21-am | live | 45 | 32 | ? | - | 0 | 0 | 0 | ? | 0 | 0 | 85291 | 0 |
| 2026-12-21-pm | live | 45 | 79 | ? | - | 1 | 0 | 0 | ? | 0 | 0 | 4606965 | 0 |
| 2026-12-23-am | live | 80 | 35 | ? | - | 0 | 0 | 0 | ? | 0 | 0 | 584440 | 0 |
