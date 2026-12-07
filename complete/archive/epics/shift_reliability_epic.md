# Shift reliability — shifts that don't go idle, don't drift, and don't need rescuing

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
- PyAutoHeart
- PyAutoHands
Themes:
- mind-workflow
- ci-smoke
- release
Difficulty: too-large
Autonomy: human-required
Priority: high
Status: every phase and follow-up shipped 2026-12-07 (last: p4b /prm wording, PyAutoBrain#824 → `complete/2026/12/shift-reliability-p4b-prm-wording.md`); the only remaining item is the real-worker RAL check at the next shift granting `ral` (PyAutoBrain#798 open); campaign map — this file is never issued itself; the human closes the epic
Consequence: judge
Witness: phase 1 — a replay of the 2026-12-06-pm brief (two branchless `status: filed` rows, queue #1 judge-tier, wsl-data epics on the laptop) under `pyauto-brain batch brief --check` reports no repo held by a branchless `status: filed` row, names queue #1 in `tasks:` (or gives its exclusion), gives every queue.md entry a fate line, and includes `wsl-data`; phase 2 — the watcher picks up a brief pushed to origin/main while the shared Mind checkout is dirty and behind; phase 3 — the local navigator staleness check (regenerate, then `git diff --exit-code` on `llms-full.txt` + `workspace_index.json`) is clean in a temp autolens_workspace checkout, and the RAL auth failure has a written diagnosis with a reproduction transcript; phase 4 — no Heart `open-pr` reason is caused by release Colab-bump PRs (other launch-RED causes are out of scope, see Boundaries)
Review-minutes: 30
Unattended: needs-slicing
Lane: local-dev
Epic: shift-reliability
Filed: 2026-12-06

## Why

Shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`) closed
early, held most of the libraries on ghost claims, skipped the human's top
queue entry and needed the human to step in several times. The human approved
this epic in chat on 2026-12-06 ("file as epic and then do them in auto mode").
The incidents, numbered as the phase prompts cite them:

1. The watcher ignored a pushed brief: the shared Mind checkout was 16 commits
   behind, held back by a stale uncommitted `active.md` edit, and the
   orchestrator reads the brief from the working tree.
2. A /prm close-out worker set `PYAUTO_WT_FORCE=1` to get past
   `worktree_remove`'s stale-claim guard, because the shared checkout lagged
   origin. That flag is forbidden.
3. Two `status: filed` active.md rows with no worktree, branch or PR
   (interferometer-dirty-map-noise, ep-scaling-community-48) held PyAutoFit,
   PyAutoArray, PyAutoGalaxy and PyAutoLens: 4 planned tasks blocked, and the
   digest showed 216 backlog drafts skipped. Holds come from
   `agents/conductors/batch/_claims.py` `claim_sections` / `_not_a_claim` and
   `_orchestrator.py` `_held_for`; the `(no branch …)` marker (PyAutoBrain#742)
   was the manual unblock.
4. queue.md #1 (`draft/bug/autofit/blas_thread_oversubscription_multiprocess_searches.md`,
   judge tier) was rejected as "outside the brief's scoped backlog": `brief --new`
   scopes the dip to `tiers: notify, glance` plus queued epics.
5. Queued epics #10/#11 were skipped because their phases are `Lane: wsl-data`
   and `brief --new` defaults lanes to `any local-dev ral`, even on the laptop.
6. The shift closed early at 12:42Z (`early_close_ready`) while tasks were
   held. After the holds were released it could not reopen, and `/add` after
   close is ignored. A follow-up shift was blocked three ways: `brief --new`
   refuses slot `2026-12-06-pm2`; a closed-early brief still counts as open for
   the "two open briefs" rule (`find_briefs`); and the review-minutes-actual gate.
7. Shift PRs autolens_workspace#729 and #730 failed CI `navigator / Catalogue
   staleness`: workers added scripts without rerunning PyAutoHands
   `autohands/regenerate_navigator.py autolens` (regenerates `llms-full.txt` +
   `workspace_index.json`), and sibling PRs then collide on those generated files.
8. results_library_p5c (Q49) parked because shift workers could not reach RAL
   (`euclid_jump`), although the human's laptop has access. The record shows
   "Permission denied … Too many authentication failures" (~227). `worker_env`
   (`_orchestrator.py` ~580) copies os.environ whole, so the cause is open.
9. Heart stayed RED/YELLOW across launches, needing a human heart-ack twice:
   7 open release `Colab URL bump` PRs per library (PyAutoFit#1804–#1819, the
   same on PyAutoGalaxy/PyAutoLens, oldest 9 days) raise `open-pr`, plus the
   stale release rehearsal and push-credential reads.
10. The session drafted `expected-effects:` lines by hand; the rules say the
    human writes them, but nothing drafts them for confirmation.
11. Close-out workers decided by themselves that worktree data (simulated
    datasets, test-mode output) was regenerable before deleting it.
12. The token budget was raised to 10M but the shift closed with about 2M
    spent: nothing startable was left, and nothing forecast that at launch.

## Phases

One prompt per item, one issue per repo per phase, each through `/start_dev`.
Every target (PyAutoBrain, PyAutoMind, PyAutoHeart, PyAutoHands) is an organ a
shift never edits (`self_organ_why`), so the epic runs via `--auto` `/start_dev`
from a chat session, not via a shift. The prompts' `Unattended:` lines are left
as filed; they do not make these phases shift-eligible.

The Brain prompts that edit the batch-conductor files (`_brief.py`,
`_orchestrator.py`, `_claims.py`, `_watch.py`, `bin/worktree.sh`) chain with
`Blocked-by:`: 1a → 1b → 1c → 1d → 2 → 3a → 4a → 4b. Phase 3b is a diagnosis
that edits no code, so it is outside the chain. 4a and 4b are
`Autonomy: human-required` with a `Gate:` line and need a human ruling before
any dev. The PyAutoMind, PyAutoHeart and PyAutoHands prompts are independent.

1. **Shifts don't go idle (PyAutoBrain).**
   - 1a filed rows hold nothing — only `status: filed` rows with no worktree
     or branch stop holding; legacy canonical-checkout claims keep holding.
     Both readers change (`_claims.py` and the awk `worktree_list_claimed`)
     with a parity test (incident 3). Mind half: REFERENCE.md active.md schema
     and the community / start_dev_for_user filing path write the
     `(no branch …)` marker (the ghost rows came from hand-written community
     filings with inline `- repos:`, commits 016550234, d56ef8f34).
   - 1b queue coverage (R1) — `brief --new` names queued standalone prompts in
     `tasks:`; `_scoped_match` unchanged; excludes `Gate:`, human-required,
     `Unattended: never` and invalid/unknown `Unattended:`; `brief --check`
     prints every queue entry's fate and a startable-work forecast
     (incidents 4, 12).
   - 1c lanes — `brief --new` includes every lane the host has; `ral` stays
     as today, the `_ral.py` probe already exists (incident 5).
   - 1d fresh brief after early close (R2) — closed-early briefs leave
     `find_briefs`' open count; `-pm2` slots accepted; review-minutes-actual
     gate unchanged; no reopen route (incident 6).
2. **Shared-checkout drift.** Brain: the tick reads the brief via
   `git show origin/main:` (no fetch, no write to the shared checkout) and
   copies it into the slot under the same name; `worktree.sh` refuses
   `PYAUTO_WT_FORCE=1` in agent sessions and its messages stop suggesting it;
   no hook or settings wiring (incidents 1, 2). Heart: a report-only "shared
   Mind checkout dirty with a change already on origin/main" check.
3. **Worker quality gates (PyAutoBrain).**
   - 3a navigator regeneration in ship_workspace / the worker pre-PR gate and
     after sibling merges; local staleness check as witness; the regeneration
     commit needs green CI on its new head before the close-out merges
     (incident 7).
   - 3b diagnosis only (R3) — reproduce the RAL auth failure from a real
     watcher-started worker and write findings plus options to the issue
     (incident 8).
4. **Heart noise and launch friction.** Hands/Heart: each release closes its
   superseded Colab-bump PRs (R4, incident 9). Brain, both gated: 4a
   `brief --new` drafts expected-effects with a draft marker leg 4 refuses
   (incident 10); 4b `worktree_remove` regenerable allowlist the human rules
   on (incident 11).

## Boundaries

- Filing only on 2026-12-06; no code written with this ledger.
- No prompt edits `~/.claude`, any dotfile, `settings.json` or hook wiring.
- `PYAUTO_WT_FORCE=1` stays forbidden to agents; phase 2 enforces that inside
  `worktree.sh`. The abandoned-work allowance stays human-only.
- Phase 1d keeps the review-minutes-actual gate unchanged (R2).
- Phase 3b changes no credentials, SSH config or worker env; the `_ral.py`
  launch probe stays a warning (AUTONOMY.md RAL probe ruling, 2026-11-22).
- Out of scope: the other launch-RED causes on 2026-12-06 (library checkouts
  behind origin, a stale push credential, the stale release rehearsal). No
  phase fixes them; file them separately if they recur.
- Merge and close stay human.

## Rulings (human, 2026-12-06, in chat)

- **R1 (p1b queue scope), 2026-12-06:** "Name them in the brief". Applied:
  `brief --new` writes queued standalone prompts into `tasks:` as named tasks;
  `_scoped_match` (`_brief.py` ~886) is unchanged so old briefs keep their
  grant; drafts with a `Gate:`, `Autonomy: human-required`,
  `Unattended: never` or an invalid/unknown `Unattended:` value are excluded,
  one test each (the pm shift dispatched `adopt_setup_flag_when_revived`,
  `Unattended: no` plus a `Gate:`, record ~136-146; `_sizing.py` ~566 lets
  unknown values fall back today); the per-queue-entry fate list and the
  startable-work forecast in `brief --check` stay.
- **R2 (p1d reopen), 2026-12-06:** "Fresh brief only". Applied: no reopen
  route of any kind (no `--reopen` verb, no `/reopen` steering); scope is
  only closed-early briefs leaving `find_briefs`' open count, `-pm2`-style
  slot suffixes in `brief --new`, and the review-minutes-actual gate kept
  unchanged. Prompt renamed `shift_reliability_p1d_fresh_brief_after_early_close.md`.
- **R3 (p3b RAL), 2026-12-06:** "Diagnose only". Applied: p3b is a diagnosis
  (Type research, Consequence judge) reproducing the auth failure from a real
  watcher-started `claude --bg` worker, findings plus options to the issue;
  the `_ral.py` probe stays a warning; no credential, SSH config or worker env
  change. Prompt renamed `shift_reliability_p3b_diagnose_worker_ral_ssh.md`.
- **R4 (release Colab PRs), 2026-12-06:** "Close superseded". Applied: each
  release closes its own previous `Colab URL bump` PRs and never merges them;
  the witness is a Hands/Heart unit test, not a real release; the worker no
  longer chooses a route.
- **R5 (p3a doctrine), 2026-12-07 (human, in chat):** "Approve, then /prm".
  The `AUTONOMY.md` ruling (a) extension in PyAutoBrain#808 (one navigator
  regeneration push; resolve conflicts touching only `llms-full.txt` /
  `workspace_index.json`) is approved; merged.
- **R6 (p2b marker), 2026-12-07 (human, in chat):** "Both markers".
  `worktree.sh` refuses `PYAUTO_WT_FORCE=1` when `CLAUDECODE` (set by Claude
  Code in chat sessions and sub-agents; checked present in a desktop chat
  session 2026-12-07) OR `PYAUTO_AGENT_SESSION` is set, beside the existing
  `PYAUTO_SHIFT_WORKER` refusal. Brain ships a snippet + install note for
  `PYAUTO_AGENT_SESSION` (for Codex); the human installs it; agents never
  edit `~/.claude`.
- **R7 (RAL fix, PyAutoBrain#798), 2026-12-07 (human, in chat):** "options
  1 + 4 + 5". (1) Brain reads keychain's agent socket (e.g.
  `~/.keychain/$HOSTNAME-sh`) at tick time and passes `SSH_AUTH_SOCK` to
  workers via `shift_env`; (4) the human adds `BatchMode yes` /
  `KbdInteractiveAuthentication no` / `PasswordAuthentication no` to the
  `jump_finan` Host block in `~/.ssh/config` themselves; (5) `_ral.probe`
  tests the worker env, staying a warning. No dotfile/SSH-config edit by
  agents; no passphrase-less key.
- **R8 (p4a drafted expected-effects), 2026-12-07 (human, in chat):** "4a
  yes it may do that". `batch brief --new` may write a drafted
  `expected-effects:` line carrying a draft marker; leg 4 refuses a line
  that still carries the marker; the human confirms by removing the
  marker. Clears p4a's Gate.
- **R9 (p4b regenerable allowlist), 2026-12-07 (human, in chat):** "4b
  yeah delete them they are safe". Simulated datasets and test-mode output
  in a task worktree count as regenerable; `worktree_remove` may delete
  untracked/ignored files matching that allowlist and refuses (naming the
  paths) for anything else. Clears p4b's Gate; 4b runs after 4a merges.
- **R9a (p4b tool caches), 2026-12-07 (human, on PyAutoBrain#822):** "Keep
  caches". Tool caches (`__pycache__`, `*.pyc`, `.pytest_cache`,
  `.mypy_cache`, `.ruff_cache`, `.ipynb_checkpoints`) stay in the regenerable
  allowlist
  (https://github.com/PyAutoLabs/PyAutoBrain/pull/822#issuecomment-7482381753).

## Members

- Phase 1a: DONE → `complete/2026/12/filed-rows-hold-nothing.md` (PyAutoBrain#797);
  DONE → `complete/2026/12/mind-filed-rows-no-branch-marker.md` (PyAutoMind#622);
  follow-up DONE → `complete/2026/12/shift-reliability-p1a-filing-text.md` (PyAutoBrain#812);
  remainder DONE → `complete/2026/12/shift-reliability-p1a-remainder.md` (PyAutoBrain#817)
- Phase 1b: DONE → `complete/2026/12/shift-reliability-p1b-queue-coverage.md` (PyAutoBrain#800)
- Phase 1c: DONE → `complete/2026/12/shift-reliability-p1c-host-lanes.md` (PyAutoBrain#802)
- Phase 1d: DONE → `complete/2026/12/shift-reliability-p1d-fresh-brief.md` (PyAutoBrain#804)
- Phase 1: COMPLETE (1a PyAutoBrain#797 + PyAutoMind#622, 1b #800, 1c #802, 1d #804)
- Phase 2: DONE → `complete/2026/12/shift-reliability-p2-watcher-origin.md` (PyAutoBrain#806);
  DONE → `complete/2026/12/shift-reliability-p2-mind-checkout-check.md` (PyAutoHeart#396)
- Phase 2: COMPLETE (Brain #806, Heart #396)
- Phase 2b: DONE → `complete/2026/12/shift-reliability-p2b-force-flag.md` (PyAutoBrain#813)
- Phase 3a: DONE → `complete/2026/12/shift-reliability-p3a-navigator.md` (PyAutoBrain#808)
- Phase 3b: DONE 2026-12-06 — diagnosis delivered, `complete/2026/12/shift-reliability-p3b-worker-ral-ssh.md`; fix chosen on PyAutoBrain#798 (R7)
- Phase 3c: DONE → `complete/2026/12/shift-reliability-ral-worker-agent.md` (PyAutoBrain#814) (R7 options 1 + 5; option 4 is the human's `~/.ssh/config` act)
- Phase 4: DONE → `complete/2026/12/release-close-superseded-colab-prs.md` (PyAutoHands#349);
  Phase 4a: DONE → `complete/2026/12/shift-reliability-p4a-expected-effects.md` (PyAutoBrain#818 + Mind 6d4c60f89);
  Phase 4b: DONE → `complete/2026/12/shift-reliability-p4b-regenerable.md` (PyAutoBrain#822) (R9 + R9a);
  follow-up DONE → `complete/2026/12/shift-reliability-p4b-prm-wording.md` (PyAutoBrain#824, issue #823; glance, human /prm)

## Log

- 2026-12-06 — filed from shift 2026-12-06-pm's incidents (PyAutoMind#619);
  human approved filing as an epic and running the phases in auto mode.
  Queued at the top of queue.md.
- 2026-12-06 — adversarial review applied and rulings R1–R4 recorded. p1a
  narrowed to `status: filed` rows and both readers (parity test); Mind 1a
  half retargeted to REFERENCE.md and the community filing path; p1c no
  longer waits on 3b; p1d renamed to a fresh-brief scope; p2 rewritten (tick
  reads origin/main with no fetch or write; force-flag ban inside
  `worktree.sh`; no hook); p3a witness made local; p3b renamed to a
  diagnosis outside the Brain chain; p4 Brain split into gated 4a
  (expected-effects drafts) and 4b (regenerable allowlist); phase-4 witness
  reworded; the epic runs via `--auto` `/start_dev` from chat, not a shift.
- 2026-12-06 — four PRs MERGED via human /prm and closed out. Phase 1a
  (both halves): Brain PyAutoBrain#797
  (`complete/2026/12/filed-rows-hold-nothing.md`) and Mind PyAutoMind#622
  (`complete/2026/12/mind-filed-rows-no-branch-marker.md`, glance shadow row
  appended); its text-only follow-up
  `shift_reliability_p1a_brain_filing_text_marker.md` stays filed. Phase 2
  Heart half PyAutoHeart#396
  (`complete/2026/12/shift-reliability-p2-mind-checkout-check.md`). Phase 4
  Hands Colab-bump PRs PyAutoHands#349
  (`complete/2026/12/release-close-superseded-colab-prs.md`). p1b's
  Blocked-by is cleared; next in the Brain chain: 1b.
- 2026-12-06 — phase 1b MERGED via human /prm (PyAutoBrain#800, 3853860;
  issue PyAutoBrain#799 closed) and closed out
  (`complete/2026/12/shift-reliability-p1b-queue-coverage.md`). Before merge,
  382a082 renamed a test-fixture repo to a synthetic name for the CI tenant
  firewall; Brain test fixtures must use synthetic repo names. p1c's
  Blocked-by names p1b; next in the Brain chain: 1c.
- 2026-12-06 — phase 1c MERGED via human /prm (PyAutoBrain#802, 16afc71f92;
  issue PyAutoBrain#801 closed) and closed out
  (`complete/2026/12/shift-reliability-p1c-host-lanes.md`). Laptop shifts now
  get the `gpu` lane automatically along with `wsl-data`; the human merged it
  knowing this. p1d's Blocked-by names p1c; next in the Brain chain: 1d.
- 2026-12-06 — phase 1d MERGED via human /prm (PyAutoBrain#804, ead190bb57;
  issue PyAutoBrain#803 closed) and closed out
  (`complete/2026/12/shift-reliability-p1d-fresh-brief.md`). Phase 1 is
  COMPLETE: 1a (PyAutoBrain#797 + PyAutoMind#622), 1b (#800), 1c (#802),
  1d (#804). p2's Blocked-by names p1d; NEXT in the Brain chain: 2.
- 2026-12-06 — phase 2 Brain half MERGED via human /prm (PyAutoBrain#806,
  2f14231987; issue PyAutoBrain#805 closed) and closed out
  (`complete/2026/12/shift-reliability-p2-watcher-origin.md`). Phase 2 is
  COMPLETE: Brain #806, Heart #396. Filed follow-up p2b
  (`shift_reliability_p2b_force_flag_chat_agents.md`): #806's force-flag ban
  keys only on PYAUTO_SHIFT_WORKER=1, but the incident was a chat-launched
  /prm sub-agent; the human chooses the marker mechanism. p3a's Blocked-by
  is cleared; NEXT in the Brain chain: 3a.
- 2026-12-07 — phase 3a MERGED via human /prm (PyAutoBrain#808, c922922;
  issue PyAutoBrain#807 closed) and closed out
  (`complete/2026/12/shift-reliability-p3a-navigator.md`). The human
  approved #808's `AUTONOMY.md` ruling (a) extension in chat before the
  merge (R5). p4a's Blocked-by (3a) removed; NEXT in the Brain chain: 4a.
- 2026-12-07 — human rulings R5–R7 recorded. R6 clears p2b's Gate (both
  markers: `CLAUDECODE` or `PYAUTO_AGENT_SESSION`); `Gate-cleared:` line
  added to the p2b prompt. R7 picks the #798 RAL fix (options 1 + 4 + 5),
  recorded on PyAutoBrain#798; the fix prompt is filed through start_dev,
  and the `~/.ssh/config` change is the human's act.
- 2026-12-07 — phase 3c filed from R7 (PyAutoBrain#798): workers get
  keychain's agent socket via `shift_env`/`worker_env`, and `_ral.probe`
  tests the worker env. The human approved the plan in chat ("Yes, all
  three"); runs from chat in parallel with p1a-filing-text and p2b (no file
  overlap).
- 2026-12-07 — phase 3c PR open: PyAutoBrain#814 (issue #811); 3390 tests
  pass; awaiting human /prm. Option 4 (`~/.ssh/config`) is still the
  human's step.
- 2026-12-07 — p1a Brain text follow-up MERGED via human /prm
  (PyAutoBrain#812, 97e259aca3; issue PyAutoBrain#809 closed) and closed out
  (`complete/2026/12/shift-reliability-p1a-filing-text.md`; glance shadow
  row appended, human-/prm so left out of the count). Two prompt edits the
  approved plan left out (start_dev_for_user.md step 6 pointer; the "marker
  replaced" text in start_library / start_workspace) are re-filed as
  `draft/feature/pyautobrain/shift_reliability_p1a_brain_filing_text_remainder.md`.
- 2026-12-07 — phase 2b MERGED via human /prm (PyAutoBrain#813, 2fce643da6;
  issue PyAutoBrain#810 closed) and closed out
  (`complete/2026/12/shift-reliability-p2b-force-flag.md`). `worktree.sh`
  now refuses `PYAUTO_WT_FORCE=1` on `PYAUTO_SHIFT_WORKER`, `CLAUDECODE` or
  `PYAUTO_AGENT_SESSION`. The human still checks that `CLAUDECODE` is unset
  in a plain terminal; the stale-claim message's shift-only branch was kept
  on purpose.
- 2026-12-07 — phase 3c MERGED via human /prm (PyAutoBrain#814, 73e4e84923;
  issue PyAutoBrain#811 closed) and closed out
  (`complete/2026/12/shift-reliability-ral-worker-agent.md`). Shift workers
  and spares now carry keychain's live agent socket as `SSH_AUTH_SOCK`; the
  RAL probe tests the worker env and warns when keychain is still locked
  since boot. Remaining: the human's option-4 step (`BatchMode yes`,
  `KbdInteractiveAuthentication no`, `PasswordAuthentication no` in the
  `jump_finan` Host block of `~/.ssh/config`); the boot limit (workers fail
  until an interactive terminal unlocks keychain); a real watcher-started
  worker transcript at the next shift granting `ral`. PyAutoBrain#798 left
  open for the human.
- 2026-12-07 — human rulings R8 (p4a) and R9 (p4b) recorded; `Gate-cleared:`
  lines added to both prompts. p4a starts now from chat (approved "4a yes");
  p4b runs after p4a merges.
- 2026-12-07 — the human reports adding the `jump_finan` ssh options (R7
  option 4) and checking `CLAUDECODE` in a plain terminal (p2b follow-up).
  The ssh lines were found placed after `Host ssh.github.com`; the human was
  asked to move them under `Host jump_finan`.
- 2026-12-07 — p1a remainder PR-OPEN: PyAutoBrain#817 (issue #815); witness
  grep hits all three skills, `pytest tests/` 3397 passed, Heart dev-ship
  GREEN. Stops at PR-open for human /prm.
- 2026-12-07 — phase 4a PR open: PyAutoBrain#818 (issue #816); 3404 tests
  pass; awaiting human /prm. R8 doctrine: AUTONOMY.md leg 4 in the PR;
  Mind `batches/AGENTS.md` pushed to main (ledger-only path). p4b runs
  after 4a merges.
- 2026-12-07 — p1a remainder MERGED via human /prm (PyAutoBrain#817,
  ec5cab2106; issue PyAutoBrain#815 closed) and closed out
  (`complete/2026/12/shift-reliability-p1a-remainder.md`; glance shadow row
  appended, human-/prm so left out of the count). Phase 1a is fully done.
  #817's PR body carried #818's text (`Closes #816`), so the merge
  auto-closed #816; it was reopened at close-out — p4a stays open in #818.
- 2026-12-07 — phase 4a MERGED via human /prm ("Merge 818"; PyAutoBrain#818,
  d3567da55e, ci-verdict GREEN; issue PyAutoBrain#816 closed) and closed out
  (`complete/2026/12/shift-reliability-p4a-expected-effects.md`; Mind half
  `batches/AGENTS.md` already on main as 6d4c60f89; Consequence judge, no
  shadow row). p4b's `Blocked-by:` removed; p4b starts now (R9).
- 2026-12-07 — phase 4b PR open: PyAutoBrain#822 (issue #821). Allowlist in
  `bin/worktree_regenerable.py`: simulated datasets (dataset_provenance
  REGENERABLE, clean_slate's DATASET_REPOS only), test-mode output
  (`output/test_mode/`, smoke reports), tool caches (beyond R9's wording;
  flagged for the human in the PR). 3443 tests pass, Heart dev GREEN.
  Follow-up: `skills/prm` close-out step 5 wording should cite the
  allowlist (left out; that skill was open in pr-body-cross-task-guard).
  Awaiting human /prm.
- 2026-12-07 — phase 4b MERGED via human /prm (PyAutoBrain#822, 53f89f6ac0,
  ci-verdict GREEN; issue PyAutoBrain#821 closed) and closed out
  (`complete/2026/12/shift-reliability-p4b-regenerable.md`; Consequence
  judge, no shadow row). Ruling R9a recorded: tool caches stay on the
  allowlist. `worktree_remove` now refuses on any untracked/ignored file
  outside the allowlist (e.g. `build/`, `*.egg-info`, a local venv) — expect
  early close-out refusals. The deferred `skills/prm` close-out step 5
  wording is filed as
  `draft/feature/pyautobrain/shift_reliability_p4b_prm_closeout_wording.md`.
- 2026-12-07 — all phases shipped 2026-12-07; remaining:
  `draft/feature/pyautobrain/shift_reliability_p4b_prm_closeout_wording.md`
  (glance follow-up), plus the human's checks (p2b `CLAUDECODE`; R7 option-4
  ssh lines moved under `Host jump_finan`). Epic left in `draft/` for the
  human to close.
- 2026-12-07 — p4b follow-up MERGED via human /prm (PyAutoBrain#824,
  b68b8e5e5a, ci-verdict GREEN, pr_body_check OK; issue PyAutoBrain#823
  closed) and closed out (`complete/2026/12/shift-reliability-p4b-prm-wording.md`;
  glance shadow row appended, merged-unchanged). Every phase and follow-up
  has now shipped; the only remaining item is the real-worker RAL check at
  the next shift granting `ral` (PyAutoBrain#798 open). Epic left in `draft/`
  for the human to close.
- 2026-12-07 — EPIC CLOSED by the human in chat ("close the epic we'll deal with the ral bit in due course"). Every phase and follow-up shipped; the real-worker RAL check stays on PyAutoBrain#798 (open), outside this epic.

## Retired from epics.md (2026-12-07)

## shift-reliability
- title: Shift reliability — shifts that don't go idle (filed rows hold nothing, queued prompts named in the brief + early-close forecast, host lanes, fresh brief after an early close), no shared-checkout drift (tick reads the brief from origin/main, worktree.sh refuses PYAUTO_WT_FORCE in agent sessions, Heart dirty-checkout report), worker quality gates (navigator regeneration, RAL auth diagnosis), less Heart noise and launch friction (releases close superseded Colab-bump PRs, gated expected-effects drafts and regenerable-data allowlist)
- ledger: draft/feature/pyautobrain/shift_reliability_epic.md
- status: COMPLETE 2026-12-07 (closed by the human in chat; the real-worker RAL check on PyAutoBrain#798 is left for a later shift granting `ral`) — FILED 2026-12-06; adversarial review applied; R1–R4 ruled. MERGED 2026-12-06: phase 1a both halves (PyAutoBrain#797, complete/2026/12/filed-rows-hold-nothing.md; PyAutoMind#622, complete/2026/12/mind-filed-rows-no-branch-marker.md; text follow-up p1a_brain_filing_text_marker still filed), phase 2 Heart half (PyAutoHeart#396, complete/2026/12/shift-reliability-p2-mind-checkout-check.md), phase 4 Hands Colab-bump PRs (PyAutoHands#349, complete/2026/12/release-close-superseded-colab-prs.md), phase 1b queue coverage (PyAutoBrain#800, complete/2026/12/shift-reliability-p1b-queue-coverage.md), phase 1c host lanes (PyAutoBrain#802, complete/2026/12/shift-reliability-p1c-host-lanes.md), phase 1d fresh brief after early close (PyAutoBrain#804, complete/2026/12/shift-reliability-p1d-fresh-brief.md). phase 2 Brain half (PyAutoBrain#806, complete/2026/12/shift-reliability-p2-watcher-origin.md). Phase 1 COMPLETE (1a #797 + Mind #622, 1b #800, 1c #802, 1d #804). Phase 2 COMPLETE (Brain #806, Heart #396). Later: 3a #808, 3b diagnosis, 3c #814, 2b #813, 1a follow-ups #812/#817, 4a #818, 4b #822 (complete/2026/12/shift-reliability-p4b-regenerable.md; R9a keep caches). p4b follow-up #824 (complete/2026/12/shift-reliability-p4b-prm-wording.md). Every phase and follow-up shipped 2026-12-07; the only remaining item is the real-worker RAL check at the next shift granting `ral` (PyAutoBrain#798 open); the human closes the epic.
- notes: from shift 2026-12-06-pm's twelve incidents (PyAutoMind#619, batches/2026-12-06-pm.md); runs via --auto start_dev from a chat session, not a shift (every target is an organ a shift never edits). Brain chain by Blocked-by: 1a → 1b → 1c → 1d → 2 → 3a → 4a → 4b; 3b is a diagnosis outside the chain; 4a/4b are human-required with a Gate. Mind 1a half, Heart phase-2 check and Hands phase-4 Colab-bump prompt are independent. Boundaries: no dotfile/settings/hook edits; PYAUTO_WT_FORCE refused to agents inside worktree.sh; review-minutes-actual gate unchanged; merge/close stay human.
