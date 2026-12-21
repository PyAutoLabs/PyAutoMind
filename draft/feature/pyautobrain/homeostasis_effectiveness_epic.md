# Homeostasis — dedicated dashboard, shift digest, maintenance metrics and effectiveness

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
- PyAutoMind
- PyAutoHeart
- PyAutoScientist
- pyautolabs.github.io
Priority: high
Difficulty: large
Autonomy: supervised

## Background

I have reviewed the Growth and Homeostasis orchestrators and am happy with
how Growth is operating.

Growth has a natural human feedback loop. I maintain the Mind board, define
development priorities, launch the orchestrator and efficiently review its
work at the end of a shift.

Homeostasis performs useful maintenance autonomously, but I am insufficiently
involved in understanding what it is achieving. When I run Growth and
Homeostasis together through Auto, their results are mixed together and I
primarily concentrate on Growth.

I want Homeostasis to have its own identity, reporting, metrics and human
feedback loop.

I want to be able to establish whether PyAutoLabs is becoming healthier
over time, whether Homeostasis is keeping up with maintenance demand, where
it is struggling and whether it is using its resources effectively.

I do not want to maintain a second task board manually. Autonomous discovery
and execution of maintenance work should remain fundamental to Homeostasis.

## Initial assessment

A review of recent December maintenance shifts identified the following:

- Individual maintenance workers generally perform valuable, high-quality work.
- 167 identical findings were deferred across the four latest maintenance briefs.
- 80 findings were deferred across all six December maintenance briefs examined.
- The December 21 brief deferred 178 findings due to the judge cap.
- The December 18 afternoon shift consumed approximately 7% of its token
  allowance while deferring 181 findings.
- Two of its three maintenance tasks investigated symptoms of an existing
  Growth task.
- Previously resolved maintenance findings have been selected again.
- Some maintenance improvements require subsequent Heart readings to verify
  that the original problem has actually been resolved.

These observations should inform the design. Re-establish the current
baseline from the latest available evidence before making recommendations.

## Objective

Design and implement a comprehensive Homeostasis observability and
effectiveness system.

The human should be able to answer the following questions within approximately
30 seconds of opening the Homeostasis dashboard:

1. Is PyAutoLabs becoming healthier?
2. What maintenance has recently been completed?
3. Is maintenance keeping pace with newly discovered problems?
4. What is getting worse or being neglected?
5. What requires my attention?

The intended relationship is:

- Growth is something I direct.
- Homeostasis is something I supervise.
- Heart is something I consult for authoritative health and release readiness.

## Phase 1 — Survey existing infrastructure

Review the existing implementation before proposing architectural changes.

In particular investigate:

- PyAutoBrain's existing Homeostasis board and homeostasis.json.
- PyAutoHeart's health measurements, dashboards and historical records.
- Maintenance writer, source keys, findings and lifecycle management.
- PyAutoMind's shift records, completion records and autonomy log.
- Existing board-before, board-after and board-delta infrastructure.
- Maintenance calibration and review-cost reporting.
- Auto's combined orchestrator and digest architecture.
- Existing maintenance and physiology epics, drafts and outstanding work.
- Existing mechanisms for scheduled dashboard publication.

Identify what already works, what is incomplete, what can be reused and
what genuinely needs building.

Investigate why existing board-delta infrastructure is not more visible
in recent maintenance records.

Avoid duplicating existing infrastructure or creating competing sources
of truth.

## Phase 2 — Dedicated Homeostasis shift digest

Give Homeostasis its own end-of-shift digest, including when launched
alongside Growth and Adaptation through Auto.

Preserve a single combined launch and an overall Auto summary, with clearly
separated process-specific digests.

The Homeostasis digest should include:

- Maintenance tasks selected, attempted and completed.
- PRs awaiting human review.
- Unattended merges.
- Problems resolved without code changes.
- Duplicate, obsolete and already-resolved findings.
- Problems traced to existing Growth tasks.
- Before-and-after evidence where available.
- Fixes awaiting subsequent verification.
- Findings deferred and why.
- Resource consumption and utilisation.
- Human decisions required.
- Links to the dedicated Homeostasis dashboard.

