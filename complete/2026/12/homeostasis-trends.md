The Homeostasis page shows graphs and trends below its summary. Phase 8 of the Homeostasis dashboard epic. Merged on the human's "Merge when green", 2026-12-21, CI 3/3 green.

- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/907
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/906

## What shipped
- `board/_homeostasis_trends.py` works out every number from the history, the results of fixes and the shift records, and publishes `homeostasis/trends.json`. `board/_homeostasis_charts.py` draws and words them.
- Only comparable days are drawn. A direction is stated only when the proven change outweighs the changes in doubt. Totals use one shared first and last day and always add up.
- 7, 30 and 90 day views, each off until some check has the history. Metric dictionary version 3: repeated deferrals are measured.

## Verification
- First real publish (run 50924131853): graphs live, 11 + 11 - 3 = 19 since 13 December.
- Full suite 4587 passed at 7438c9e; independent review in three passes, CLEAN at 7438c9e.

## Limits and follow-ups (none filed)
- The timed five-question scan by a human is not recorded yet.
- 30 days opens on 1 January 2027 at the earliest, 90 days on 2 March 2027.
- A workflow that also blocks a release is counted by both checks.
- Optional polish: a closed range can lack its opening date after a long gap (`build`, `_before(today, -1 - n)`); the table note's star also marks a changed check.
- Next: P9, stale candidates and starvation.

## Original prompt

# Show demand, recovery and neglected causes

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: Sparse histories disable unsupported ranges. Reconcile debt, arrivals, reopenings, verified exits and reclassifications. Check five questions in a timed human scan.

Homeostasis P8. Read draft/feature/pyautobrain/homeostasis_effectiveness_epic.md for dependencies and requirements before starting. Await epic approval and claim clearance.

Keep the summary short. Render 7, 30 and 90 day views, accessible time series, evidence tables and freshness on the main page below it.

Preserve existing review gates, attribution boundaries and historical compatibility. No other orchestrator dashboard.

## Board layout requirement

Use PyAutoScientist’s overview as the model for Homeostasis and future process boards. Reuse the shared hero, responsive summary grid, theme and footer. Keep the logo visible and compact on mobile. Show the answers immediately, without a navigation menu or collapsed sections. Keep the standard copy check-in prompt panel directly under the logo, followed immediately by the plain-language summary.

The summary should tell Jammy when the process ran, what changed, whether it helped, what keeps waiting and whether he needs to act. Lead with the decision or most important outcome. Give its practical effect and link to the existing action. Say when evidence is insufficient. Use plain sentences and translate internal terms. Aim for a ten-second first impression.

Below the summary, keep the analysis on the same scrollable page. Within two minutes, without opening menus or following links, Jammy should understand health trends, incoming demand versus verified recoveries, outstanding and ageing debt, recurring problems, token and review costs, recent achievements and shift history. Show 7, 30 and 90 day graphs where coverage permits. Explain each trend in one plain sentence and label missing evidence. Keep the decision and activity summary visible by default. Reserve deeper links for individual findings, proof, PRs, full digests and the archive. P3 ships the summary and history first. P8 adds the full analysis once observations and verification exist.

Acceptance requires a human to answer the five questions in about 30 seconds without opening anything. Verify the summary at desktop and mobile widths with populated records. A run with no decisions should say so only when supported. Test stale and incomplete records. Compare the overview inside Cockpit too.

Preserve Scientist’s Projects, Live Feed, check-in controls and organ grid. Add the short Physiology summary below the grid and a second navigation row in Cockpit. Keep all other dashboards unchanged.
