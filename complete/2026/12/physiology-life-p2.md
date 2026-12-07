## physiology-life-p2
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/827
- completed: 2026-12-07
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/828
- library-pr: https://github.com/PyAutoLabs/PyAutoMind/pull/625
- epic: physiology-life, phase 2 (ledger `draft/feature/pyautobrain/physiology_life_epic.md`)
- tier: glance declared, but merged by the human's /prm because the PR adds a public name (`pyauto-brain physiology`); Brain 26decf6. CI GREEN 3/3 (pytest 3.12, 3.13, docs-build)
- summary: |
    Gave the Physiology layer one machine-readable source. No behaviour change.
    `config/physiology.yaml` holds Growth (dev orchestrator), Homeostasis (maintenance orchestrator), Metabolism (science orchestrator), Adaptation (experiment orchestrator) and Life (master orchestrator) with name, display, descriptive, role, kind, status, sources, executor, merge-tiers, board, goals-prefix and code.
    `bin/physiology_sync.py --check | --write` renders four marked blocks: the ORGANISM.md process list, the docs/concepts/physiology.md table, the router's PHYSIOLOGY_* arrays and `_status.py`'s PROCESS_LABEL. It refuses an invalid registry, including one where Growth or Homeostasis is not live.
    `pyauto-brain physiology [--json]` is a read-only surface. The Brain board directory gains a Physiology group read from the router roster. The Mind dashboard's Shift heading names a running shift's process (a `maintenance:` block in the brief means Homeostasis, otherwise Growth); this is a label only. Read the Docs gains concepts/physiology.
- decisions:
    - Generated blocks, not run-time yaml reads, because the router is bash and `_status.py` must stay stdlib-only for the Mind's bare dashboard_refresh run.
    - Added a `role` key (one sentence) so the generated ORGANISM.md list keeps phase 1's wording.
    - Executors: Growth and Homeostasis pr-worker, Metabolism ral-packet, Adaptation campaign, Life none. Unattended merge tiers: notify and glance for the two live processes, none for the others.
- gates: Brain 3478 passed, 3 skipped; every tests/test_orchestrator_*.py suite unchanged and passing; sphinx 0 warnings; tenant firewall OK. The independent Opus review returned FINDINGS (2 plus 1 robustness note), all fixed: a repo-wide paired-name guard, plain words on the docs page, and the live-process guard. Heart RED at the start_dev door under the human's development-only override for phase 2.
- traps:
    - This remote surface has `gh api` (REST) but no `mcp__github__*` tools, despite what the handoff said.
    - The Mind PR's Dashboard Refresh check fails when the branch's committed dashboard is stale after registry edits. Regenerate on the branch with Brain main's renderer.
    - `board/_homeostasis.py` TITLE is still a literal (the module imports batch code lazily). The repo-wide test guards it.
- follow-ups:
    - Phase 3 (the process key and the two process modules) has no prompt yet.

## Original prompt

