# Put Homeostasis in a Physiology row below the organs

Merged on 2026-12-21, closing [PyAutoScientist #95](https://github.com/PyAutoLabs/PyAutoScientist/issues/95):
- [PyAutoScientist #96](https://github.com/PyAutoLabs/PyAutoScientist/pull/96): a Homeostasis card below the organ grid, read from the page's `activity.json`.
- [pyautolabs.github.io #40](https://github.com/PyAutoLabs/pyautolabs.github.io/pull/40): a Physiology navigation row in the Cockpit, at `#homeostasis`.

Homeostasis is not an organ: it has no status dot and is in no count or badge. Run with `--auto`; the independent review was CLEAN. `pyautolabs.github.io` runs no checks on pull requests and Heart does not poll it, so the human approved that PR and its merge on local results.

Accepted cost: the Cockpit row takes 50 px of height on every screen.

## Original prompt

# Put Homeostasis below the organs

Type: feature
Target: pyautoscientist
Repos:
- PyAutoScientist
- pyautolabs.github.io
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: Test standalone and embedded Scientist, narrow screens, keyboard, refresh, offline and unknown routes in renderer tests and tests/cockpit-state.cjs.

Homeostasis P4. Read draft/feature/pyautobrain/homeostasis_effectiveness_epic.md for dependencies and requirements before starting. Await epic approval and claim clearance.

In scripts/organism_board.py and cockpit/index.html of pyautolabs.github.io add the Physiology row and a known Homeostasis route. Reuse the canonical URL. Keep organ order, status aggregation, focus and Back navigation. Respect instance configuration.

Preserve existing review gates, attribution boundaries and historical compatibility. No other orchestrator dashboard.

## Board layout requirement

Use PyAutoScientist’s overview as the model for Homeostasis and future process boards. Reuse the shared hero, responsive summary grid, theme and footer. Keep the logo visible and compact on mobile. Show the answers immediately, without a navigation menu or collapsed sections. Keep the standard copy check-in prompt panel directly under the logo, followed immediately by the plain-language summary.

The summary should tell Jammy when the process ran, what changed, whether it helped, what keeps waiting and whether he needs to act. Lead with the decision or most important outcome. Give its practical effect and link to the existing action. Say when evidence is insufficient. Use plain sentences and translate internal terms. Aim for a ten-second first impression.

Below the summary, keep the analysis on the same scrollable page. Within two minutes, without opening menus or following links, Jammy should understand health trends, incoming demand versus verified recoveries, outstanding and ageing debt, recurring problems, token and review costs, recent achievements and shift history. Show 7, 30 and 90 day graphs where coverage permits. Explain each trend in one plain sentence and label missing evidence. Keep the decision and activity summary visible by default. Reserve deeper links for individual findings, proof, PRs, full digests and the archive. P3 ships the summary and history first. P8 adds the full analysis once observations and verification exist.

Acceptance requires a human to answer the five questions in about 30 seconds without opening anything. Verify the summary at desktop and mobile widths with populated records. A run with no decisions should say so only when supported. Test stale and incomplete records. Compare the overview inside Cockpit too.

Preserve Scientist’s Projects, Live Feed, check-in controls and organ grid. Add the short Physiology summary below the grid and a second navigation row in Cockpit. Keep all other dashboards unchanged.
