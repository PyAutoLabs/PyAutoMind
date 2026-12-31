- completed: 2026-12-31
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/1003
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/1003

Cloud shift 2026-12-31-pm (`batches/2026-12-31-pm.md`). Merged on the human's command in chat ("2 prm"). Reviewed by a separate agent.

- **What changed:** potential correction places the source behind the lens: at redshift 1, or at twice the highest lens redshift where that is not behind it. Results of lenses below redshift 1 are unchanged.
- **For users:** searches of lenses at redshift 1 or above, finished ones too, must be rerun in a new place. Saved iterative fits are solved again.

## Original prompt

# Potential correction fits place the source at redshift 1, so a lens…

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: the source and dpsi fits of `autolens/potential_correction` give, for a lens at redshift 1.2 and dpsi of zero, the evidence of `FitImaging` / `FitInterferometer` with the same lens and a source behind it; today they give the evidence with no lens, without a message.
Review-minutes: 6
Unattended: ready
Lane: any

The four source and dpsi fits put the source at a fixed redshift of 1.0 (`fit.py:407`, `fit_interferometer.py:260`, `iterative.py:260`, `iterative_interferometer.py:291` at commit c6e1adca4). A lens at redshift 1.0 or above is then not in front of the source, and nothing says so.

Seen by the reviewer of PyAutoLens#1001 in the one-shot interferometer fit with dpsi zero: log evidence -468574 with the lens at 0.5, and -827796 at 1.0 or 1.2, which is exactly `FitInterferometer` with no lens. The response of dpsi still uses the lensed grid, so the two halves of that fit disagree. The author of the PR found the same in an imaging fit (-13.7271 at both 1.0 and 1.5, -13.6867 at 0.5). The fit of dpsi alone does no ray tracing and is not affected. The fault is on main and is older than that PR.

Related, same function: in the imaging fits a galaxy without profiles at 1.2, listed first, does the same to a lens at 0.5 (-342.60 against -344.21).

**Ruled by the human (chat, 2026-12-31): "Always behind".** Place the source behind the lens automatically; one lens plane needs no real source redshift. Do not add a redshift input and do not refuse such a lens.

Two smaller gaps in the imaging refusal added by #1001: a mass profile of zero strength at another redshift is refused although the fit is valid, and a lens galaxy with a pixelization behind the mass passes the one-shot fit silently (true planes -281.54, one plane -283.31).

Source: cloud shift 2026-12-30-pm, review of PyAutoLens#1001.

<!-- formalised by the Intake (Conception) Agent on 2026-12-30 from file:/home/user/drafts/source_redshift.md -->
