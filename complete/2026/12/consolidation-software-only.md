# Consolidation: software lessons only

- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/961
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/962 (merged `56706f0f`)
- memory-pr: https://github.com/PyAutoLabs/PyAutoMemory/pull/161 (merged `e1293e05`)
- summary: |
    Consolidation is a software-only process. Lessons about science go to `out_of_scope` with a reason, including lessons supplied by hand. Cortex records never count and are never opened. A development record that names a science project counts only if the independent reviewer says the lesson is software. Every Memory wiki can be read, but only `wiki/methods` can be suggested for changes. The finder reads PyAutoMind only and includes work on our own organs.
- experiment steps: `adaptation resume` refuses a merged results step whose prompt has no `## Step result`. Before this, Consolidation treated that section as part of the request and missed the result.
- pilot: the first batch ran under a broader scope. Its data files are unchanged and labelled as history; replay them at `e5ec5d06`. The human had the SLACS shear lesson removed from Memory because it is science. The other six stay, including Lenstool, which guides point-source development.
- evidence: full Brain suite 6189 passed, 452 skipped; Memory 295 passed; CI green on f323a9a0 and 8249db4a.
- review: one independent review of the first commit gave five findings, all fixed. The fixes and the experiment-step rule had no further review.
- limits: code cannot judge purpose, so a scientific lesson from an ordinary software record that names a real library is only caught by the reviewer. Quotes are checked against the Mind record, not the results table behind it. No real batch has run under the new scope.
- open: Memory has no wiki for lessons about testing, releases and workflows. Each one goes to the human until a real batch shows how many there are.
- merge: human in chat, "Prm", with both PRs green.

## Original prompt

# Consolidation: software lessons only

Type: refactor
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMemory
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: active
Filed: 2026-12-24
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/961
Consequence: judge
Witness: A software lesson from a completed development record stays a candidate. A lesson from a Cortex record, about a science project, or judged scientific by the reviewer is set aside with the reason, even when supplied by hand and naming a real library.
Review-minutes: 14
Unattended: never
Lane: any

Follows [the pilot](consolidation-pilot.md), whose first batch ran under the earlier, broader scope. That record and its results are history and stay as they are.

## Request

> I have made an architectural decision for PyAutoScientist. Physiology processes will belong exclusively to either the software or science domain. There will be no shared physiology processes between these domains, although underlying implementation and infrastructure may be shared.
>
> Consolidation is henceforth a SOFTWARE-ONLY physiology process.
>
> Its responsibility is to extract reusable knowledge from completed software development and methodological work, preserving lessons that improve our ability to develop, maintain, optimise and validate the PyAuto ecosystem.
>
> Please review the existing Consolidation implementation, pilot, documentation and related Mind records, and update them accordingly.
>
> IN SCOPE
>
> - Completed PyAutoMind software development tasks.
> - Software bugs, fixes and architectural decisions.
> - Successful and unsuccessful implementation approaches.
> - Performance optimisation and profiling results from PyAutoPulse.
> - Numerical accuracy, inference validation and benchmarking results from PyAutoInsight.
> - Testing, deployment, environments and development workflows.
> - Lessons about the operation of PyAutoScientist itself, where genuinely useful and generalisable.
>
> OUT OF SCOPE
>
> - PyAutoCortex scientific project records and archives.
> - Astrophysical discoveries and scientific conclusions.
> - Scientific interpretation of observational or simulated results.
> - Research hypotheses, literature findings and paper conclusions.
> - Lessons whose primary contribution is new scientific knowledge.
>
> The distinction is the purpose of the work. Improving or validating a scientific software capability is software. Using that capability to discover something about the Universe is science.
>
> REQUIREMENTS
>
> 1. Audit the record finder, evidence validation, lesson generation, independent reviewer instructions, Memory integration, tests and documentation for assumptions that mix the two domains.
> 2. Enforce software-only eligibility wherever practical in code, including manually supplied records. Do not rely exclusively on agent instructions.
> 3. Review whether Pulse and Insight evidence is adequately supported by the existing implementation. Preserve a bounded scope and avoid unnecessary new integrations.
> 4. Ensure Consolidation can consult relevant shared Memory knowledge without taking responsibility for maintaining scientific knowledge.
> 5. Preserve existing scientific pilot results as historical evidence. Clearly document that they belong to the previous broader scope. Do not delete scientific knowledge or historical records.
> 6. Add regression tests demonstrating that software lessons are accepted and scientific lessons are excluded, including ambiguous cases involving scientific software.
> 7. Update all relevant documentation, process descriptions, agent instructions and outstanding plans so future sessions understand the revised responsibility.
> 8. Retain the existing independent review, evidence requirements, uncertainty handling and human approval mechanisms.
>
> A future, separately named science physiology may perform equivalent work for scientific knowledge. Do not implement or design that process now. Keep reusable internals reasonably domain-independent where this naturally simplifies the implementation.
>
> Do not introduce an ecosystem-wide domain framework as part of this task. Keep the change focused on Consolidation.
>
> Follow the normal PyAutoScientist development workflow. Implement the changes, run the relevant tests and provide a high-level summary of what changed, remaining limitations and any architectural decisions requiring my input.

## Decisions, 2026-12-24

The human answered three questions in chat after the first summary:

- Remove the SLACS shear lesson from Memory. Keep the Lenstool lesson, which is about software because it guides point-source development.
- Experiment steps must record their result in Mind.
- Where lessons about testing, releases and workflows belong is still open.
