# Publish the Homeostasis dashboard and shift archive

Merged [PyAutoBrain #894](https://github.com/PyAutoLabs/PyAutoBrain/pull/894) at 8a89cf5d on 2026-12-21, closing [#892](https://github.com/PyAutoLabs/PyAutoBrain/issues/892).

The page is live at https://pyautolabs.github.io/PyAutoBrain/homeostasis/. It shows what needs a decision, what the last maintenance shift did, what keeps waiting and every past shift. `homeostasis/activity.json` (version 1) feeds other boards. The address is set in Brain's `config/policy.yaml` (`board: homeostasis_page:`). "Nothing needs you" appears only when every recent result is known.

Run with `--auto`. The full suite passed (4,349 tests, 2 skipped). An independent review found three must-fix faults, all fixed and rechecked. CI then failed on the tenant firewall because a tagline named the organisation; the firewall had not been run locally. One word fixed it.

Left open: the page rebuilds on a schedule, not when a shift closes. Changing that touches the shift watcher's permissions and needs a human decision.

## Original prompt

# Publish latest activity and digest archive

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: Render running over completed, stale, missing, early-close and combined fixtures. Check deep links, mobile, keyboard, archive and publication failure. No false live badge or private proof text.

Homeostasis P3. Read draft/feature/pyautobrain/homeostasis_effectiveness_epic.md for dependencies and requirements before starting. Await epic approval and claim clearance.

Extend board/_homeostasis.py, _board.py and brain_board.yml. Deliver the parent activity header, expandable history and archived process views from Mind records. Use trusted published status with a documented expiry and source times. Link from Brain and Auto. Keep existing JSON consumers working.

Preserve existing review gates, attribution boundaries and historical compatibility. No other orchestrator dashboard.

## Board layout requirement

Use PyAutoScientist’s overview as the model for Homeostasis and future process boards. Reuse the shared hero, responsive summary grid, theme and footer. Keep the logo visible and compact on mobile. Show the answers immediately, without a navigation menu or collapsed sections. Keep the standard copy check-in prompt panel directly under the logo, followed immediately by the plain-language summary.

The summary should tell Jammy when the process ran, what changed, whether it helped, what keeps waiting and whether he needs to act. Lead with the decision or most important outcome. Give its practical effect and link to the existing action. Say when evidence is insufficient. Use plain sentences and translate internal terms. Aim for a ten-second first impression.

Below the summary, keep the analysis on the same scrollable page. Within two minutes, without opening menus or following links, Jammy should understand health trends, incoming demand versus verified recoveries, outstanding and ageing debt, recurring problems, token and review costs, recent achievements and shift history. Show 7, 30 and 90 day graphs where coverage permits. Explain each trend in one plain sentence and label missing evidence. Keep the decision and activity summary visible by default. Reserve deeper links for individual findings, proof, PRs, full digests and the archive. P3 ships the summary and history first. P8 adds the full analysis once observations and verification exist.

Acceptance requires a human to answer the five questions in about 30 seconds without opening anything. Verify the summary at desktop and mobile widths with populated records. A run with no decisions should say so only when supported. Test stale and incomplete records. Compare the overview inside Cockpit too.

Preserve Scientist’s Projects, Live Feed, check-in controls and organ grid. Add the short Physiology summary below the grid and a second navigation row in Cockpit. Keep all other dashboards unchanged.
