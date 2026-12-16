## codex-shift-crash-reporting
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/858
- completed: 2026-12-16
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/859
- summary: |
    Merged 6555b8b. Preserve a crash after a claim move or failed retry launch, report missing usage as unknown, and separate previously settled merges from new work. Only the owning shift may retry its active prompt.
    The December 12 Codex worker exited 1 after a usage-limit error without turn.completed or .done. One review attempt was incomplete and another returned CLEAN. No proof packet arrived. Replay confirmed one crash, unknown spend and zero new merges.
    WSL Python 3.12 suite passed 3872 tests with 3 skips. Both CI legs passed. Independent review CLEAN, tenant firewall passed and scoped Heart GREEN.
- notes: |
    The human deferred live validation for a later Claude session. See Science/scratch/brain_858_claude_pilot_2026-12-16/RESUME.md. The offline witness passed. Confirm providers and obtain fresh Go before a live run. Require a separate review and proof packet. Use the isolated guard because max-sessions 1 alone permits a retry. Keep one worker, one session, 20 minutes, 250000 dispatch tokens and zero merges. Never repeat Euclid #152.

## Original prompt

Issued: 2026-12-16

We recently ran a test orchestrator shift to help develop it, find the chat and contonue the work developing it

Context: @PyAutoBrain #856 and #857, PyAutoMind #637, batches/2026-12-12-pm.md.
Reproduce the spawned/crashed worker reported as never started, preserve missing usage as unknown and distinguish carried merges from this pilot. Inspect the actual failure evidence before changing recovery. The original acceptance check is an independent review verdict and proof packet. No live shift implied.