Present maintenance achievements in plain language, explaining why each
change mattered.

Retain shared merge ordering and dependency coordination where necessary.

## Phase 3 — Dedicated GitHub Pages dashboard

Create a dedicated Homeostasis dashboard, provisionally hosted at:

https://pyautolabs.github.io/PyAutoBrain/homeostasis/

Evaluate whether this is the best location given the existing physiology
architecture and any planned separation of the orchestrators.

Provide prominent navigation from Brain, Heart, Mind and Auto shift digests.

The dashboard should have five principal sections:

### Maintenance overview

A concise executive summary of ecosystem health, with current values,
historical comparisons and trends.

### Maintenance demand versus resolution

Show problems discovered, problems resolved and outstanding maintenance
debt over time.

Make it immediately apparent whether maintenance capacity is keeping
pace with incoming demand.

### Recent achievements

Show meaningful maintenance improvements, their benefits, supporting
evidence, PRs and verification status.

### Neglected and recurring maintenance

Show ageing findings, repeated deferrals, recurring failures, blocked
work and maintenance categories receiving insufficient attention.

### Decisions for Jammy

A short, prominent list of decisions genuinely requiring human involvement.

Make the dashboard visually clear, attractive and easy to scan.
Use historical graphs, drill-down tables and links to authoritative
evidence. Support 7-day, 30-day and 90-day views where history permits.

## Phase 4 — Formalise maintenance metrics

Design a versioned, persistent maintenance history and metrics contract.

Separate three families of metrics.

### Software health

- Excluded scripts.
- Unexpected warnings.
- Broken CI workflows.
- Slow tests and scripts.
- CI execution times.
- Dependency problems.
- Configuration inconsistencies.
- Release blockers.

### Maintenance effectiveness

- Outstanding actionable maintenance causes.
- Newly discovered causes.
- Verified resolutions.
- Net change in maintenance debt.
- Median time from detection to resolution.
- Age of oldest unresolved finding.
- Findings unresolved for more than 30 days.
- Recurrence rates.
- Duplicate investigations.
- Obsolete tasks dispatched.
- Repeatedly deferred findings.
- Fixes awaiting verification.

### Operational efficiency

- Human review minutes per resolution.
- Tokens per verified resolution.
- Tasks completed without intervention.
- PRs merged unchanged.
- Worker sessions producing useful outcomes.
- Resource utilisation.
- Tasks prevented from running by caps or repository conflicts.

For each metric define its source, calculation, interpretation, limitations
and treatment of missing data.

Distinguish raw findings from distinct underlying causes.

Avoid misleading trends caused by changes to monitoring coverage, newly
introduced checks, stale sources, incomplete readings or changing repository
populations.

Do not invent historical measurements. Backfill history only where existing
records provide sufficient evidence.

Avoid introducing a single composite health score initially.

## Phase 5 — Verified recovery

Formalise the lifecycle of a maintenance problem:

Detected → Selected → Investigated → Fix merged →
Awaiting verification → Verified healthy → Monitoring for recurrence.

Account for alternative outcomes including already-resolved findings,
false positives, external recoveries and problems addressed by Growth.

A merged PR should only count as a verified maintenance recovery when the
relevant authoritative evidence confirms that the original problem has
been resolved.

Reuse Heart readings and existing maintenance witnesses wherever possible.

Record attribution so Homeostasis receives appropriate credit for its own
work, while ecosystem-wide health improvements remain visible regardless
of their origin.

Missing, stale or incomplete evidence must never imply recovery.

## Phase 6 — Improve maintenance selection

Review and incorporate existing planned work concerning:

- Grouping multiple findings by underlying cause.
- Recognising existing Growth tasks and known causes.
- Grouping related warnings and hygiene findings.
- Reconciling recent completions before dispatch.
- Preventing obsolete tasks from resurfacing.
- Preventing starvation of ageing maintenance categories.
- Identifying recurring problems that warrant systematic Growth features.

In particular review the existing draft:

draft/feature/pyautobrain/maintenance_writer_known_cause_link_and_noise_grouping.md

Integrate existing work into this epic where appropriate.

## Phase 7 — Evidence-based capacity tuning

