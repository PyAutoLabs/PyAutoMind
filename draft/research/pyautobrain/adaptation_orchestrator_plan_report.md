# Adaptation (experiment orchestrator): the plan

Filed: 2026-12-20

Phase 15 of the autonomous-orchestrators epic. Issue: PyAutoBrain#866. Written 2026-12-20 (Opus 5.5).
Planning only: this document builds nothing and submitted no compute.

## What Adaptation is

Adaptation (experiment and capability-speedup orchestrator) is the Physiology process for work
that ends in a **verdict**, not a merged PR: profiling campaigns, sampler trials, "make this
likelihood faster" experiments, and new capability whose purpose is speed. It is registered in
`PyAutoBrain/agents/physiology/_physiology.py` as `adaptation`, `status: planned`,
`executor: campaign`, `merge_tiers: ()`.

In a shift, Adaptation advances a campaign by **one step**. Every step ends in one of three
parked states, and Adaptation itself never merges, never submits compute and never writes a
verdict:

| A step ends in | Who acts next | Where it shows |
|---|---|---|
| a results PR (code, results, catalogue) | the human merges at `/prm` | the PR |
| a RAL packet, status `awaiting-compute-go` | the human replies `/go <packet>` | the shift issue |
| a proposed verdict, status `awaiting-ruling` | the human rules in their own words | a proposal file, indexed as a `kind: verdict` decision only once ruled |

The loop for one campaign: card (brief) → local pilot → packet → runs → results PR → proposed
verdict → ruling → routed to the boards.

## What the surveys found (2026-12-20)

- **Pulse** (`campaigns.yaml`, `tasks/*.md`, `decisions/*.md`): campaign intent and the next step
  are hand-written prose; the only typed decision is `kind: designation`; "a campaign is not a job";
  Pulse never judges or submits. The profiling conductor plans dry runs (`campaign`, `ingest`,
  `triage`) and persists no verdict. The only compute gate is the table cell "Human gate: RAL
  compute per batch" in `skills/profiling/lifecycle.md`.
- **Insight** (`campaigns.yaml`, `registry.yaml`, `inference-summary@2/@3`): acceptance is per
  record (`scientific.acceptance`) or prose in `decisions/`. The board's 3σ / ≥ 50 % rule is a
  **display fallback**, not a verdict. Rulings today live in four places: hard-coded exporter dicts
  (autolens_inference `ACCEPTANCE_RULINGS`), pre-registered protocols (autofit_inference
  `_protocol.py`), Insight `decisions/` and Cortex log lines.
- **Sampler pipeline** (`skills/sampler_pipeline/`): ingest → prototype → profile → promote; the one
  judgment gate is promote/archive, against the samplers faculty's four criteria.
- **Cortex**: ledgers record runs and human-worded `result` lines ("never write a result the human
  did not say"). Verdict records (`archive/rulings/R-*.md`) were **frozen 2026-09-12**: all 22 were
  reached in a live session and the slot/packet machinery was never used. Neither lifecycle repo
  has a live Cortex row.
- **Likelihood-lifecycle epic**: the working template, run by hand. Phase prompts carry a Witness and
  human gates; every RAL batch gets its own human go; the conductor drafts a designation and the
  human records it; close-out is a Pulse task, a Mind record and a Cortex note.
- **Physiology and compute**: a process module implements `candidates()` and `digest_line()`
  (`_contract.py`); budgets are tokens, sessions and merges only (`_allocate.py`); `ral-allowance:`
  (packets, partition, cpu-hours) is **shape-checked and never counted against**; no GPU allowance;
  no reflex watches RAL. `hpc/sync act submit` needs the human's ask per run (AUTONOMY.md), and the
  scheduler guard hook blocks raw `sbatch`. Phase 5's packet format and the gateway are unbuilt.

The Cortex lesson shapes everything below: add statuses and one decision kind to stores people
already use; build no new verdict machinery.

## The four questions

### 1. How a campaign is briefed

**Mechanism: a campaign card in the campaign's existing task file, picked by an `adaptation:` brief
block.** Owners: Pulse (`tasks/*.md`, `pulse check`) and Insight (`tasks/*.md`, `insight check`)
for the card; Brain `agents/physiology/process_adaptation.py` and
`agents/conductors/batch/_brief.py` for the block.

The card is a fenced block at the top of the task file:

```yaml
card:
  hypothesis: <one sentence that a result can falsify>
  protocol: <how a result is judged; thresholds frozen before results, calibrated on a pilot>
  stop: <when the campaign ends either way>
  compute: {packets: <n>, partition: ral|gpu, cpu-hours: <n>, gpu-hours: <n>}
  proposer: profiling-conductor | samplers-faculty | protocol
  routes: [pulse, insight, cortex?, memory?]
```

- `protocol` frozen before results follows autofit_inference's pre-registered protocol and the
  lifecycle epic's phase 7 "protocol freeze".
- `pulse check` / `insight check` validate the card's shape only (they never judge).
- A campaign is **eligible** only when all of these hold: its `campaigns.yaml` status is `active`
  (not `parked`, `blocked`, `complete`, `superseded` or `needs-decision`); its task is `ready`;
  its card is complete; and it is not parked at `awaiting-compute-go` or `awaiting-ruling`.
  Adaptation's `candidates()` returns eligible campaigns only. A campaign without a card is
  reported, never picked.
- Each parked state has one owner who resumes it. The human's `/go <packet>` resumes
  `awaiting-compute-go`. The human's ruling resumes `awaiting-ruling`. The human's `/prm` merge of
  the results PR resumes the next step. Adaptation never resumes a campaign by itself.
- Today the only `ready` Insight task (`drop_1e3_prior_centring_after_631`) sits under the
  `superseded` campaign `slam-hst-base`, so it is not eligible. 15c needs a genuinely eligible
  Insight fixture. Pulse has `ready` tasks under the `active` campaign `measurement-tools`.
- The brief gains `processes: adaptation: {share: N, campaigns: [<id>, …]}`; `brief --check`
  refuses an `adaptation` block until the process is `live`, as today. Only campaigns the block
  names are picked, and a Mind task never routes to Adaptation.
- The lifecycle epic's phase 8 verb (`pyauto-brain profiling lifecycle`) can later render cards.

### 2. Who judges a verdict

**Mechanism: the proposer drafts, the human rules; the verdict is a `kind: verdict` decision record
where the campaign's intent lives.** Owners: the proposer named in the card (profiling conductor for
timing, samplers faculty criteria for sampler trials, the frozen protocol otherwise); Pulse or
Insight `decisions/` for the record.

