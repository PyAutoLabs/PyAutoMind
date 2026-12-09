Merged 2026-12-09 on the human's /prm: PyAutoBrain#846 (80e560097) and PyAutoMind#631 (7106ea18a, docs). Issue PyAutoBrain#843. Tier judge. Phase 6c of physiology-life; phase 6 is complete.

## What shipped
- `batch brief --new <slot> --processes growth=N,homeostasis=M` composes one brief with a Growth block (the dev composer's tasks, goals, dip) and a Homeostasis block (the maintenance writer's prompts and `maintenance:`); live by default, `--shadow` makes the whole shift propose-only; `merge-cap: 5` split by share, stated in plain words by `brief --check`.
- The `/shift` skill (`skills/shift/`): compose, check, show per-process limits, the merge split and the review-minute forecast, take the heart-ack in the human's words, push on Go. `/batch` and `/cockpit` point to it.
- Merge budget now moves between processes: a close-out refused only by its own process's merge cap waits (`merge_cap_waits`) while the allocator can move merges to it, recorded as the existing `reallocated` event.
- `/add <task> <process>` names the block an added task joins (Growth by default).
- Launch from the phone: AUTONOMY.md amendment 2026-12-09 lets an idle watcher run one read-only `git fetch` of Mind `main` at most every 5 minutes (home `STOP` holds it; `PYAUTO_IDLE_FETCH=off` turns it off); never pulls or writes the shared checkout. Folds and retires `draft/feature/pyautobrain/shift_launch_from_phone.md`.
- Mind docs: `batches/AGENTS.md`, `policy/shift_watcher.md`.

## Witness
Full Brain suite 3781 passed, 1 skipped; witnesses 1-5 (composer brief passes `brief --check`; `/shift` walked through on a scratch Mind; merge-cap wait and one `reallocated` event; a brief pushed from a second clone found by the idle fetch with a clean working tree; zero diff for 6a/6b single-process replays and eight single-process `brief --new` cases). Mind tests 1078 passed. PR CI first failed only the skill line-count budget (`skills/cockpit/` at 203 lines); fixed on the branch (c992cab) by rewrapping the `/add` bullet, then green on 3.12 and 3.13.