Once sufficient visibility and metrics exist, assess whether Homeostasis
has adequate resource allocation and appropriate admission caps.

Consider an initial experiment increasing the judge cap from three to six.

Investigate balancing capacity between:

- Reactive maintenance.
- Accumulated technical debt.
- Systematic prevention.

Use actual maintenance outcomes, review time and available capacity to
inform recommendations.

Do not silently change autonomy protections, merge permissions, review
gates, task caps or resource allocations. Present proposed changes for
human approval.

## Architectural principles

- Heart remains authoritative for software health and release readiness.
- Homeostasis owns maintenance coordination and effectiveness reporting.
- Mind remains authoritative for task lifecycle and development intent.
- Growth owns systematic development work arising from maintenance findings.
- Auto continues to coordinate the processes through a shared execution loop.
- Reuse existing collection, publication and evidence infrastructure.
- Avoid requiring additional routine human administration.
- Preserve historical evidence and make measurements reproducible.
- Keep the dashboard useful even when individual sources are unavailable.
- Maintain compatibility with historical shift records.

## Success criteria

I should be able to:

1. Launch Growth and Homeostasis together as I do today.
2. Review their work independently at the end of a shift.
3. Open a dedicated Homeostasis dashboard and quickly understand ecosystem
   health and maintenance effectiveness.
4. Establish whether maintenance debt is increasing or decreasing.
5. Identify persistent problems and underserved maintenance categories.
6. See which maintenance improvements have been independently verified.
7. Understand how effectively Homeostasis is using its allocated resources.
8. Make informed decisions about future maintenance capacity.
9. Supervise maintenance with minimal routine administrative effort.

The long-term ambition is that I can concentrate on science and software
development for several months while Homeostasis independently maintains
and progressively improves the health of the existing software ecosystem.

## Execution instructions

Treat this as a substantial multi-phase epic.

Begin with a comprehensive survey and architectural assessment. Produce
a recommended design, implementation sequence, dependencies, acceptance
criteria and appropriately sized child prompts in PyAutoMind.

Include a proposed visual layout or populated dashboard mock-up for
human review before implementing the complete dashboard.

Identify quick wins that can deliver immediate visibility while the
historical metrics infrastructure is developed.

Present the plan for my approval before implementation. Follow the normal
PyAutoLabs development and shipping workflows for each approved phase.

## Placement — original request

I think the homeostarsis board should appear as a new row under the organs on the cockpit and PyAutoScientist stuff

## Future orchestrator dashboards and shared architecture

Homeostasis is expected to be the first of several dedicated orchestrator
effectiveness dashboards.

We anticipate eventually introducing equivalent dashboards for Growth,
Adaptation, Metabolism and other Physiology processes, together with a
combined Physiology overview.

Design the Homeostasis implementation with this future direction in mind.

Consider which components should be shared across orchestrators:

- Historical measurement storage.
- Shift and process attribution.
- Resource utilisation.
- Human review and intervention measurements.
- Task outcome classification.
- Dashboard navigation and visual conventions.
- Time-series visualisation.
- Process-specific shift digests.
- Cross-process dependency and attribution reporting.

Keep domain-specific measurements and interpretations within the
appropriate orchestrator.

Homeostasis should remain the immediate implementation priority.

Do not build the other dashboards as part of this epic or introduce
speculative abstractions without a demonstrated need. Establish
appropriate extension points and document the recommended architecture
for subsequent orchestrator dashboards.

Include a concise assessment of how a future Growth dashboard would
complement the existing Mind dashboard, avoiding duplication.

## Standard orchestrator activity feed and latest digest

Every orchestrator dashboard should eventually have a consistent activity
header at the top of its page. Implement this initially for Homeostasis,
with a design reusable by Growth, Adaptation, Metabolism and future orchestrators.

Show status, freshness and last shift on the overview. In the linked record include date and time, relative
time since completion, shift duration, full process digest, GitHub shift issue,
PRs and review records, process statistics, achievements in plain language,
resources, attributable review time and outstanding human decisions. For Auto
show only this process and link secondarily to the complete Auto digest.

