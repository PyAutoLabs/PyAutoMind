# Show likelihood properties on Pulse

Merged [PyAutoPulse #119](https://github.com/PyAutoLabs/PyAutoPulse/pull/119) at 9ba9516b5 on 2026-12-23, closing [PyAutoPulse #118](https://github.com/PyAutoLabs/PyAutoPulse/issues/118). Phase 7 of the adaptation-pulse-insight epic.

Pulse has a Likelihood Properties section and three new columns at a glance: "Stable?", "Smooth?" and "Mock data". Run with `--auto`; the independent review ended CLEAN after two real test records were tried on the page.

Human rulings, 2026-12-22:
- "skip gaussian-only checks for Stable, as you suggest": a prior-limits check that cannot apply is left out, and the cell says "2 of 2 checks that apply".
- 'change it to "Not yet" when it isn't smooth': the gradient advice, when a current smoothness check has failed.

Left open:
- "the likelihood is not smooth" is loose when the check failed for a flat direction or a numerical failure.
- The method text does not say that an error while JAX compiles the likelihood fails every model.
- `tests/browser_setup.cjs` line 225 sometimes fails on `main` too.

## Original prompt

# Show likelihood properties on Pulse

Type: feature
Target: pyautopulse
Repos:
- PyAutoPulse
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: medium
Issue: https://github.com/PyAutoLabs/PyAutoPulse/issues/118
Issued: 2026-12-22
Epic: adaptation-pulse-insight
Phase: 7
Witness: rows line up with runtime and gradients; missing, unsupported, unclear and failed are each shown differently; the page grows by under 500 KB

Phase 7 of [Adaptation](../draft/feature/pyautobrain/adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

Add the Likelihood Properties section and fill the property columns of the at-a-glance table from phase 3. The gradients half of this prompt is now phase 3.

- Plain summary, coverage, latest finding, what is still unknown, table, method, comparison with last time, and links to evidence.
- Follow the approved preview and the phase 3 rulings.
- Test current and older snapshots, at desktop and phone width.

**Order:** after phases 3 and 5.