- A step that has results drafts a **proposal**, not a decision: a file under `proposals/`
  (outside `decisions/` and its index), with the evidence and the proposer's reasoning. The
  campaign moves to `awaiting-ruling`. Both `decisions/README.md` files forbid indexing an
  undecided draft, so the proposal never enters `decisions.yaml` or the Decision History.
- The human's ruling is written **in their own words** with the decision source (chat, issue
  comment URL). Only then does the record become `decisions/<id>.md` with `kind: verdict`, and
  only then is it indexed, dated the day the human ruled. "An agent's proposed interpretation is
  not a human decision" (Pulse decisions README) stays the rule.
- The two organs validate differently. Pulse's `pulse/decisions.py` already takes an optional
  `kind` (today only `designation`). Insight's `insight/decisions.py` accepts exactly four index
  fields (`id`, `title`, `date`, `url`) and has no `kind`. 15a changes each validator separately.
- Insight's 3σ / ≥ 50 % display rule is never a verdict and never a proposal by itself.
- A designation (optimal setup) stays its own kind; a verdict can cite one.

### 3. How RAL and GPU compute is allowed for

**Mechanism: one shared RAL packet module with a per-packet human go and a counted allowance.**
Owner: PyAutoBrain, built as epic phase 5 (RAL hand-off packets), used by both Adaptation and
Metabolism (science orchestrator).

- A packet names commit, script, partition, resources, estimated cpu-hours or gpu-hours and the
  pass/fail rule. Adaptation parks it as `awaiting-compute-go` and posts it on the shift issue.
- The human replies `/go <packet>` (phone-friendly). The submit then goes only through
  `hpc/sync act submit`, which appends to the campaign's `actions.log`. Pilot and full run are
  separate packets, each with its own go, as AUTONOMY.md already requires.
- **Prerequisite:** the producer repos do not have `act submit` yet. `autolens_inference`,
  `autolens_profiling` and `autofit_inference` expose only `hpc/sync submit`; `act` exists only in
  the euclid pipeline, and AUTONOMY.md's `act submit` takes a campaign YAML. Phase 5 first gives
  each producer repo a campaign-compatible `act submit` with `actions.log` audit logging, mirroring
  the euclid pipeline's. Witness: `act submit --dry-run` writes one `actions.log` line in each repo.
- Components under AUTONOMY.md: a worker session (or conductor) prepares and posts the packet; the
  watcher's deterministic tick and the RAL reflex only report and record, and decide nothing;
  the submit runs in a session after the human's `/go`. Any widening of the watcher's network
  surface, such as reading scheduler state, goes into the dated, human-approved AUTONOMY.md
  amendment.
- Each submitted packet is **counted** against the brief's `ral-allowance:` (today shape-only); the
  brief gains a `gpu-hours` field. Autonomic still may never raise the totals.
