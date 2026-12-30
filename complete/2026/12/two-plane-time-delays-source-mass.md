- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/996
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/996

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** Time delays of two planes leave out the mass of the source.
- **Note:** For the release notes: finished time-delay fits whose source has mass keep their identifier and are loaded with the old result.

## Original prompt

# Time delays of two planes are wrong if the source has mass

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
- PyAutoGalaxy
Themes:
- point-source
- time-delays
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: the relative time delays of a two-plane tracer whose source has an `IsothermalSph` with an Einstein radius of 0.3" equal those of the same tracer computed by the route for three or more planes, to 1e-8 days.
Review-minutes: 5
Unattended: no — done in PyAutoLabs/PyAutoLens#996, closes when that merges
Lane: any

**The result is silently wrong, on `main`.** For two planes, `tracer_util.time_delays_from` adds the potential of every galaxy at the image position. The mass of the source plane is not in front of the source, so it should not count.

An independent reviewer confirmed it: for a source with an Einstein radius of 0.3", the relative delays are wrong by up to 6.0 days (isothermal sphere 0.1" away from the source), 0.85 days (concentric SIE) and 1.6 days (point mass). Only an isothermal sphere centred on the source gives a constant, which cancels.

The route for more than two planes, added in the same shift, is correct, so the two disagree. The fix is to use only the mass of the lens plane for two planes as well.

**Decided by the human in chat, 2026-12-30** ("ok fix"): fix it, with a note in the release. It is in PyAutoLabs/PyAutoLens#996 (4e3957850).

It changes the likelihood of every time-delay fit whose source has mass (e.g. a source with a `LightMassProfile`). Models with a massless source do not change.

Source: cloud Growth shift of 2026-12-29, PyAutoLabs/PyAutoLens#996.

<!-- formalised by the Intake (Conception) Agent on 2026-12-29 from file:/home/user/shift/mind/a.md -->
