Fixed the Pulse, Insight and Mind findings from the independent Astra review (gpt-6.3-astra,
2026-12-20) of the merged Adaptation phase 15 work. The Brain findings went to 15d
(PyAutoLabs/PyAutoBrain#871), per the human's ruling "Brain to 15d, rest separate".

- PyAutoLabs/PyAutoPulse#110: a record's `decision_id` resolves only to a `kind: designation`
  entry, at ingest and in frozen snapshots (finding 4). `kind: verdict`/`designation` entries
  must link to their own organ's record; a cross-link is a plain entry (9). Typed card checks (8).
  Proposals need https/repo-path evidence and reasoning (13). Parked statuses are tested on the
  campaign's own row (14).
- PyAutoLabs/PyAutoInsight#52: the same fixes (8, 9, 13, 14). The `multi_galaxy_hard_nss_phase1`
  card separates a descriptive re-read of the autolens_inference#78 rows from a prospective
  confirmation with frozen criteria; compute packets 2, gpu-hours 72 (human's choice). The
  numba_cpu live500 leg is its own uncarded task, `multi_galaxy_hard_nautilus_live500_numba_cpu` (10).
- PyAutoLabs/PyAutoMind#647: the phase 5 and 15e drafts carry `Blocked-by: PyAutoLabs/PyAutoBrain#871`;
  a 15b-shipped epic entry; Insight on the 15c build row; follow-up
  `draft/bug/pyautobrain/epic_planner_orders_by_phase_number.md` (12, 15).

Witness: each new negative test failed on the old code; Pulse 470 and Insight 274 passed; both
offline checks OK. Ruled by the human at /prm 2026-12-20.

## Original prompt

# Adaptation review fixes: Pulse, Insight and Mind findings from the 2026-12-20 Astra review

Type: bug
Target: PyAutoPulse
Repos:
- PyAutoPulse
- PyAutoInsight
- PyAutoMind
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: active
Issue: https://github.com/PyAutoLabs/PyAutoPulse/issues/109
Issued: 2026-12-20
Filed: 2026-12-20
Epic: autonomous-orchestrators
Phase: 15
Consequence: judge

## Request (verbatim, from the session that started this one)

Fix the Pulse, Insight and Mind findings from an independent Astra review (gpt-6.3-astra, 2026-12-20) of the merged Adaptation work. The human ruled: "Brain to 15d, rest separate" — Brain findings went to the 15d session; you must NOT touch PyAutoBrain. Full review log: `/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/18f186fe-4795-409a-a05c-d17f7ba8327b/scratchpad/astra_adaptation_all/codex.log` (read the findings numbered below; all line refs are on origin/main).

Findings:
- 4 HIGH PyAutoPulse `pulse/decisions.py` ~224-226 `ids()` is used by `pulse/ingest.py` ~106-120 and `pulse/freeze.py` ~207-228 to resolve `class: optimal` records, so a `kind: verdict` id satisfies the designation requirement. Resolve optimal records against `kind: designation` only; negative tests with a valid verdict id.
- 8 MEDIUM `pulse/card.py` and `insight/card.py` ~70-94: wrongly typed YAML (`partition: [gpu]`, `proposer: {}`, nested route lists) raises TypeError instead of a refusal. Type-check scalars and list elements; tests.
- 9 MEDIUM `pulse/decisions.py` ~165-184, `insight/decisions.py` ~102-117: a verdict entry linking to the other organ's record skips the verdict checks. Distinguish authoritative entries from cross-links, or validate cross-links against the other organ's index when available; keep legitimate cross-references.
- 10 MEDIUM PyAutoInsight `tasks/multi_galaxy_hard_nss_phase1.md`: the card's protocol calls thresholds frozen although `campaigns.yaml` ~130-133 already reports NSS results, and compute budgets 0 cpu-hours though the protocol re-runs a numba_cpu leg. This is scientific wording: propose a fix (separate the retrospective re-read from a prospective confirmation whose thresholds are frozen before new results; split CPU and GPU compute) and get the human's approval of the card text before committing.
- 12 MEDIUM PyAutoMind `draft/feature/pyautobrain/ral_packets_shared_gateway.md` and `adaptation_verdict_proposal_first_campaign.md` still point at 15d's old draft path; repoint to `active/adaptation_campaign_step_executor.md`, add `Blocked-by: PyAutoLabs/PyAutoBrain#871`. Also note in the epic that Brain's planner orders by phase number (`_batch.py` ~371-404) so phase 5 would sort before phase 15: record it as a follow-up draft for Brain (do not edit Brain).
- 13 LOW `pulse/decisions.py` ~210-220, `insight/decisions.py` ~140-150: a proposal passes with no reasoning and `Evidence: x`. Require an evidence link (URL or repo path) and a non-empty reasoning body; check structure only.
- 14 LOW the parked-status display tests (`tests/test_adaptation.py` ~98-103 in both) pass with the feature removed because the legend always contains both names; assert the status on the campaign's own row in Markdown and HTML, with an active campaign as a negative control.
- 15 LOW PyAutoMind epic `draft/feature/pyautobrain/autonomous_orchestrators_epic.md` lacks a 15b-shipped entry (four PRs: autolens_inference#87, autofit_inference#21, autolens_profiling#560 and the #561 anchor re-pin; record `complete/2026/12/results-pr-merge-human-read.md`); the plan report's build table lists 15c as Brain only though Insight#51 shipped with it.

Rules: state your model in the opening line, Heart at the door, present the plan and wait for the human's approval before any edit, report repo root and branch, edit only in worktrees under `~/Code/PyAutoLabs-wt/` (Mind edits via a worktree branch or the Mind helpers). This session shares the `~/Code/PyAutoLabs` checkout with others: never edit, commit or switch branches in canonical checkouts. Done = PRs open with tests passing, Mind state updated, stopped for the human's /prm. Do not merge.