- A new reflex watches RAL job state, partition misuse (CPU arrays on `gpu`) and cpu-hour burn; it
  is the detector behind the existing "RAL breach" push class.
- Local GPU (the laptop lane `gpu`) needs no packet: it runs inside the step under the brief's
  `lanes:`.
- An unattended submit grant is revisited only on evidence (count: the human's), like the stage-2
  `glance` grant.

### 4. How results reach Pulse, Insight and the Cortex

**Mechanism: the existing producer paths, plus a results PR that the human's merge counts as
reading.** Owners: the project repos (results, exporters), Pulse and Insight (ingest), Cortex
(ledger line), Mind (completion record), Memory (lessons).

- Results: the worker commits results on a branch and opens a PR in the project repo; the human's
  `/prm` merge is the human reading them. The project exporter regenerates its summary, and the
  existing `pulse-refresh` / `insight-refresh` dispatch or nightly refresh ingests it. 15d owns
  this step end to end, keeping each producer's own sequencing (autofit_inference commits results
  and the regenerated summary separately).
- Verdict: the `kind: verdict` record in Pulse or Insight (question 2), cross-linked from the other
  board when both apply.
- Cortex: a `result` line in the human's words, only when the science changed and the project has a
  live Cortex row. Reviving rows for autolens_profiling and autolens_inference is left open.
- Mind: a completion record per step with the verdict link. Memory: lessons only.

## Human rulings (2026-12-20, in chat, answering this phase's questions)

1. **Compute authority: per-packet go.** Adaptation parks each packet as `awaiting-compute-go`; the
   human approves each one; an unattended grant is revisited after clean packets. (Open decision 4
   stays closed as "no" for now.)
2. **Verdicts: Pulse/Insight decisions.** A new `kind: verdict` beside `designation`, campaign
   statuses `awaiting-compute-go` and `awaiting-ruling`; Cortex gets a line in the human's words only
   when the science changed. Cortex rulings stay frozen.
3. **Results PR: the human's merge counts as the human reading.** The inference and profiling repos'
   AGENTS.md wording is updated to say so.
4. **RAL gateway: a shared packet module.** "Single gateway" means one code path and one allowance
   ledger used by Adaptation and Metabolism, not one process.

## Build phases (each its own prompt via /start_dev)

| Order | Phase | Prompt | Repos |
|---|---|---|---|
| 1 | 15a Campaign card, statuses, `kind: verdict` | `complete/2026/12/adaptation-campaign-card.md` | PyAutoPulse, PyAutoInsight |
| 2 | 15b Results PR wording (merge = read) | `complete/2026/12/results-pr-merge-human-read.md` | autolens_inference, autofit_inference, autolens_profiling |
| 3 | 15c `process_adaptation.py` live in briefs | `complete/2026/12/adaptation-process-live.md` | PyAutoBrain, PyAutoInsight (Insight#51, the first real Insight card) |
| 4 | 15d Campaign step executor (local step to results PR, resume on merge) | `complete/2026/12/adaptation-step-executor.md` (PyAutoLabs/PyAutoBrain#871) | PyAutoBrain, autolens_inference, autofit_inference, autolens_profiling |
| 5 | phase 5 Producer `act submit`, shared RAL packets, `/go`, counted allowance, RAL reflex | `complete/2026/12/ral-packets-shared-gateway.md` (PyAutoLabs/PyAutoBrain#873, done 2026-12-20) | PyAutoBrain, PyAutoMind, autolens_inference, autolens_profiling, autofit_inference |
| 6 | 15e Verdict proposal and first live campaign | `draft/feature/pyautobrain/adaptation_verdict_proposal_first_campaign.md` | PyAutoBrain, PyAutoPulse, PyAutoInsight |

15a and 15b are independent; 15c needs 15a; 15d needs 15b and 15c; phase 5 needs 15c and 15d;
15e needs all of them (15a, 15b, 15c, 15d and phase 5). Each prompt carries its own `Witness:`
line and names its dependencies in a "Depends on" section; `Blocked-by:` is added with the issue
number once the prompt it waits on is issued.

## Relation to the rest of the programme

- Phase 5 (RAL hand-off packets) is planned here as the shared packet module (ruling 4); its
  prompt is filed and is built after 15d.
- Phase 6, Metabolism (science orchestrator), reuses the packet module and the `awaiting-ruling`
  status.
- Phase 7b (gradients, simulate-fit-recover, metamorphic tests) are campaigns with cards.
- The likelihood-lifecycle epic's later phases become Adaptation campaigns once 15e lands.

## Not covered

- No code, no RAL or GPU job, no change to doctrine. The AUTONOMY.md wording for ruling 1 (packets
  and `/go`) is written by phase 5.
- Whether to revive Cortex rows for the two lifecycle repos.
- An unattended submit grant (needs evidence first).
