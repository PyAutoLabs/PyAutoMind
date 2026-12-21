# Link maintenance evidence from Mind

Type: feature
Target: pyautomind
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: Rendered link resolves to the published page. No new task list or manual state.

Homeostasis P5. Read draft/feature/pyautobrain/homeostasis_effectiveness_epic.md for dependencies and requirements before starting. Await epic approval and claim clearance.

Locate the Mind dashboard renderer and add a direct Homeostasis link near shift reporting. Preserve generated dashboard rules and existing task ownership.

Preserve existing review gates, attribution boundaries and historical compatibility. No other orchestrator dashboard.

## Found 2026-12-21, before starting

The Mind dashboard is rendered in PyAutoBrain: `agents/conductors/intake/_intake.py`, with its Shift block in `agents/conductors/batch/_status.py`. The change belongs there, so it needs PyAutoBrain's claim. PyAutoBrain#894 merged 2026-12-21; start once PyAutoBrain#893 has merged. Read the page address from `config/policy.yaml` (`board: homeostasis_page:`) by regex, as `_board_links` does, because the refresh workflow installs no yaml. Show no link when the key is absent.
