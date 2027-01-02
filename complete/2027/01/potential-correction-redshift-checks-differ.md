- completed: 2027-01-02
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/1008
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/1008

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

The fault described below is fixed, with tests.

## Original prompt

# Potential correction refuses some lenses it could fit, and imaging and interferometer disagree

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: a lens whose galaxies differ in redshift without any deflection being lost is accepted by both the imaging and the interferometer fit, and one that would lose a deflection is refused by both.
Review-minutes: 4
Unattended: ready
Lane: any
Filed: 2026-12-31

Read in the code, not run, while working on PyAutoLens#1003:

- `check_one_lens_plane` (`autolens/potential_correction/util.py`) refuses a mass profile of zero strength at another redshift, although it deflects nothing.
- `fit_interferometer.py` refuses any difference in redshift between the lens galaxies. The imaging fits accept those that do not change the fit, such as a galaxy with only light in front of all mass.

Source: cloud shift 2026-12-31-pm, PyAutoLens#1003.
