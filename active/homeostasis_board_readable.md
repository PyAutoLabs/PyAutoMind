# Make the Homeostasis board readable: context, grouping, plain statuses

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: high
Status: active
Filed: 2026-11-28
Issued: 2026-11-28
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a local Brain board render of the Homeostasis section shows the intro, findings grouped by kind with a plain explanation each, rows of what / why (the finding's summary) / next in plain words with short links (no long paths in a column), "No longer reported" instead of "cleared", plain-word counts, and tidy collapsed source lines with no CI runner paths; the sidecar keeps all existing fields; tests fail on the base commit
Review-minutes: 10
Lane: any
Unattended: never

Human feedback 2026-11-28 on PyAutoBrain#748's live section:
- "This is long and makes the left column under Findings huge" (the promoted draft path);
- "Findings has no context, it lists files but I don't really know what it's trying to explain or tell me. Does it just mean it'll run these?";
- "Cleared also makes little sense."

Answer to the question: no. The section lists problems the boards report, and nothing runs from it. Glance findings could be picked by a maintenance shift (after the M3 gate, or in the trial); judge findings need the human and appear in Mind's "Promoted from Homeostasis" group once filed. Say this on the page.
