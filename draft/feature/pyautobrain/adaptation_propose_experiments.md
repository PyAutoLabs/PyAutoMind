# Adaptation finds its own experiments

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
- PyAutoPulse
- PyAutoInsight
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: large
Epic: adaptation-pulse-insight
Phase: 15
Witness: a ranked list gives each experiment a question, value, cost and reason; it recommends stopping when repeated results stop changing

Phase 15 of [Adaptation](adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

Today the human names every campaign and every step gets the same score. Adaptation manages experiments but does not look for them.

- Find gaps from Pulse coverage, planned cells, the Insight sampler candidates, open questions and stale measurements.
- Turn each into a bounded question with a small first experiment and a stopping rule.
- Rank by expected value, cost, uncertainty reduced and relevance to current work. Show the reasons, not only a number.
- Use findings from one programme to raise or stop work in the other.
- Record negative and unclear results so they are not repeated.
- **When no carded task is ready, Adaptation picks its own work** (human direction, 2026-12-25, below). This replaces "it proposes; the human picks".
- Slice before starting.

**Order:** after phases 1, 8 and 9, and several recorded experiments.

## Human direction, 2026-12-25 (chat)

> Adaptation should only touch software not science [...] the goal should often be the speed up likelihood functions (e.g. pulse) or produce research that can help with that, same for Insight. There's also stuff on gradients and likelihood smoothness.

> Having tasks is good but when tasks are empty Adaptation should be good at working out tasks for itself which are either picking likelihoods from Pulse and researching and trying to speed them up [...] and researching and trying out samplers in Insight and also the pulse likelihood checks like smoothness. I think Adaptation will be a very autonomously solo thing a lot of the time

### Proposed shape (for review when this phase is sliced)

Order of work: carded ready tasks first. When there are none, choose from three sources:

1. **Speed up a likelihood (Pulse).** Choose one by its cost, how much it is used and how long since it was last worked on. Read its breakdown, the Pulse knowledge notes and PyAutoMemory, change the largest step, and compare old and new code in alternating pairs on one machine. The log likelihood must agree within the likelihood's existing tolerance.
2. **Try a sampler or setting (Insight).** Start from the sampler candidates and the known failures, on problems with a known answer, with the number of runs fixed in advance.
3. **Check a likelihood (Pulse).** Smoothness, gradients and the other property checks, for likelihoods with no record or a stale one.

Before starting, it searches past results, findings and open bugs, and drops a question that is already answered. The 2026-12-25 session is the example to avoid: it chose the two tasks that had complete cards and could run on the machine. One was a regression check; the other mostly repeated what notes from 2026-11-02 and 2026-12-23 already said. The bug those notes point to (`draft/bug/autogalaxy/wrong_jax_gradient_on_mge_likelihoods_fd.md`) was the more useful task.

It writes the card, with its decision rule, before it runs anything. It records negative and unclear results.

### Machines

- The 2026-12-25 cloud session had 4 CPU cores, 15 GB of memory, no GPU and no RAL. Treat cloud as CPU only unless a GPU is detected.
- Cloud suits CPU code changes, paired before/after comparisons, correctness, gradients and smoothness. Its timings are never reference speeds.
- GPU timing needs the laptop or RAL. A cloud session can write the GPU change and leave a card for a machine that has one.

### Decided by the human, 2026-12-25 (chat)

> Doesn't merge own work i agree PR and most work would be research anyway many thing we won't merge into source code unless it speeds it up. I guess we input tokens but getting them from input shift time is good. Yes do that and well ultimately build it

- Adaptation never merges its own work. Every result ends at a PR.
- Most output is research. A speed experiment reaches library source only when it measurably speeds the likelihood up.
- The budget comes from the shift: the human gives the shift's time, and the tokens are worked out from it.

Whether Adaptation may make a campaign active itself: the build avoids the question. The human names `pulse:self-directed` or `insight:self-directed` in the brief, and no campaign's status changes.

### Built, 2026-12-25

Merged 2026-12-25 on the human's word: https://github.com/PyAutoLabs/PyAutoBrain/pull/968. It covers the whole phase in one PR. PyAutoPulse and PyAutoInsight needed no change.

### First trial by hand, 2026-12-25

The MGE gradient "bug" was chosen as the first self-directed task and turned out not to be one: the likelihood has a real kink at zero ellipticity. The filed diagnosis was a hypothesis, and testing it first avoided a needless library change. So the loop needs a step that tests a filed cause before any code is written.
