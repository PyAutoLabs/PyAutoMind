Shows whether maintenance shifts have the right limits, and what a trial of six `judge` tasks would need. Phase 10 of the Homeostasis dashboard epic. Evaluation only: no limit changed. Merged on the human's "Merge when green", 2026-12-22, CI 3/3 green.

- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/913
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/912

## What shipped
- `board/_homeostasis_capacity.py` and "Do shifts have the right limits?" on the Homeostasis page: what each record says stopped another task, the most six slots could have added, new breakages against older problems, and the four trial conditions (`READY`). No conductor imports it.

## Result
- Of seven shifts with a judge cap, three used every slot and finished over an hour early with at least 100 problems waiting; two ran to their end; one had a task refused for the review budget; one had picks that never ran. Six slots could have added at most 12 tasks.
- Trial conditions, one of four met: 3 of 5 shifts held back, 2 of 3 timed maintenance-only shifts, 7 of 10 judged fixes, 57% confirmed (50% needed). No recommendation to raise the cap.
- **Trial:** compose one maintenance-only shift with `--maintenance-cap 'glance 5, judge 6'` and about 80 review minutes. **Rollback:** leave the flag out next time. Editing `cap:` in a finished brief adds no tasks.
- A review forecast above the budget is not a refusal: the planner checks its budget afresh over tasks not yet started, so shifts pass it.

## Verification
- Full suite: 4648 passed, 2 skipped. Independent review in two passes: the first showed the first version wrongly used the forecast as a limit, and it was rebuilt; the second matched all seven shifts to the raw records. Its last wording fixes were not reviewed again.

## Follow-ups (none filed)
- Human decision: when to try six.
- Seven shifts were forecast at 463 review minutes and 75 were recorded; the 9-minute estimate may be worth checking.
- Next: Phase 11, the Heart link.

## Original prompt

# Evaluate maintenance capacity

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: Deliver an evidence table, thresholds, rollback and human decision. Withhold recommendations where attribution or follow-up is insufficient. No live change.

Homeostasis P10. Read draft/feature/pyautobrain/homeostasis_effectiveness_epic.md for dependencies and requirements before starting. Await epic approval and claim clearance.

Compare actual bottlenecks and shadow judge caps 3 and 6 at fixed permissions. Separate reactive work, debt and prevention. Report review, cost, recovery and uncertainty.

Plan approved by the human in chat 2026-12-22, issue https://github.com/PyAutoLabs/PyAutoBrain/issues/912.

Preserve existing review gates, attribution boundaries and historical compatibility. No other orchestrator dashboard.