## Before it shipped
Brain Tests on main were RED from a timing race in the live-check fault test (not 6a/6b code); fixed first under the corrective-PR exception (PyAutoBrain#845, record `complete/2026/12/live-check-stub-race.md`).

## Build decisions accepted by the human (2026-12-09)
Idle fetch obeys a home-level STOP and has an off switch, claiming its time before fetching; a late brief is not open; no tick change needed; `--processes` needs both processes and refuses `--maintenance`/`--live`; the merge-cap wait covers merge close-outs only and adds no new event kind.

## Next
Phase 7 (mid-shift organ fixes) needs a human ruling on the intervention window first. Deferred drafts: `draft/feature/pyautobrain/physiology_life_cap_per_process.md`, `physiology_life_per_pick_stale_exemption.md`. A two-process test shift via `/shift`.

## Original prompt

# Physiology and Autonomic phase 6c: the `/shift` door, and what 6b left open

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- autonomy
- orchestration
Difficulty: large
Autonomy: human-required
Priority: high
Filed: 2026-12-09
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/843
Epic: physiology-life
Consequence: judge
Witness: (1) `batch brief --new <slot> --processes growth=70,homeostasis=30 --out <file>` writes one brief with a Growth block (the dev composer's tasks, goals and dip) and a Homeostasis block (the maintenance writer's generated prompts and `maintenance:`), makes its shift issue, and passes `brief --check`; (2) the `/shift` skill, walked through on a scratch Mind (no push), composes that brief, shows the plan per process, asks for the heart-ack when Heart needs one, and stops at the human's Go; (3) in the 6b fake two-process harness, a close-out refused by its process's merge cap waits rather than being final, and the allocator moves an idle process's unspent merge budget so the close-out takes a slot, with one `reallocated` event; (4) single-process `brief --new` (with and without `--maintenance`) output is unchanged, the 6a/6b replays still give zero diff, and every existing `tests/test_orchestrator_*.py`, `tests/test_physiology_*.py`, `tests/test_batch_*.py`, `tests/test_brief_processes.py` and `tests/test_physiology_allocate.py` suite passes unchanged
Review-minutes: 30
Unattended: never
Lane: local-dev
Session: suggested Opus 5.5 at high effort, as for 6a and 6b (human to confirm at launch)

## Request (human, 2026-12-09)

"Write 6c prompt", after 6b merged (PyAutoBrain#842, issue PyAutoBrain#841, record
`complete/2026/12/physiology-life-p6b-one-loop-budgets.md`). The last part of phase 6 of the
epic (ledger `draft/feature/pyautobrain/physiology_life_epic.md`). The epic's design:
"One `/shift` door: it composes the plan across processes, the human approves, and the push
is the dispatch as today." 6a delivered the process blocks and tagging; 6b runs them in one
loop with per-process budgets and the allocator. Nothing yet writes a multi-process brief:
today a human would have to hand-edit one.

## Human rulings (2026-12-09, binding for 6a-6c)

1. **One share for all budgets** (token-budget, sessions, merge-cap); shares sum to at most
   100, carved out of the totals, never added.
2. **Reallocation is deterministic**, in a physiology module; never raises a total; each
   move is an event and a digest row.
3. **Library contention: Growth's named tasks first**, otherwise the process furthest below
   its share; one worker per library either way.
4. **Review-minutes stay one budget** for the whole shift.

Unchanged and binding: a batch launch is the human's act (`AUTONOMY.md`, "What a batch
launch is"); the heart-ack is the human's words, never the agent's; never two open briefs;
pushing the brief is the launch.

## What 6b left open (accepted by the human at 6b ship, 2026-12-09)

- **Merge-cap budget does not move.** A close-out refused by its process's merge cap is
  final for the shift, like every close-out refusal (`_orchestrator.py` ~6480, "Final for
  this shift, like every refusal"), so no merge refusal feeds the allocator. Merge limits
  are enforced per process; ruling 2 works for sessions and tokens only.
- **Deferred from 6b:** `/add <task> <process>` (today an `/add` joins Growth), `/cap <key>
  <n> <process>`, and a per-pick Heart stale exemption (today it holds only when every
  block is Homeostasis, checked once at launch).

## Survey (2026-12-09, canonical Brain at 194e1eb after #842; spot-checked)

- **The existing door is `/batch`** (`skills/batch/batch.md`, 157 lines; launch steps in
  `skills/batch/reference.md` "Launching a shift brief"): the three things a human says
  (plan, adjust, "Go."), `brief --new … --out` composes and makes the shift issue,
  `brief --check` validates and reads Heart, the human's heart-ack, push from the
  watcher's Mind checkout (or fetch and compare `git hash-object` with
  `origin/main:batches/<slot>.md`), then stop. `/cockpit` watches a running shift.
- **Two composers, one per process today:** `new_brief` (`agents/conductors/batch/_batch.py`
  ~1983: goals from `goals.md`, `backlog: scoped` from the goals' epics/tags, the
  keep-Heart-green lane) and `new_maintenance_brief` (~3373, with `_main_maintenance_brief`
  ~3416: the maintenance writer's generated prompts, `maintenance:` block, `merge-cap: 5`,
  `shadow: yes` unless `--live`, `board_before.<slot>.json`, `maintain.json`). CLI flags
  at ~1339-1461 (`--new`, `--maintenance`, `--maintenance-cap`, `--maintenance-tiers`, …).
- **Heart at launch:** the heart-ack and the ruling-A/R1 exemptions (~2523-2611, 2744,
  2901-2933); the Homeostasis stale exemption reads `_brief.homeostasis_only` (~2557, 2700).
- **Close-out merge slots:** `_merge_slots.room(..., pending_process=…)` (~6477) with
  per-process caps published at ~5800; a refusal calls `refuse(...)` and `continue`.
- **Chat commands:** `CAP_KEYS` (~3703), `_cmd_cap` (~3961), `_cmd_add` (~4059).
- **The allocator:** `agents/physiology/_allocate.py` (`ceilings`, `effective`, `allocate`,
  `could_receive`, `annotate`), called after the first spawn pass with one retry pass.
- **Launch from elsewhere:** `draft/feature/pyautobrain/shift_launch_from_phone.md` (filed
  2026-11-17): an idle watcher never fetches, so a brief pushed from another machine is
  never found.

## Plan for 6c (sketch; the planning session refines it)

1. **Composer.** `batch brief --new <slot> --processes growth=<n>,homeostasis=<m>` writes
   one brief with a `processes:` block: Growth's block from `new_brief`'s tasks, dip and
   scope; Homeostasis's from `new_maintenance_brief`'s generated prompts and `maintenance:`
   block. Shared keys (goals, caps, lanes, `review-minutes:`, `review-at:`, `issue:`,
   `heart-ack:`) stay at the top. Decide how the maintenance writer's side effects
   (`board_before`, `maintain.json`, `--live` versus `shadow:`) apply to a mixed brief.
   Without `--processes`, both composers are unchanged.
2. **The `/shift` skill.** Either a new `skills/shift/` or a `/batch` mode; decide in the
   plan (a thin door over `/batch`'s launch steps is the likely shape). It composes, runs
   `brief --check`, shows the plan per process with each process's ceilings and forecast
   review minutes against the one budget, takes the heart-ack in the human's words, and
   pushes on the human's Go, as `/batch` does. Install via `bin/install.sh`; add it to
   `skills/COMMANDS.md`.
3. **Merge-cap reallocation.** A close-out refused only by its own process's merge cap
   waits (not final) while the allocator could move merge budget to it, and that refusal
   counts as "refused by own ceiling" for the allocator's `merges` budget. Every other
   close-out refusal stays final.
4. **Deferred items:** decide at plan approval which of `/add <task> <process>`,
   `/cap <key> <n> <process>` (lowering only; never above the share-derived ceiling) and
   the per-pick stale exemption land here; the rest get their own draft.
5. **Phone launch (optional):** consider folding in the idle-watcher fetch from
   `shift_launch_from_phone.md`, or leave it to its own prompt and say why.
6. **Docs:** Mind `batches/AGENTS.md` (the `--processes` composer) as a companion PR;
   Brain `agents/conductors/batch/AGENTS.md`, `skills/batch/`.
7. **Tests:** the composer (shape, `brief --check` pass, single-process unchanged), the
   merge-cap path in the 6b harness, and any deferred item taken. Use organ repos as
   fixture repos (tenant firewall); read argv after `--name` (CI's systemd-run scope).

Open questions for plan approval: `/shift` as its own skill or a `/batch` mode; the
mixed brief's `shadow:`/`--live` rule and maintenance side effects; which deferred items
land; whether the phone-launch fetch is folded in.

Tier and merge mode: judge, so the human's /prm.

## After 6c

Phase 6 is complete when this merges. The epic's next phase is 7 (mid-shift organ fixes:
a ruling on the intervention window, then pause, merge, resume), per the ledger.
