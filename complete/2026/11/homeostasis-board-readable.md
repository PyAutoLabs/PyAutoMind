Merged PyAutoBrain#750 (human /prm, 2026-11-28).

This rewrites the Homeostasis (maintenance orchestrator) section on the Brain board for a human reader, after the human found it hard to read: wide path columns, no context ("does it just mean it'll run these?"), and an unclear "cleared". The data and its safety are unchanged.

- **Intro:** these are problems the boards report; nothing runs from the page; it explains "could run unattended" and "needs you".
- **Counts:** in plain words.
- **Groups:** findings are grouped by kind, each with one sentence on what the problem is and what fixing it means.
- **Rows:** What (short name) · Why (the finding's summary) · Next. Next never promises a run while the M3 gate is closed, and never says "Fixed" while a source still reports the problem. Keys and paths appear only in tooltips and links.
- **"No longer reported":** replaces "cleared", worded per row.
- **Sources and links:** source lines use plain names and are collapsed, with no runner paths. Mind links come from the policy.

The PR also fixes a CI time bomb on main. `tests/test_batch_maintenance_brief.py` had a fixed `REVIEW_AT` of 2026-11-28T12:00Z, so it failed on every run after noon; it is now relative to the current time.

**Checks:**
- Full suite 2859 passed.
- Independent Opus review over 2 rounds: one major (a still-reported finding could read "Fixed") fixed; the last round CLEAN.
- Heart dev-ship GREEN.
- The human reviewed the preview.

## Original prompt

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
