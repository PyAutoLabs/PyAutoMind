# Run bounded inference experiments

Merged [PyAutoInsight #58](https://github.com/PyAutoLabs/PyAutoInsight/pull/58) at 841cc04c and [PyAutoInsight #59](https://github.com/PyAutoLabs/PyAutoInsight/pull/59) at cfc83e70 on 2026-12-22, closing [PyAutoInsight #57](https://github.com/PyAutoLabs/PyAutoInsight/issues/57). Phase 8 of the adaptation-pulse-insight epic.

Insight has a `knowledge/` folder with seven findings, shown on its page, and two approved cards: `nss_evidence_bias_d20` (18 runs, about 25 minutes on the laptop) and `nss_release_paired_review` (reads 21 existing pairs). Both campaigns are `parked`: the human must set one `active` and name it in a brief. The first campaign, `gaussian-x3-release-drift`, has a proposed verdict of "consistent" and is `awaiting-ruling`. Run with `--auto`; the independent review found 10 problems, all resolved.

Left open:
- The witness is not fully met until the human rules on the verdict: row `insight-gaussian-x3-release-drift-verdict-20261222`.
- The larger RAL task was left out. The runner allows one NSS setting for the correlated Gaussians, and only the pinned PyAutoFit on RAL, so a study of the number of steps needs changes in autofit_inference first.
- Two planned error-bar experiments were dropped: the existing 250 runs already answer them.
- Open question for the human: does the GPU stop in autolens_inference#90 also cover `multi_galaxy_hard_nss_phase1`?

## Original prompt

# Run bounded inference experiments

Type: feature
Target: pyautoinsight
Repos:
- PyAutoInsight
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: medium
Issue: https://github.com/PyAutoLabs/PyAutoInsight/issues/57
Issued: 2026-12-22
Epic: adaptation-pulse-insight
Phase: 8
Witness: one small experiment goes from a question to a human ruling, and its finding can be found from the Insight page

Phase 8 of [Adaptation](../draft/feature/pyautobrain/adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

- **First:** the pending verdict proposal for `gaussian-x3-release-drift` (autofit_inference#25). Nothing has been taken through to a ruling yet.
- Add a `knowledge/` folder to Insight, which has none, and say where it ends and PyAutoMemory begins.
- Write cards with small local variants. PyAutoFit test problems with known answers suit a laptop: their datasets are small and committed.
- Verify seeded recovery, a deferred large task and a review of existing results.
- Correct stale entries: `multi-galaxy-hard-samplers` still lists a closed blocker (autolens_inference#79).
- Keep sampler performance and calibration in Insight; link matching Pulse evidence.

**Order:** after phase 4. The verdict proposal can go first.