When authoritative execution state is available show start, scheduled review,
selected, completed, running, waiting and blocked counts, live tracking issue
and latest progress. Keep the last completed digest accessible. Distinguish
stale from current activity. Use existing publication without streaming.
Provide an expandable recent table with dates, outcomes, process statistics,
direct digest and GitHub links and a browsable archive. Follow existing review
links without adding any review obligation or manual administration.

## Architecture and evidence for approval · 21 December 2026

Brain owns the page at /PyAutoBrain/homeostasis/ while it hosts Physiology.
Use one configurable link so a future move can keep a redirect. In Cockpit put
a Physiology row below the organ navigation. In Scientist put it below the grid
before the footer. Show Homeostasis alone. Never add it to organ polling or the
worst-status calculation. Keep the Scientist summary useful inside the shell.

### Existing evidence and gaps

- Brain board/_homeostasis.py joins _maintain.read_sources to _maintain_write.generated_keys
  and Mind draft, active and complete markers. homeostasis.json is a current
  view. A completed task, a cleared key and a verified cause differ.
- _batch._maintenance_save captures before and calls deltas_backstop. After the
  late window batch deltas re-reads sources and writes a Markdown comparison,
  with delayed CI from Heart timings/gates.jsonl. No separate durable after
  observation is guaranteed. None of six December briefs with judge deferrals
  has the section. Only 18 and 21 December PM have tracked snapshots. Both
  snapshot record paths point at vanished temporary clones. The retry skips
  missing files. An 18 AM snapshot remains untracked in Brain. This explains
  a retry failure, not whether the manual close step ran. Never reconstruct a
  past close from today's boards.
- Matching judge-deferred keys by brief gives 114, 139, 181, 181, 181, 178.
  Intersections are 167 over the last four and 80 over six. These describe
  admission pressure. Group causes before estimating debt. On 18 PM, 289051
  of 4050000 tokens were used. Early close, review limits and claims confound
  any cap conclusion. On 21 PM one task explicitly exceeded review budget.
- config/physiology.yaml and process_homeostasis.py already define ownership.
  _digest.process_lines has per-process picks, sessions, spend and ceilings.
  Join these to proof packets and review links by task. _watch.render_status
  describes progress. _batch.calibration_record uses whole-shift actuals and
  can recover forecasts. Mind autonomy_log.md records run outcomes. Neither
  supplies process review actuals automatically. Keep unknowns explicit.
- Heart monitoring.py and readiness.py own freshness and verdicts. Reuse
  gates, unit, script, noise and epoch history where comparable. Brain Pages
  runs daily at 05:30 UTC and on configured changes. Scientist's five-minute
  render cannot refresh Brain evidence. Use Brain's existing Pages job with
  a bounded refresh trigger during shifts and explicit close publication.
  Use the existing published watcher status only where it proves process
  activity. Never infer running from review-at or an open issue.
- Build on maintenance_orchestrator.md phase 14, maintenance scope review
  #769 and physiology_life_epic.md. Recheck pending slices, per-process cap
  and stale-exemption work before dispatch. No changes to allocator or gates.

### Extension points

Start with one Homeostasis reader and renderer. Use existing process IDs and
a versioned observation keyed by shift, process, task or source key and sample
time. Preserve observed time, publication time, source revision, coverage,
outcome, evidence links and optional cost and review fields. Record owner,
contributor and dependency separately so Auto counts each outcome once.
Keep a separate latest execution observation and latest completed digest.
Use one digest projection for archive, page and Auto. Reuse Brain theme,
link conventions and accessible chart tables. Extract shared code only when
a second process needs it. Homeostasis owns cause grouping, verification,
recurrence and debt. Future Physiology can aggregate compatible measures.

A future Growth view would explain how directed work progressed per shift,
which dependencies delayed it, review effort and outcomes per resource.
Link to Mind for priorities, queue, claims, task status and completion history.
No duplicate backlog, editing controls, review queue or other dashboard here.

### Delivery order and acceptance

Each linked draft is one supervised PR. Start with P1 then P2 and P3.
P4, P5 and P11 require P3. P6 can follow P1 independently. P7 requires P6,
P8 requires P3 and P7, P9 requires P2 and P7. P10 follows P8 and P9 with measured outcomes.
Keep all historical examples as fixtures, with no edits to archived records.

