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
