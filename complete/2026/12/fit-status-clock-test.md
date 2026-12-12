# Pin the clock in the fit_status checkpoint-flush test

- Issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1854
- PRs:
  - https://github.com/PyAutoLabs/PyAutoFit/pull/1855 (merged 2026-12-12, `618619f30`)

## What and why
`test_update_takes_progress_and_a_signal_flushes_the_checkpoint` compared the history event's `time` with the document's `updated`, two separate one-second reads of `record._now()`. It failed whenever a second boundary fell between them (main run 48783577293, `unittest-nojax`). The test now pins `record._now`; the assertion is unchanged. Test-only, no release impact.

## Verification
- A ticking-clock control fails the old test with the CI mismatch and passes the new one.
- Status tests 23/23 five runs in a row; full suite 4515 passed; PR CI green.