- P1 complete [Recover shift comparisons across clones](../../../complete/2026/12/homeostasis-deltas.md) — Move a fixture between clones, close twice and retry next day. One section survives and only pending CI changes. Missing and partial inputs stay unknown.

- P2 complete [Separate maintenance evidence in Auto](../../../complete/2026/12/homeostasis-digest.md) — Replay 18 and 21 PM, standalone and missing-proof records. No Growth costs or duplicate review actions. Legacy validation passes.

- P3 complete [Publish latest activity and digest archive](../../../complete/2026/12/homeostasis-activity.md) — Render running over completed, stale, missing, early-close and combined fixtures. Check deep links, mobile, keyboard, archive and publication failure. No false live badge or private proof text.

- P4 complete [Put Homeostasis below the organs](../../../complete/2026/12/homeostasis-navigation.md) — Test standalone and embedded Scientist, narrow screens, keyboard, refresh, offline and unknown routes in renderer tests and tests/cockpit-state.cjs.

- P5 complete [Link maintenance evidence from Mind](../../../complete/2026/12/homeostasis-links.md) — Rendered link resolves to the published page. No new task list or manual state.

- P6 complete [Persist comparable maintenance observations](../../../complete/2026/12/homeostasis-history.md) — Replay same-day and older data, corrupt input and failed fetch. No shrinking history, invented zeros or comparisons across coverage breaks. Rebuild results from cited observations.

- P7 [Verify recovery against fresh evidence](../../../active/homeostasis_recovery.md) — Merged with stale evidence remains pending. Test fresh pass, unrelated pass, recurrence, duplicate, false positive, shared cause and no double credit.

- P8 [Show demand, recovery and neglected causes](homeostasis_trends.md) — Sparse histories disable unsupported ranges. Reconcile debt, arrivals, reopenings, verified exits and reclassifications. Check five questions in a timed human scan.

- P9 [Reconcile stale candidates and surface starvation](homeostasis_selection.md) — Replay six briefs with known Growth work and recurring warnings. No obsolete dispatch, hidden recurrence or silent change to permissions or caps.

- P10 [Evaluate maintenance capacity](homeostasis_capacity.md) — Deliver an evidence table, thresholds, rollback and human decision. Withhold recommendations where attribution or follow-up is insufficient. No live change.

- P11 [Link Heart to maintenance outcomes](../pyautoheart/homeostasis_heart_link.md) — Renderer link test passes and readiness output is unchanged.

## Board layout requirement

Use PyAutoScientist’s overview as the model for Homeostasis and future process boards. Reuse the shared hero, responsive summary grid, theme and footer. Keep the logo visible and compact on mobile. Show the answers immediately, without a navigation menu or collapsed sections. Keep the standard copy check-in prompt panel directly under the logo, followed immediately by the plain-language summary.

The summary should tell Jammy when the process ran, what changed, whether it helped, what keeps waiting and whether he needs to act. Lead with the decision or most important outcome. Give its practical effect and link to the existing action. Say when evidence is insufficient. Use plain sentences and translate internal terms. Aim for a ten-second first impression.

Below the summary, keep the analysis on the same scrollable page. Within two minutes, without opening menus or following links, Jammy should understand health trends, incoming demand versus verified recoveries, outstanding and ageing debt, recurring problems, token and review costs, recent achievements and shift history. Show 7, 30 and 90 day graphs where coverage permits. Explain each trend in one plain sentence and label missing evidence. Keep the decision and activity summary visible by default. Reserve deeper links for individual findings, proof, PRs, full digests and the archive. P3 ships the summary and history first. P8 adds the full analysis once observations and verification exist.

Acceptance requires a human to answer the five questions in about 30 seconds without opening anything. Verify the summary at desktop and mobile widths with populated records. A run with no decisions should say so only when supported. Test stale and incomplete records. Compare the overview inside Cockpit too.

Preserve Scientist’s Projects, Live Feed, check-in controls and organ grid. Add the short Physiology summary below the grid and a second navigation row in Cockpit. Keep all other dashboards unchanged.
