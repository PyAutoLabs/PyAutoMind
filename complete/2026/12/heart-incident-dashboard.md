Phase 6 of the heart-recovery epic: verified recovery and the Heart incidents section. It completes the early release (phases 1 to 6). Shipped in PyAutoBrain#940, run with `--auto`, merged on the human's "Merge when green".

- The Homeostasis page says why Heart is RED, who has each failure, what was done, the next step on record, what would show it is over and what it blocks. `incidents.html` has every incident step by step; the JSON feed has the same facts.
- Once every fix is merged, an incident waits for validation and names the check, workflow and fix commits the run must contain. The closing rule is unchanged; nothing dispatches, re-runs or polls.
- Decision accepted at merge: the page never says that the human is not needed. The records cannot show it (a claimed task may be parked or awaiting them), and three review rounds failed on trying. It states what is on record, with its time.
- A fix made only in a `*_workspace_test` repository does not start a nightly by itself; the page and the brief point to a `/release` rehearsal.
- Five review passes, 15 must-fixes, all fixed with tests. Full suite 6,186 passed.

Known limits: some answers are wordy on a phone; `_heart_incidents.py` is 585 lines and `_recovery.py` about 1,090. An incident from a library's unit tests cannot be confirmed until library CI publishes which tests passed (a separate change in the library repositories). No real RED has gone through this yet.

Next: the six-task trial shift, then phases 7 to 9 and the plan's section 7 policy proposals, each on the human's word.

## Original prompt

# Heart incidents: verified recovery and the dashboard section

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Epic: heart-recovery
Phase: 6
Issued: 2026-12-22
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/933
Witness: 2026-12-19 replays as fixed, awaiting validation; a run in progress, or missing or stale evidence, never closes an incident; a RED reason with no incident shows as unowned

Phase 6 of the Homeostasis Recovery epic. Read "Approved plan (2026-12-22)" in `draft/feature/pyautobrain/heart_recovery_epic.md` first. The human merges.

Close an incident only on a newer completed passing run that contains the fix. Show Heart's own verdict separately. Adds the Heart incidents section and timeline to the Homeostasis page, linking to Heart's evidence. End of the early release.

Section 7 of the plan (autonomy policy) is not approved: change no permission, acknowledgement rule, RED override or release gate.
