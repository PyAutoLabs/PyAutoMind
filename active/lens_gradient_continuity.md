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
