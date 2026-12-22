# Adaptation — likelihood properties, gradients and inference experiments

Type: feature
Target: pyautobrain
Difficulty: large
Repos:
- PyAutoBrain
- PyAutoPulse
- PyAutoInsight
- autolens_profiling
- autofit_profiling
Autonomy: supervised
Consequence: judge

## Original request

For adaptation I want to do three things: 1) I want it to also do test on the properties of the likelihood function, not just how fast it is. These should fall in the remit of Pulse, have their own pulse section with a dediciated head and data info stuff, and be paired to all the likelihood functions Pulse use. By properties, I mean how smooth it is, does quick analytic experiments on mock data give sensible statisticla outupts, does it get NaNs, suggest other probes. I am not sure if we create standard tests we run on all likelihoods which would allow the dashboard to be more information row presented, or its exploratary, prob the former. 2) I want the Pulse dashboard to also have a section on gradients, both how fast their computation is with JAX and verification that they are smooth to the required numerical precision. 3) I want adaptation to include running experiments on these 2 bits as well as rthe Pulse run time and its Insight tasks. I want you to review if adaptation should be split between one which overlaps Pulse and one which overlaps Insight, they feel related but I'm not sure they benefit from being so tightly couploed, Insight doesnt gain from being next to Pulse? I want each to have their own digest as we achieved with homeostatis.  I also want both to support mobile runs which means there is no RAL And limited CPU, so Adaptation (or both tasks) need to account for that. We of course need boards for each to track updates, but they should both be writing to the Pulse nad Insight corpus of research


## Proposed architecture for review

Keep one Adaptation executor with two independently selectable tracks and budgets. Share scheduling, capability checks, provenance, review and archive rendering. Revisit separation if execution permissions or stop rules diverge. Projects publish results. Each organ owns its campaign, receipts and research decisions. Cross-link matching evidence without double counting. Keep human rulings in the existing workflow.

Give every likelihood a standard row. Use exploratory follow-ups to explain anomalies. Small mocks diagnose problems but cannot establish posterior calibration. Review numerical thresholds by precision and model before collection. Recheck claims before issuing each proposed PR.

1. [Run Pulse and Insight independently](adaptation_tracks.md)
2. [Bound mobile experiments](adaptation_mobile.md)
3. [Give every likelihood a stable evidence row](../pyautopulse/pulse_probe_contract.md)
4. [Measure likelihood properties](../autolens_profiling/lens_properties.md)
5. [Measure gradient continuity and cost](../autolens_profiling/lens_gradient_continuity.md)
6. [Pair Fit likelihoods with the same probes](../autofit_profiling/fit_likelihood_probes.md)
7. [Show properties and gradients on Pulse](../pyautopulse/pulse_likelihood_sections.md)
8. [Schedule profiling and numerical experiments](../pyautopulse/pulse_experiment_cards.md)
9. [Run bounded inference experiments](../pyautoinsight/insight_mobile_cards.md)
10. [Publish independent shift digests](../pyautobrain/adaptation_digests.md)
11. [Publish two activity boards](../pyautobrain/adaptation_boards.md)