# Physiology and Life phase 2: the registry, and the names everywhere…

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- autonomy
- orchestration
Difficulty: medium
Autonomy: supervised
Priority: high
Status: issued (PyAutoBrain#827)
Filed: 2026-12-07
Issued: 2026-12-07
Epic: physiology-life
Phase: 2
Consequence: glance
Witness: `python3 bin/physiology_sync.py --check` exits 0 on the branch and exits 1 after a hand edit inside any generated block; `pyauto-brain physiology` lists Growth (dev orchestrator), Homeostasis (maintenance orchestrator), Metabolism (science orchestrator), Adaptation (experiment orchestrator) and Life (master orchestrator) with their status; a Brain test asserts the names in `config/physiology.yaml` equal the paired names in `ORGANISM.md`; the board fixture test shows a Physiology group; every existing `tests/test_orchestrator_*.py` suite passes unchanged
Review-minutes: 15
Unattended: never
Lane: any

## Why

Phase 1 (record `complete/2026/12/physiology-life-p1.md`) wrote the Physiology layer and
Life (master orchestrator) into `AUTONOMY.md` and `ORGANISM.md` by hand. This phase gives
the layer one machine-readable source, so the docs, the router, the Brain board and the
Mind dashboard all show the same names and none of them is a second hand-written roster.
The epic ledger is `draft/feature/pyautobrain/physiology_life_epic.md`; read its "Human
decisions" and "Design → The registry" first.

## What to build

1. **`config/physiology.yaml`**, the single source. One entry per process plus Life:

   | key | meaning |
   |---|---|
   | `name` | `growth`, `homeostasis`, `metabolism`, `adaptation`, `life` |
   | `display` | the physiology name, e.g. `Growth` |
   | `descriptive` | e.g. `dev orchestrator`; every rendering shows `Growth (dev orchestrator)` |
   | `kind` | `process` or `supervisor` (Life only) |
   | `status` | `live` (Growth, Homeostasis), `planned` (Metabolism, Adaptation), `building` (Life) |
   | `sources` | where its tasks come from today, in words the code already uses |
   | `executor` | `pr-worker`, `ral-packet` or `campaign` |
   | `merge-tiers` | the Consequence tiers it may merge unattended, as doctrine already grants them; none for planned entries and for Life |
   | `board` | the board section that is its own, if any (Homeostasis: `board/_homeostasis.py`) |
   | `goals-prefix` | Homeostasis: `maintenance:`; others empty until phase 3 |
   | `code` | the module that runs it today (`agents/conductors/batch/`), or empty |

   Four processes and Life. There is no fifth: the human confirmed 2026-12-07 that
   "testing" means Homeostasis.
2. **`bin/physiology_sync.py`** with `--check` and `--write`, modelled on PyAutoMind's
   `scripts/repos_sync.py`. It renders the registry into marked generated blocks: the
   process list in `ORGANISM.md` "Physiology: processes and Life" (replace the
   hand-written list from phase 1 with the generated one, keeping the prose around it),
   and a `PHYSIOLOGY_ORDER` roster in `bin/pyauto-brain` beside `CONDUCTOR_ORDER` and
   `FACULTY_ORDER`. Decide at plan time whether the router reads the yaml at run time or
   carries a generated block; either way the yaml is the only place a name is typed.
3. **`pyauto-brain physiology [--json]`**: a read-only listing of the registry. It is a
   surface, not a conductor: it decides nothing and starts nothing.
4. **Brain board**: the Agents and workflows directory (`board/_board.py`
   `collect_doors`) gains a Physiology group built from the roster, never typed by hand.
   Reuse the board's standard collapsible block.
5. **Mind dashboard labels**: where the dashboard reports a shift in flight
   (`agents/conductors/batch/_status.py` and the intake renderer), label it with the
   paired process name, using the phase 1 reading: a brief with a `maintenance:` block is
   Homeostasis (maintenance orchestrator), any other is Growth (dev orchestrator). A label
   only; no new field is read or written (the `process` key is phase 3).
6. **Read the Docs**: one concepts page for the Physiology layer under
   `PyAutoBrain/docs/concepts/`, linked from the index, written to
   `skills/WRITING_STYLE.md`.
7. **Tests**: the sync check in both directions, the registry-equals-ORGANISM test, the
   board fixture, the listing verb.

## Boundaries

- No behaviour change. No edit to `_orchestrator.py`, `_brief.py` parsing, the tick, the
  hook or any systemd unit. `_status.py` gains a label and nothing else.
- Always pair the names. Never a bare `life` identifier in code: it matches `lifecycle`
  everywhere. Use `physiology` for the module and verb, and `life` only as a registry
  value.
- "Vitals" stays the Heart-reading faculty's word; Life's checks are reflexes.
- This targets an organ, so it never runs inside a shift. Under `--auto` it stops at
  PR-open: it adds a public name (`pyauto-brain physiology`), so the merge is the human's
  `/prm` whatever the tier.
- Tests in organ repos use synthetic repo names (CI tenant firewall).
- Out of scope: the `process` key (phase 3), anything of Life's runtime (phases 4 and 5),
  the PyAutoScientist landing page.

<!-- formalised by the Intake (Conception) Agent on 2026-12-07 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/6bfa335c-4e28-4a9a-9855-fb764194c730/scratchpad/physiology_life_p2_registry_and_naming.md -->
