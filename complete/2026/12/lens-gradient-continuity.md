# Check gradients at a second point and say why they fail

Merged [autolens_profiling #581](https://github.com/PyAutoLabs/autolens_profiling/pull/581) at a34f1f205 on 2026-12-23, closing [autolens_profiling #579](https://github.com/PyAutoLabs/autolens_profiling/issues/579). Phase 6 of the adaptation-pulse-insight epic.

A gradient check now looks at two points, the second about 1% away from the first, and gives a likely cause for each failed direction. The cause never changes the verdict. The 1e-4 tolerance and all 77 earlier records are unchanged. Run with `--auto`; the independent review found three must-fix items, and its recheck was CLEAN. The first GitHub run was red because another test file switches smoke mode on for the whole run; the new test now clears it.

Found, in laptop trials (not committed): the Gaussian-light gradient on Euclid is wrong at the perfect circle and correct 1% away. The certified image-plane solver passes at both points, where the older solver's likelihood is flat steps. Rectangular pixels are rough at both.

Choices the human merged without a separate ruling: a new record passes only if both points pass; the second point's size and sign rule; the constants behind the cause labels.

Left open:
- The 77 earlier records still have one point. Rerunning them needs RAL and the human's approval.
- Pulse shows the second point and the causes from phase 9 (PyAutoPulse#121).
- A gradient that is wrong everywhere and also on a kink reads "not enough evidence". It still fails.
- Ripples finer than about 1e-7 can occasionally give a false "wrong gradient" label.

## Original prompt

# Measure gradient smoothness at more than one point

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: large
Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/579
Issued: 2026-12-23
Epic: adaptation-pulse-insight
Phase: 6
Witness: quadratic, near-zero, kinked and wrong-gradient cases are told apart; every existing gradient record and the frozen snapshot stay valid

Phase 6 of [Adaptation](../draft/feature/pyautobrain/adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

Extend `scripts/misc/tooling/gradient_witness.py`, `scripts/misc/gradient/harness.py` and `fd_sweep.py`. Cost, first-run time, memory and a 13-step check at one point already exist.

- This needs witness version 3. Versions 1 and 2 stay valid; do not edit their constants, because stored verdicts are recomputed from them.
- Add a second, ordinary test point for each likelihood (human ruling 2026-12-22). Imaging MGE fails because its point is exactly circular; Hubble agrees once nudged.
- Store both sides of each difference, which gives one-sided slopes for no extra evaluations.
- Measure how nearby gradients converge as the spacing shrinks, and the noise floor.
- Distinguish a wrong gradient, a correct gradient of a rough function, high curvature, precision limits and not enough evidence.
- Compare forward and reverse mode where both apply.
- Add the certified cluster and point-source solver, which has no gradient record.
- Keep the current tolerance (1e-4 relative) and earlier rulings (human ruling 2026-12-22).
- Passing never means a likelihood is proven suitable for gradient-based searches.
- Rerunning the 73 older records needs RAL and the human's approval. Do it once, after this version lands.

**Order:** after phase 5, which changes the same files. Test points and tolerance were decided by the human on 2026-12-22 ("yes to both").
