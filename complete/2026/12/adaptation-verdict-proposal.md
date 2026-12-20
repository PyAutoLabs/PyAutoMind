## adaptation-verdict-proposal
- completed: 2026-12-20
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/875
- epic: autonomous-orchestrators (phase 15e, the last Adaptation build phase)
- PRs: PyAutoLabs/PyAutoBrain#876 (7958b8284a), PyAutoLabs/PyAutoPulse#111 (a7d9dab50a), PyAutoLabs/PyAutoInsight#53 (527dc7d162)
- approved: human 2026-12-20 in chat, "approve the revised 15e plan", then "do 15e here" (built in the main Adaptation session after the 15e side session's relayed approval was refused); merged on the human's "run /prm on 15e"
- scope change (human 2026-12-20): no live campaign step in 15e; "Well start the campiagn ina new chat when youre ready". The first live campaign runs from `Science/scratch/adaptation_first_campaign/FIRST_CAMPAIGN_PROMPT.md`.

What shipped:
- Brain `process_adaptation.py`: `propose()` writes an unindexed `proposals/<id>.md` in the card proposer's terms, sets the campaign `awaiting-ruling`, checks both through the organ's own `decisions.py`, and parks the Mind step row at `awaiting-ruling`. `rule()` refuses an empty ruling, a bad or missing source, `--cortex` without an active Cortex row, and an unmerged proposal PR; otherwise it writes `decisions/<id>.md` (`Kind: verdict`, `## Ruling` verbatim) indexed on the ruling day, cross-links the other board, and sets the campaign status. `resume()` closes a verdict PR from merge state. Digest names "your ruling on <proposal PR>".
- `bin/adaptation.py` `propose|rule`; worker template step 1b (proposal only, never a decision); `/prm` close-out verdict line.
- Brain CI checks out PyAutoPulse and PyAutoInsight so the verdict witnesses run (CI 4164 passed, 3 skipped).
- Pulse and Insight `proposals/README.md`: propose → read → rule → resume; merging a proposal PR is reading, not ruling.
- Design: proposal and verdict PRs on `workspace-pr:` lines, `proposal:`/`verdict:` path fields; a proposal row holds no board claim; the proposal file stays after ruling with a `Verdict:` line.

Witness:
- Fake-mode shift: card → results PR → merge → resume → proposal PR → parked at `awaiting-ruling`, not picked → ruling → verdict PR → resume → picked again.
- Test ruling → indexed `kind: verdict` dated the ruling day.
- Blind replay, likelihood-lifecycle phase 6 (Delaunay vs Hilbert): an independent Opus proposer given the evidence with the ruling removed proposed "Accept"; its first follow-up was the RTU / CPU-sparse Bilinear gradient bug the human had filed as a spin-off, plus one optional extra run. Human ruling was "I accept them, no follow up." After fixing two formatting fields the validator rightly refused (proposer token, a local path as evidence), Pulse `proposals()` lists it and `decisions.yaml` does not.
- Brain suite 4165 passed, 2 skipped locally; plan replays zero-diff; tenant firewall and skill line budget OK.

Not exercised: the real push / `gh pr create` path (first live campaign). Open before the live campaign: shift-worker guard registration (phase 5 session, awaiting the human) and an Adaptation-capable brief composer (`batch brief --new --processes` takes only growth and homeostasis).

## Original prompt

# Phase 15e: Adaptation drafts verdicts, and runs its first live campaign

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoPulse
- PyAutoInsight
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: active
Filed: 2026-12-20
Issued: 2026-12-20
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/875
Epic: autonomous-orchestrators
Phase: 15
Consequence: judge
Blocked-by: PyAutoLabs/PyAutoBrain#871 (phase 15d, done 2026-12-20, `complete/2026/12/adaptation-step-executor.md`); PyAutoLabs/PyAutoBrain#873 (phase 5, done 2026-12-20, `complete/2026/12/ral-packets-shared-gateway.md`)
Witness: replaying one past ruled campaign (e.g. likelihood-lifecycle phase 6, Delaunay vs Hilbert) gives a proposal under `proposals/` that matches the human's actual ruling and is not in `decisions.yaml`; one local-only campaign (no RAL) runs in a shift to `awaiting-ruling`; recording a test ruling turns the proposal into an indexed `kind: verdict` decision dated the day of the ruling.
Review-minutes: 30
Unattended: never
Lane: any

## Why

A campaign ends in a verdict, not a merged PR. The plan
(`draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`, questions 2 and 4) has the
proposer named in the card draft it and the human rule in their own words. This closes the loop.

## Depends on

Start after all of these have shipped: phase 15a
(`complete/2026/12/adaptation-campaign-card.md`), phase 15b
(`complete/2026/12/results-pr-merge-human-read.md`), phase 15c
(`complete/2026/12/adaptation-process-live.md`, done 2026-12-20), phase 15d
(`complete/2026/12/adaptation-step-executor.md`, PyAutoLabs/PyAutoBrain#871) and phase 5
(`complete/2026/12/ral-packets-shared-gateway.md`, PyAutoLabs/PyAutoBrain#873, done 2026-12-20). Both are in the `Blocked-by:` header.

## What to build

- A campaign step that has results (after 15d's merge) drafts a proposal under `proposals/` in
  Pulse or Insight, with the evidence and the reasoning of the proposer named in the card
  (profiling conductor, samplers faculty criteria, or the frozen protocol). It is not indexed.
  The campaign moves to `awaiting-ruling`.
- The human's ruling is recorded in their own words with its source (chat, issue comment URL).
  Only then does it become `decisions/<id>.md` with `kind: verdict`, indexed in `decisions.yaml`
  with the date the human ruled. The ruling resumes the campaign. Cross-link from the other board
  when both apply.
- A Cortex `result` line in the human's words only when the science changed and the project has a
  live Cortex row.
- A Mind completion record per step, with the verdict link.
- Run one local-only campaign in a real shift through to `awaiting-ruling`.

## Out of scope

- Cortex verdict records (frozen) and reviving Cortex rows for the lifecycle repos.
- Treating Insight's 3σ / ≥ 50 % display rule as a verdict.
- An unattended submit grant.

<!-- filed from the phase 15 plan (PyAutoBrain#866) -->
