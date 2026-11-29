## Outcome (2026-11-29, merged by human /prm)

- Status: complete (merged)
- PR: https://github.com/PyAutoLabs/PyAutoBrain/pull/760 (merge 6cbb983b3796963c104bd8079fffc06dab5cc090)
- Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/756 (closed)
- Cause: `_codex.usage()` returned `None` for "not written yet" (no `turn.completed`, a review request without result) as well as malformed data; `_measure` counted each as unreadable, and the 2026-11-24-am session's final read came at its `.done`, before Codex wrote `turn.completed`; the released lease meant it was never read again.
- Fix: `usage()` returns `PENDING` while the session is in flight and its usage is not written yet (malformed, or missing after the end, stays `None`); a pending read is not counted as unreadable and refuses no spawns; `_reread_final()` at the end of `_reap` reads final Codex entries again and clears `unmeasured` on success.
- Tests: 5 new tests (8 cases) in `tests/test_orchestrator_codex.py`; the in-flight, finish and cleared cases fail on the old code. One CI-only failure (a fixture marked "working" after its process had exited) fixed in 6f46c0a by pointing the record at a live pid. CI 2/2 green; local suite 2905 passed.
- Mind: the 2026-11-24-am pilot row corrected from `unmeasured` to 856496 tokens (`pilot.md` and `pilot.jsonl`).
- Known limit: a re-read that fills tokens after the digest is posted does not amend the pilot row.

## Original prompt

# Shift 2026-11-24-am token count reads unmeasured: find why

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: active
Issued: 2026-11-29
Filed: 2026-11-29
Epic: autonomous-orchestrators
Consequence: glance
Witness: the cause is named (which session, which read failed) and either fixed with a test that a session of that kind is measured, or recorded as an expected gap in the digest's token line
Review-minutes: 5
Lane: any
Unattended: never

Filed from the 4c pilot close-out write-up (PyAutoBrain#574, 2026-11-29; doctrine PR PyAutoBrain#755; ledger `batches/pilot/pilot.md`).

The pilot ledger shows `tokens: unmeasured` for 2026-11-24-am, the only live row without a count. The record's live status line reads `tokens: 689002 of 2000000 (cache-read 15800933; 1 session(s) unmeasured)`, so one session's usage could not be read and the digest then wrote the whole row as unmeasured.

Find which session it was (record `batches/2026-11-24-am.md`, the shift's `counters.json` under the orchestrator home), why its usage read failed, and whether the digest should still report the measured sum with the gap named rather than `unmeasured`.
