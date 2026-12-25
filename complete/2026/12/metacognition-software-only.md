- completed: 2026-12-25
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/963
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/964 (merged 6094db0753)
- approved: merged on the human's message in chat, "make sure on all PyAuto repos all prs are merged up to tondate"
- summary: Metacognition challenges only software claims. A claim about science is reported as out of scope, with no reading, test or card, and Cortex evidence never counts.
- review: two independent reviews found 11 problems across the three tasks of #964. All were fixed; the fixes were not reviewed again.

## Original prompt

# Metacognition: software claims only

Type: refactor
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: active
Filed: 2026-12-24
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/963
Consequence: judge
Witness: The recorded Jacobi review still reads as written and drafts its card. A claim that cites PyAutoCortex, improves no software repository, or is judged science by the reviewer gets reasons under `out_of_scope` and no reading, test or card. A card that reports to the Cortex is held.
Review-minutes: 14
Unattended: never
Lane: any

Follows [the pilot](../complete/2026/12/metacognition-pilot.md), whose record stays as it is. The matching change to Consolidation is PyAutoBrain#961.

## Request

> I have made an architectural decision for PyAutoScientist. Physiology processes will belong exclusively to either the software or science domain. There will be no shared physiology processes between these domains, although underlying implementation and infrastructure may be shared.
>
> Metacognition is henceforth a SOFTWARE-ONLY physiology process.
>
> Its responsibility is to independently challenge the conclusions, assumptions and experimental evidence underpinning our software, computational methods and methodological decisions.
>
> Please review the existing Metacognition implementation, pilot, documentation and related Mind records, and update them accordingly.
>
> IN SCOPE
>
> - Performance and profiling claims.
> - Numerical accuracy and stability claims.
> - Computational approximations and their validity.
> - Bayesian inference methodology and sampler validation.
> - Benchmark design and representativeness.
> - Algorithm comparisons and default algorithm choices.
> - Software architectural and technical decisions where independent criticism would be valuable.
> - Previous software decisions whose supporting evidence may have become outdated or contradictory.
> - Experimental conclusions produced through Adaptation, PyAutoPulse and PyAutoInsight.
>
> OUT OF SCOPE
>
> - Astrophysical hypotheses and discoveries.
> - Interpretation of observational or simulated scientific results.
> - Scientific model selection for individual research projects.
> - Scientific conclusions recorded in PyAutoCortex.
> - Literature criticism and scientific paper review.
> - Designing experiments whose primary purpose is discovering new scientific knowledge.
>
> The distinction is the purpose of the work. Establishing whether a sampler accurately recovers a known posterior is software. Establishing whether a galaxy contains a supermassive black hole using that sampler is science.
>
> REQUIREMENTS
>
> 1. Audit the current implementation, claim schema, assessment schema, reviewer instructions, experiment handoff, tests and documentation for assumptions that mix software and science.
> 2. Make the software-only responsibility explicit throughout the implementation and documentation. Enforce it programmatically where practical, recognising that some classification requires judgement.
> 3. Preserve the independent reviewer design, including fresh sessions, protection against anchoring, searching beyond cited evidence, challenging assumptions and proposing falsifying experiments.
> 4. Preserve the Jacobi solver pilot as a valid example of software Metacognition. It concerns the reliability and performance of a computational method, even though it uses astrophysical data.
> 5. Ensure proposed experiments are appropriate for the software Adaptation process and its Pulse and Insight campaigns.
> 6. Add regression tests or representative examples illustrating the software/science boundary, including ambiguous cases.
> 7. Update all relevant documentation, process descriptions, agent instructions and outstanding plans.
> 8. Preserve existing human decision authority. Metacognition must not independently change acceptance criteria, scientific verdicts, software defaults or launch experiments without the appropriate workflow.
>
> I want Metacognition to retain an independent conceptual identity from Adaptation. Adaptation conducts experiments. Metacognition challenges whether the experiments, assumptions and conclusions are sound. They may work closely together.
>
> Do not promote Metacognition into a recurring autonomous process as part of this task. Retain its current pilot status unless there is an existing human decision to the contrary.
>
> A future, separately named science physiology may independently challenge scientific research and conclusions. Do not implement or design that process now.
>
> Do not introduce an ecosystem-wide domain framework as part of this task. Keep the change focused on Metacognition.
>
> Follow the normal PyAutoScientist development workflow. Implement the changes, run the relevant tests and provide a high-level summary of what changed, remaining limitations and any architectural decisions requiring my input.

## Decisions, 2026-12-24

The human answered two questions in chat after the first summary:

- Adaptation should not be able to send results to the Cortex. Filed as `complete/2026/12/adaptation-no-cortex-results.md`.
- Sampler validation gets the next claim form, once the pilot has been tried on the next two Adaptation verdicts. Filed as `complete/2026/12/metacognition-sampler-validation-form.md`.
